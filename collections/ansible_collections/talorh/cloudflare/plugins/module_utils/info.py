"""Read any kind of object that this collection manages, and turn it back into module options."""

from __future__ import annotations

import json
from collections import Counter

from difflib import get_close_matches

from ansible_collections.talorh.cloudflare.plugins.module_utils.client import CloudflareError
from ansible_collections.talorh.cloudflare.plugins.module_utils.fields import from_wire, is_empty, is_masked, same
from ansible_collections.talorh.cloudflare.plugins.module_utils.references import References, dotted
from ansible_collections.talorh.cloudflare.plugins.module_utils.registry import REGISTRY
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    HOLE,
    SCOPES,
    Resource,
    ResourceError,
    secret_free,
)

FILLED_IN = ("id", "scope") + tuple(SCOPES)


def lookup(name):
    """Return the registry entry of a resource."""
    if name in REGISTRY:
        return REGISTRY[name]
    close = get_close_matches(name, REGISTRY, 3)
    raise ResourceError(
        "There is no resource called %r. %s"
        % (name, "Did you mean %s?" % " or ".join(close) if close else "Use the name of a module in this collection.")
    )


class Reader:
    """Read every object of one kind, or the ones that match."""

    def __init__(self, client, name, account_id=None, zone_id=None, inside=None):
        self.client = client
        self.name = name
        self.entry = lookup(name)
        self.definition = self.entry["definition"]
        self.warnings = []
        self.names = {}
        self.unnamed = set()
        self.listed = {}
        self.given = dict(inside or {}, account_id=account_id, zone_id=zone_id)
        self.check_scope()
        first = self.resource(self.given)
        first.resolve_scopes()
        self.given = dict(first.params)

    def resource(self, params):
        kind = self.entry.get("handler") or Resource
        return kind(self.client, self.definition, dict({"state": "present"}, **params), check_mode=True)

    @property
    def source(self):
        """Return the path that lists the objects, or reads the only one."""
        return self.definition.get("list") or (self.definition.get("read") or [None, None])[1]

    def check_scope(self):
        if not self.source:
            raise ResourceError("The Cloudflare API can't read a %s." % self.name)
        holes = HOLE.findall(self.source)
        for scope in SCOPES:
            if scope in holes and not self.given.get(scope):
                raise ResourceError("Set %s to read %s." % (scope, self.name))
            if scope not in holes and "scope" not in holes:
                self.given[scope] = self.given.get(scope) if self.may_need(scope) else None
        if "scope" in holes and len([s for s in SCOPES if self.given.get(s)]) != 1:
            raise ResourceError("Set account_id or zone_id to read %s, but not both." % self.name)
        known = [h for h in holes if h not in FILLED_IN]
        unknown = [n for n in self.given if n not in SCOPES and n not in known]
        if unknown:
            raise ResourceError(
                "A %s isn't inside a %s. %s"
                % (
                    self.name,
                    ", ".join(sorted(unknown)),
                    "Use %s." % ", ".join(known) if known else "Leave inside out.",
                )
            )

    def may_need(self, scope):
        """Say whether a lookup of another object needs the account, for something that belongs to a zone."""
        return any("{%s}" % scope in target["list"] for target in (self.definition.get("targets") or {}).values())

    def read(self, object_id=None, match=None, details=False):
        """Yield every object, as (resource, API object)."""
        self.check_match(match)
        if object_id is None and "{id}" in self.source and "id" not in (self.entry.get("every") or {}):
            raise ResourceError("The Cloudflare API can't list every %s. Set id." % self.name)
        for params in self.places(self.given, [h for h in HOLE.findall(self.source) if h not in FILLED_IN]):
            resource = self.resource(params)
            for body in self.objects(resource, object_id, details):
                if self.matches(resource, body, match):
                    yield resource, body

    def places(self, given, holes):
        """Yield the options for every object that this kind sits inside, such as each list for a list item."""
        missing = [h for h in holes if given.get(h) is None]
        if not missing:
            resource = self.resource(given)
            resource.check_mode = False  # a name that doesn't exist is an error here
            resource.resolve_references()
            yield resource.params
            return
        hole = missing[0]
        for value in self.values(hole, given):
            yield from self.places(dict(given, **{hole: value}), holes)

    def values(self, hole, given):
        """Return every value that an option in the path can have."""
        every = (self.entry.get("every") or {}).get(hole)
        if every and every.get("values"):
            return every["values"]
        target = every or (self.definition.get("targets") or {}).get((self.definition.get("path_refs") or {}).get(hole))
        if not target:
            raise ResourceError("Set %s under inside to say which %s to read." % (hole, self.name))
        items = References(self.resource(given)).items(target, given)
        if every and self.definition.get("complete_list"):
            # The list already has everything about each object, such as the settings of a zone.
            self.listed = dict((str(dotted(item, target["id"])), item) for item in items)
        return [str(dotted(item, target["id"])) for item in items]

    def objects(self, resource, object_id, details):
        listed = bool(self.definition.get("list"))
        if object_id is not None:
            found = [resource.get(object_id)]
        elif listed:
            found = resource.all()
            if details and self.definition.get("read"):
                found = [self.whole(resource, item) for item in found]
        elif "{id}" in self.source:
            found = [resource.get(value) for value in self.values("id", resource.params)]
        else:
            holes = [h for h in HOLE.findall(self.source) if h not in FILLED_IN]
            known = self.listed.get(resource.params.get(holes[-1])) if holes else None
            found = [resource.get(None) if known is None else resource.usable(known)]
        return [item for item in found if item is not None]

    def whole(self, resource, item):
        """Read an object from a list on its own, because many lists leave out part of it."""
        if not self.is_ours(item) or self.definition.get("complete_list"):
            return item
        object_id = resource.identify(item)
        extra = [
            h
            for h in HOLE.findall(self.definition["read"][1])
            if h not in FILLED_IN + ("id",) and h not in resource.params
        ]
        if extra:
            # Something the list doesn't need but the object's own path does, such as its name.
            resource = self.resource(dict(resource.params, **dict((h, item.get(h) or object_id) for h in extra)))
        return resource.complete(resource.get(object_id) or item)

    def is_ours(self, body):
        """Say whether this module manages the object. Lists can also have ones that Cloudflare makes itself."""

        def has(path, values):
            return any(value in values for value in reach(body, path.split(".")))

        return all(has(path, values) for path, values in (self.entry.get("only") or {}).items()) and not any(
            has(path, values) for path, values in (self.entry.get("builtin") or {}).items()
        )

    def check_match(self, match):
        unknown = [n for n in match or {} if n != "id" and n not in self.definition["fields"]]
        if unknown:
            raise ResourceError("A %s has no option called %s." % (self.name, " or ".join(sorted(unknown))))

    def matches(self, resource, body, match):
        for name, value in (match or {}).items():
            field = self.definition["fields"].get(name, {})
            current = resource.identify(body) if name == "id" else body.get(field.get("wire", name))
            if current is None or not same(field, value, current):
                return False
        return True

    def as_result(self, resource, body, include_secrets=False):
        """Return an object with option names, and the options that say where it is."""
        shown = from_wire(self.definition["fields"], body)
        if not include_secrets:
            shown = secret_free(self.definition["fields"], shown, self.definition.get("sensitive"))
        return dict(self.where(resource), **shown)

    def where(self, resource):
        """Return the options that say what an object is inside, such as list_id."""
        return dict((h, resource.params[h]) for h in HOLE.findall(self.source) if h not in FILLED_IN)

    # Turning an object back into options

    def every_as_options(self, found):
        """Return as_options for every object. Ones that the module couldn't tell apart get their IDs too."""
        results = [self.as_options(resource, body) for resource, body in found]
        match = self.definition.get("match") or []
        if not match or "{id}" not in (self.path_of("read") or ""):
            return results
        inside = [h for h in HOLE.findall(self.source) if h not in FILLED_IN]
        keys = [json.dumps([out.get(name) for name in inside + match], default=str) for out, _secrets in results]
        times = Counter(keys)
        return [
            (dict({"id": resource.identify(body)}, **out) if times[key] > 1 else out, secrets)
            for key, (out, secrets), (resource, body) in zip(keys, results, found)
        ]

    def as_options(self, resource, body):
        """Return the options that would create this object, and the names of the secret ones to add by hand."""
        secrets = []
        out = self.where(resource)
        for option, ref in (self.definition.get("path_refs") or {}).items():
            if option in out:
                out[option] = self.name_of(resource, ref, out[option], out)
        out.update(self.options(resource, self.definition["fields"], body, "", secrets))
        out.update(resource.as_named(body))
        match = self.definition.get("match") or []
        if "{id}" in (self.path_of("read") or "") and (not match or any(name not in out for name in match)):
            out = dict({"id": resource.identify(body)}, **out)  # nothing else says which object this is
        return out, secrets

    def path_of(self, action):
        """Return the API path of an action, or None."""
        return (self.definition.get(action) or [None, None])[1]

    def options(self, resource, tree, body, prefix, secrets):
        found = from_wire(tree, body)
        out = {}
        for name, field in tree.items():
            value = found.get(name)
            if field.get("secret") and (value is None or is_masked(field, value) or not is_empty(value)):
                if value is not None or field.get("needed"):
                    secrets.append(prefix + name)
                continue
            if value is None or (not prefix and is_empty(value) and not isinstance(value, bool)):
                continue
            value = self.option(resource, field, value, "%s%s" % (prefix, name), secrets, found)
            if prefix or not (isinstance(value, (dict, list)) and not value):
                out[name] = value
        return out

    def option(self, resource, field, value, path, secrets, beside):
        nested = field.get("fields")
        if field.get("ref"):
            return self.name_of(resource, field["ref"], value, beside)
        if nested is None:
            return value
        if field.get("map") and isinstance(value, dict):
            return dict(
                (k, self.options(resource, nested, v, "%s.%s." % (path, k), secrets) if isinstance(v, dict) else v)
                for k, v in value.items()
            )
        if isinstance(value, list):
            return [
                self.options(resource, nested, v, "%s[%d]." % (path, i), secrets) if isinstance(v, dict) else v
                for i, v in enumerate(value)
            ]
        return self.options(resource, nested, value, path + ".", secrets) if isinstance(value, dict) else value

    def name_of(self, resource, ref, value, beside):
        """Swap an ID for the object's name, when only one object has that name."""
        if isinstance(value, list):
            return [self.name_of(resource, ref, v, beside) for v in value]
        if isinstance(value, dict):
            return dict((k, self.name_of(resource, ref, v, beside)) for k, v in value.items())
        target = self.definition["targets"][ref]
        names = self.names_by_id(resource, ref, target, beside)
        name = names.get(value)
        return name if name and list(names.values()).count(name) == 1 else value

    def names_by_id(self, resource, ref, target, beside):
        """Return the names of the objects that something refers to, or nothing when the token can't list them."""
        if ref in self.unnamed:
            return {}
        try:
            path = References(resource).path(target["list"], beside)
            if path not in self.names:
                items = References(resource).items(target, beside)
                self.names[path] = dict((item[target["id"]], dotted(item, target["name"])) for item in items)
        except (CloudflareError, ResourceError) as error:
            message = getattr(error, "message", str(error))
            self.warnings.append("Kept IDs because the %ss can't be listed: %s" % (target["label"], message))
            self.unnamed.add(ref)  # asking again for every object would fail in the same way
            return {}
        return self.names[path]


def reach(value, path):
    """Return every value at a path, looking inside lists along the way."""
    if isinstance(value, list):
        return [found for item in value for found in reach(item, path)]
    if not path:
        return [value]
    return reach(value.get(path[0]), path[1:]) if isinstance(value, dict) else []
