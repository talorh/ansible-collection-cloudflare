"""Accept the name of another object wherever Cloudflare wants its ID.

A definition says which options hold an ID with "ref" in the field tree, or in path_refs for the options in a path. Each
value is a key of the definition's targets, which say how to look a name up:

list        path that lists the objects. Placeholders are the module's options, or ones beside the reference
name        API field that holds the name. It can be dotted, such as user.email
id          API field that holds the ID
label       what to call the object in messages
list_query  query parameters to send
dead        values that mean an object no longer exists, as in the definition
"""

from __future__ import annotations

import re

from ansible_collections.talorh.cloudflare.plugins.module_utils.client import quote_segment

HOLE = re.compile(r"\{(\w+)\}")
LOOKS_LIKE_ID = re.compile(r"^([0-9a-f]{32}|[0-9a-f]{8}-([0-9a-f]{4}-){3}[0-9a-f]{12})$", re.IGNORECASE)
SHOWN = 10


class AmbiguousReference(Exception):
    """More than one object has that name, which is a mistake to stop for and never a missing object."""


class MissingReference(Exception):
    """There is no object with that name."""


class References:
    """Replace names with IDs in a module's options."""

    def __init__(self, resource):
        self.resource = resource
        self.targets = resource.definition.get("targets") or {}
        self.listed = {}

    def resolve(self, on_missing):
        """Change the resource's options in place. on_missing(option, message) can raise, or return to keep the name."""
        params = self.resource.params
        for option, ref in (self.resource.definition.get("path_refs") or {}).items():
            if params.get(option) is not None:
                params[option] = self.value(ref, params[option], params, option, on_missing)
        params.update(self.walk(self.resource.fields, params, "", on_missing))

    def walk(self, tree, values, prefix, on_missing):
        """Return a copy of a dictionary of options with its names replaced."""
        out = dict(values)
        for name, field in tree.items():
            value = out.get(name)
            if value is None:
                continue
            option = prefix + name
            nested = field.get("fields")
            if field.get("ref"):
                out[name] = self.value(field["ref"], value, out, option, on_missing)
            elif nested and field.get("map") and isinstance(value, dict):
                out[name] = dict(
                    (k, self.walk(nested, v, "%s.%s." % (option, k), on_missing) if isinstance(v, dict) else v)
                    for k, v in value.items()
                )
            elif nested and isinstance(value, dict):
                out[name] = self.walk(nested, value, option + ".", on_missing)
            elif nested and isinstance(value, list):
                out[name] = [
                    self.walk(nested, v, option + ".", on_missing) if isinstance(v, dict) else v for v in value
                ]
        return out

    def value(self, ref, value, beside, option, on_missing):
        if isinstance(value, list):
            return [self.value(ref, v, beside, option, on_missing) for v in value]
        if isinstance(value, dict):
            return dict((k, self.value(ref, v, beside, option, on_missing)) for k, v in value.items())
        if not isinstance(value, str) or not value or LOOKS_LIKE_ID.match(value):
            return value
        try:
            return self.find(self.targets[ref], value, beside)
        except MissingReference as error:
            on_missing(option, "%s: %s" % (option, error))
            return value

    def find(self, target, name, beside):
        """Return the ID of the object with a name. Something that is already an ID stays as it is."""
        items = self.items(target, beside)
        ids = [item[target["id"]] for item in items if dotted(item, target["name"]) == name]
        if len(set(ids)) == 1:
            return ids[0]
        if len(ids) > 1:
            raise AmbiguousReference(
                "%d of your %ss are called %r. Use an ID: %s."
                % (len(ids), target["label"], name, ", ".join(ids[:SHOWN]))
            )
        if any(str(item[target["id"]]) == name for item in items):
            return name
        known = sorted(set(str(dotted(item, target["name"])) for item in items))
        there = ", ".join(known[:SHOWN]) + (" and %d more" % (len(known) - SHOWN) if len(known) > SHOWN else "")
        raise MissingReference(
            "There is no %s called %r. %s"
            % (target["label"], name, "Known names: %s." % there if known else "There are none.")
        )

    def items(self, target, beside):
        path = self.path(target["list"], beside)
        if path not in self.listed:
            dead = target.get("dead") or {}
            self.listed[path] = [
                item
                for item in self.resource.client.paginate(path, target.get("list_query"))
                if isinstance(item, dict)
                and item.get(target["id"]) is not None
                and not any(item.get(k) in v or ("*" in v and item.get(k)) for k, v in dead.items())
            ]
        return self.listed[path]

    def path(self, template, beside):
        """Fill in a list's path. Something in a zone can use something in the account that has the zone."""
        params = self.resource.params
        if "{account_id}" in template and not params.get("account_id") and params.get("zone_id"):
            zone = self.resource.client.result("GET", self.resource.path("/zones/{zone_id}"))
            template = template.replace("{account_id}", zone["account"]["id"])
        for name in HOLE.findall(template):
            if params.get(name) is None and beside.get(name) is not None:
                template = template.replace("{%s}" % name, quote_segment(beside[name]))
        return self.resource.path(template)


def dotted(item, path):
    for part in path.split("."):
        item = item.get(part) if isinstance(item, dict) else None
    return item
