"""Bring one Cloudflare object to the state a module's options describe.

Every resource module passes a definition to run_module. Its keys are:

name       the resource's name, used in messages
fields     the field tree (see fields.py) of the options sent in the request body
create     [method, path] pairs. Placeholders in a path are option names, and {id} is the object's ID
read
update
delete     can have a third item, the body to send
list       path that lists every object of this kind
id         the API field that holds the object's ID
match      options that identify an existing object when the ID isn't given
query      match options the list endpoint can filter on, as {option: query parameter}
required   options needed to create the object
defaults   API values sent on create when the user doesn't set the option
immutable  options that can't be changed after the object is created
path_query options sent as query parameters, as {option: query parameter}
headers    headers sent with every request
option_headers  options sent as headers, as {option: header}
gone       values that mean a setting is already off, as {API field: [value, ...]}
body       "list" when the create call takes a list with one object in it
whole      the API name of the one option that is the entire request and reply, such as a list of rules
dead       values that mean an object no longer exists, as {API field: [value, ...]}, or ["*"] for any value
list_query query parameters to send with every list request
read_query options sent as query parameters when reading, as {option: query parameter}
missing    API error codes that mean the object doesn't exist, for endpoints that don't answer 404
complete_list  true when the list has everything about each object, so there is no need to read them one by one
sensitive  paths of secrets that Cloudflare makes and returns, such as a token, which --diff hides
masked     paths of secret options under names the user chooses, which an argument spec can't mark as secret
slow_list  true when a new object takes a few seconds to appear in the list
targets    how to find the ID of another object from its name (see references.py)
path_refs  options in a path that can hold a name, as {option: target}
partial    true when a PUT keeps the fields left out of it

A path can also hold {scope}, which becomes accounts/<id> or zones/<id>.
"""

from __future__ import annotations

import re
import traceback

from ansible.module_utils.basic import AnsibleModule, env_fallback
from ansible.module_utils.common.text.converters import to_native

from ansible_collections.talorh.cloudflare.plugins.module_utils.client import (
    CloudflareClient,
    CloudflareError,
    auth_argument_spec,
    quote_segment,
)
from ansible_collections.talorh.cloudflare.plugins.module_utils.fields import (
    differences,
    from_wire,
    merge,
    same,
    to_wire,
    unknown_secrets,
    writable,
)
from ansible_collections.talorh.cloudflare.plugins.module_utils.references import AmbiguousReference, References

HOLE = re.compile(r"\{(\w+)\}")
CLOUDFLARE_ID = re.compile(r"^[0-9a-f]{32}$")
LIST_WAITS, LIST_PAUSE = 15, 2  # up to 30 seconds
HIDDEN = "VALUE_HIDDEN"
SCOPES = {"account_id": "accounts", "zone_id": "zones"}


def scope_argument_spec(name, required=True):
    """Return the option for an account or zone, which may be an ID or a name."""
    spec = dict(type="str", fallback=(env_fallback, ["CLOUDFLARE_%s" % name.upper()]))
    if required:
        spec["required"] = True
    return {name: spec}


class ResourceError(Exception):
    """A request the module can't carry out, explained for the user."""


class Resource:
    """Find, compare, create, update and delete one object."""

    def __init__(self, client, definition, params, check_mode=False):
        self.client = client
        self.definition = definition
        self.params = dict(params)
        self.check_mode = check_mode
        self.fields = definition.get("fields") or {}
        self.id_field = definition.get("id") or "id"
        self.warnings = []
        self.orphan = False

    def resolve_scopes(self):
        """Turn an account or zone name into its ID."""
        for option, kind in SCOPES.items():
            value = self.params.get(option)
            if value and CLOUDFLARE_ID.match(value.lower()):
                self.params[option] = value.lower()
                continue
            if not value:
                continue
            if option == "zone_id":
                value = value.lower()  # a domain name means the same in capitals
            found = [i for i in self.client.paginate("/" + kind, {"name": value}) if i.get("name") == value]
            if len(found) != 1:
                raise ResourceError(
                    "%s: found %s named %r. Give its 32-character ID, or check that the token can read it."
                    % (option, "no " + kind if not found else "%d %s" % (len(found), kind), value)
                )
            self.params[option] = found[0]["id"]

    def resolve_references(self):
        """Turn the names of other objects into their IDs."""
        if not self.definition.get("targets"):
            return
        absent = self.params.get("state") == "absent"
        inside = self.definition.get("path_refs") or {}

        def on_missing(option, message):
            identifies = option in inside or option in self.match_options()
            if absent or self.check_mode:
                # Nothing can exist inside an object that doesn't, and check mode may be ahead of an earlier task.
                self.orphan = self.orphan or identifies
                if not absent:
                    self.warnings.append(message + " This is fine if an earlier task creates it.")
                return
            raise ResourceError(message)

        try:
            References(self).resolve(on_missing)
        except AmbiguousReference as error:
            raise ResourceError(str(error))

    def prepare(self):
        """Adjust the options before anything is looked up. Subclasses use this."""

    def tidy(self, body):
        """Return an object from the API in the shape its options have. Subclasses use this."""
        return body

    def path(self, template, object_id=None):
        """Fill in the placeholders of an API path."""

        def fill(match):
            name = match.group(1)
            if name == "scope":
                return next(
                    "%s/%s" % (k, quote_segment(self.params[o])) for o, k in SCOPES.items() if self.params.get(o)
                )
            value = object_id if name == "id" and object_id is not None else self.params.get(name)
            if value in (None, ""):
                raise ResourceError("The option %s is needed for this %s." % (name, self.label))
            return quote_segment(value)

        return HOLE.sub(fill, template)

    @property
    def label(self):
        """Return what to call this kind of object in messages."""
        return self.definition["name"].replace("_", " ")

    def query(self, reading=False):
        """Return the options that go in the query string."""
        given = dict(self.definition.get("path_query") or {})
        if reading:
            given.update(self.definition.get("read_query") or {})
        return dict((wire, self.params[name]) for name, wire in given.items() if self.params.get(name) is not None)

    def headers(self):
        """Return the headers that this kind of object needs, and the options that are sent as one."""
        out = dict(self.definition.get("headers") or {})
        for name, header in (self.definition.get("option_headers") or {}).items():
            if self.params.get(name) is not None:
                out[header] = str(self.params[name])
        return out

    def call(self, action, object_id=None, body=None):
        """Send the request for create, read, update or delete. Subclasses change what is sent here."""
        method, template = self.definition[action][:2]
        if len(self.definition[action]) > 2:
            body = self.definition[action][2]
        elif isinstance(body, dict) and self.whole:
            body = body.get(self.whole)
        if action == "create" and self.definition.get("body") == "list":
            body = [body]
        path = self.path(template, object_id)
        return self.client.result(method, path, query=self.query(), body=body, headers=self.headers())

    def identify(self, body):
        """Return an API object's ID."""
        return body.get(self.id_field) if isinstance(body, dict) else None

    @property
    def whole(self):
        """Return the option that is the whole body, for an API that takes a bare list."""
        return self.definition.get("whole")

    def usable(self, found):
        """Return an object from a reply in its usual shape, or None when there isn't one."""
        if self.whole and not isinstance(found, dict):
            found = {self.whole: found if isinstance(found, list) else []}
        if isinstance(found, list):
            if len(found) > 1:
                raise ResourceError("Cloudflare returned %d objects for one %s." % (len(found), self.label))
            found = found[0] if found else None
        if not isinstance(found, dict) or not found or self.is_dead(found):
            return None
        return self.tidy(found)

    def is_dead(self, found):
        """Say whether Cloudflare still shows an object that was deleted."""
        dead = self.definition.get("dead") or {}
        return any(found.get(name) in values or ("*" in values and found.get(name)) for name, values in dead.items())

    def existing(self):
        """Return the existing object, or None. Nothing can exist inside an object that doesn't."""
        return None if self.orphan else self.find()

    def find(self):
        """Return the existing object, or None."""
        read = self.definition.get("read")
        if read and "{id}" not in read[1]:
            return self.get(None)
        if self.params.get("id"):
            return self.get(self.params["id"])
        if not self.definition.get("list"):
            return None
        found = self.matches()
        if read:
            # A list can still show an object that has just been deleted, so read each one.
            found = [i for i in (self.get(self.identify(i)) if self.identify(i) else i for i in found) if i is not None]
        if not found:
            return None
        if len(found) > 1:
            ids = ", ".join(str(self.identify(i)) for i in found[:10])
            raise ResourceError(
                "%d %s objects match %s (%s). Set id, or add options to match_on so only one matches."
                % (len(found), self.label, self.describe_match(), ids)
            )
        return found[0]

    def get(self, object_id):
        """Read one object, or return None when it doesn't exist."""
        if not self.definition.get("read"):
            wanted = [i for i in self.all() if str(self.identify(i)) == str(object_id)]
            return wanted[0] if wanted else None
        path = self.path(self.definition["read"][1], object_id)
        try:
            found = self.client.get_or_none(path, query=self.query(reading=True), headers=self.headers())
        except CloudflareError as error:
            if not self.is_missing(error):
                raise
            found = None
        return self.usable(found)

    def is_missing(self, error):
        """Say whether an error only means that the object doesn't exist."""
        return error.status == 404 or bool(set(error.codes) & set(self.definition.get("missing") or []))

    def all(self, query=None):
        """Return every object of this kind."""
        query = dict(self.definition.get("list_query") or {}, **dict(self.query(reading=True), **(query or {})))
        found = self.client.paginate(self.path(self.definition["list"]), query, headers=self.headers())
        items = [item for item in map(self.usable, found) if item is not None]
        # A few lists repeat an object on every page.
        return list(dict((self.identify(item) or index, item) for index, item in enumerate(items)).values())

    def complete(self, body):
        """Return an object with the parts that reading it on its own leaves out. Subclasses use this."""
        return body

    def match_options(self):
        """Return the options that identify an object without its ID."""
        return self.params.get("match_on") or self.definition.get("match") or []

    def matches(self):
        """Return every existing object whose identifying options equal the user's."""
        options = [n for n in self.match_options() if self.params.get(n) is not None]
        if not options:
            names = self.match_options()
            some = ("one or more of " if len(names) > 1 else "") + ", ".join(names)
            needed = " or ".join(["id", some] if names else ["id"])
            raise ResourceError("Set %s so the module can tell which %s you mean." % (needed, self.label))
        empty = [n for n in options if self.params[n] in ("", [], {})]
        if empty:
            # An empty value would match every object that has nothing there.
            raise ResourceError(
                "%s is empty, so it can't say which %s you mean. Give it a value or leave it out."
                % (", ".join(empty), self.label)
            )
        known = self.definition.get("query") or {}
        query = dict((parameter, self.option(path)) for path, parameter in known.items())
        wanted = to_wire(self.fields, dict((n, self.params[n]) for n in options))
        by_wire = dict((self.fields[n].get("wire", n), self.fields[n]) for n in options if n in self.fields)
        if len(by_wire) != len(options):
            # An option that can't be compared would be left out, and then every object would match.
            raise ResourceError("This module can't find a %s by %s." % (self.label, ", ".join(options)))
        # A value that Cloudflare leaves out identifies nothing, or the module would take the first object it sees.
        return [
            item
            for item in self.all(query)
            if all(item.get(w) is not None and same(by_wire[w], v, item.get(w)) for w, v in wanted.items())
        ]

    def option(self, path):
        """Return an option's value from its dotted path, or None."""
        value = self.params
        for part in path.split("."):
            value = value.get(part) if isinstance(value, dict) else None
        return value

    def describe_match(self):
        return ", ".join("%s=%s" % (n, self.params[n]) for n in self.match_options() if self.params.get(n) is not None)

    def wanted(self, current):
        """Return the user's options as the API names them. Subclasses can look at the existing object, or None."""
        return to_wire(self.fields, self.params)

    def present(self):
        """Create or update the object, and return (changed, before, after)."""
        current = self.existing()
        if current is None and self.params.get("id") and "id" not in self.fields and not self.orphan:
            # Creating one instead would make another object on every run.
            raise ResourceError(
                "There is no %s with the id %s. Remove id to create one." % (self.label, self.params["id"])
            )
        desired = self.wanted(current)
        if current is None or (self.is_off(current) and self.definition["create"] != self.definition.get("update")):
            return self.create(desired)

        object_id = self.identify(current)
        changed = self.changes(desired, current)
        if not changed:
            return False, current, current
        fixed = self.immutable(changed)
        if fixed:
            return self.recreate(current, object_id, desired, fixed)
        if not self.definition.get("update"):
            raise ResourceError(
                "Cloudflare can't change a %s once it exists (%s differ). Delete it first, then create it again."
                % (self.label, ", ".join(self.option_names(changed)))
            )
        return self.update(current, object_id, desired, changed)

    def changes(self, desired, current):
        """Return the API names of the settings that are different, or that the user always wants to send."""
        changed = differences(self.fields, desired, current)
        if self.params.get("update_secrets") == "always":
            changed += [w for w in unknown_secrets(self.fields, desired, current) if w not in changed]
        return changed

    def option_names(self, wires):
        names = dict((field.get("wire", name), name) for name, field in self.fields.items())
        return [names.get(w, w) for w in wires]

    def immutable(self, changed):
        """Return the options among the changed ones that Cloudflare can't change."""
        fixed = self.definition.get("immutable") or []
        return [n for n in self.option_names(changed) if n in fixed]

    def check_secrets(self, tree, desired, verb, path=""):
        """Ask for any secret that Cloudflare needs. It is only missing after an export, which can't read secrets."""
        for name, field in tree.items():
            value = desired.get(field.get("wire", name))
            if field.get("needed") and value is None:
                raise ResourceError("To %s this %s, set %s%s too." % (verb, self.label, path, name))
            for part in value if isinstance(value, list) else [value]:
                if field.get("fields") and not field.get("map") and isinstance(part, dict):
                    self.check_secrets(field["fields"], part, verb, "%s%s." % (path, name))

    def check_create(self, desired):
        """Fail when something that creating needs is missing. Subclasses add to this.

        recreate() relies on it to find every mistake before it deletes the old object.
        """
        missing = [
            name
            for name in self.definition.get("required") or []
            if self.params.get(name) is None and desired.get(self.fields.get(name, {}).get("wire", name)) is None
        ]
        if missing:
            raise ResourceError(
                "This %s doesn't exist yet, and creating it needs: %s." % (self.label, ", ".join(missing))
            )
        self.check_secrets(self.fields, desired, "create")
        self.path(self.definition["create"][1])

    def create(self, desired):
        self.check_create(desired)
        body = dict((k, v) for k, v in (self.definition.get("defaults") or {}).items() if k not in desired)
        body.update(desired)
        if self.check_mode:
            self.preview("create", None, body)
            return True, None, body
        after = self.settle(self.call("create", body=body), body)
        if self.definition.get("slow_list"):
            self.wait_until_listed(self.identify(after))
        return True, None, after

    def as_named(self, body):
        """Return options that name an object without being part of it. Subclasses use this for resource_info."""
        return {}

    def wait_until_listed(self, object_id):
        """Wait for a list that shows new objects late, or running the module again would create a second one."""
        for _attempt in range(LIST_WAITS):
            if any(self.identify(item) == object_id for item in self.all()):
                return
            self.client.sleep(LIST_PAUSE)
        self.warnings.append(
            "Cloudflare doesn't list the new %s yet. Wait a minute before you run this again." % self.label
        )

    def update(self, current, object_id, desired, changed):
        keep = writable(self.fields, current)
        full = merge(self.fields, keep, desired)
        body = full
        if self.definition["update"][0] == "PATCH" or self.definition.get("partial"):
            hidden = unknown_secrets(self.fields, desired, current)
            body = dict((k, v) for k, v in full.items() if k in changed or k in hidden)
            # A part that is sent replaces the old one, so a secret inside it has to be there.
            sent = dict((n, f) for n, f in self.fields.items() if f.get("wire", n) in body)
            self.check_secrets(sent, body, "change")
        else:
            self.check_secrets(self.fields, full, "change")
        if self.check_mode:
            self.preview("update", object_id, body)
            return True, current, merge(self.fields, current, desired)
        after = self.settle(self.call("update", object_id, body), dict(current, **body), object_id)
        if object_id is not None and self.identify(after) is None:
            after = dict(after, **{self.id_field: object_id})
        return True, current, after

    def preview(self, action, object_id, body):
        """Check a write in check mode without making it. Subclasses use this."""

    def recreate(self, current, object_id, desired, fixed):
        if not self.params.get("recreate"):
            raise ResourceError(
                "Cloudflare can't change %s on an existing %s. Set recreate=true to delete it and create it again, "
                "which gives it a new ID." % (", ".join(fixed), self.label)
            )
        body = merge(self.fields, writable(self.fields, current), desired)
        # Everything that creating needs is checked before the old object goes, or nothing would be left.
        self.check_create(body)
        if self.check_mode:
            self.preview("create", None, body)
            return True, current, body
        return True, current, self.replace(object_id, lambda: self.create(body)[2])

    def replace(self, object_id, create):
        """Delete an object, then create the one that takes its place, and say so if only the first half worked."""
        self.call("delete", object_id)
        gone = "The old %s has already been deleted, and creating the new one failed. " % self.label
        try:
            return create()
        except CloudflareError as error:
            error.message = gone + error.message
            raise
        except ResourceError as error:
            raise ResourceError(gone + str(error))

    def settle(self, reply, sent, object_id=None):
        """Return the object after a write, reading it back when the reply doesn't include it."""
        if self.whole or not isinstance(reply, list) or len(reply) == 1:
            reply = self.usable(reply)
        if isinstance(reply, dict) and (self.identify(reply) is not None or set(sent) & set(reply)):
            return reply
        read = self.definition.get("read")
        if read and ("{id}" not in read[1] or object_id):
            return self.get(object_id) or sent
        return sent

    def absent(self):
        """Delete the object if it exists, and return (changed, before, after)."""
        current = self.existing()
        if current is None or self.is_off(current):
            return False, None, None
        if self.check_mode:
            return True, current, None
        try:
            self.call("delete", self.identify(current))
        except CloudflareError as error:
            if not self.is_missing(error):
                raise
            # Some objects stay listed once they are gone, such as a revoked certificate, so this isn't a change.
            return False, None, None
        if self.is_setting:
            # Deleting a setting returns it to its default, which it may already have had.
            return self.get(None) != current, current, None
        return True, current, None

    @property
    def is_setting(self):
        """Say whether there is only one of these in an account or zone, so deleting it means going back to its default."""
        read = self.definition.get("read")
        return bool(
            read
            and not self.definition.get("list")
            and HOLE.findall(read[1]) in (["scope"], ["account_id"], ["zone_id"])
        )

    def is_off(self, current):
        """Say whether a setting is off, which is the same as not being there."""
        gone = self.definition.get("gone") or {}
        return bool(gone) and all(current.get(name) in values for name, values in gone.items())


def _plain(name):
    return name.replace("_", "").replace("-", "").lower()


def _hide(value, parts):
    """Replace what is at a path. A path goes through every item of a list, and ignores how a name is cased."""
    if isinstance(value, list):
        return [_hide(item, parts) for item in value]
    if not isinstance(value, dict):
        return value
    out = {}
    for key, inner in value.items():
        if _plain(key) != parts[0]:
            out[key] = inner
        elif len(parts) > 1:
            out[key] = _hide(inner, parts[1:])
        else:
            out[key] = inner if inner in (None, "") else HIDDEN
    return out


def secret_free(tree, body, sensitive=()):
    """Replace secret values so they never reach --diff output.

    sensitive lists the paths of secrets that Cloudflare makes itself, which aren't options and so aren't in the tree.
    """
    for path in sensitive or ():
        body = _hide(body, [_plain(part) for part in path.split(".")])
    return _options_secret_free(tree, body)


def masked_values(paths, params):
    """Return the secret values at option paths that argument specs can't mark, where * stands for any name."""
    found = set()

    def walk(value, parts):
        if isinstance(value, list):
            for item in value:
                walk(item, parts)
        elif not parts:
            if isinstance(value, (str, bytes)) and value:
                found.add(to_native(value))
        elif isinstance(value, dict):
            for inner in value.values() if parts[0] == "*" else [value.get(parts[0])]:
                walk(inner, parts[1:])

    for path in paths or ():
        walk(params, path.split("."))
    return found


def _options_secret_free(tree, body):
    if not isinstance(body, dict):
        return body
    out = {}
    for name, value in body.items():
        field = tree.get(name, {})
        nested = field.get("fields")
        if (field.get("secret") or field.get("private")) and value not in (None, "", [], {}):
            value = HIDDEN
        elif nested and field.get("map") and isinstance(value, dict):
            value = dict((k, _options_secret_free(nested, v)) for k, v in value.items())
        elif nested and isinstance(value, list):
            value = [_options_secret_free(nested, v) for v in value]
        elif nested:
            value = _options_secret_free(nested, value)
        out[name] = value
    return out


def unexpected(error):
    """Say that a failure is a bug in the module, so it gets reported and not worked around."""
    return "The module failed in a way it should handle (%s: %s). Please report it." % (type(error).__name__, error)


def run_module(definition, argument_spec, resource_class=Resource, **kwargs):
    """Run a resource module from its definition."""
    spec = auth_argument_spec()
    spec.update(argument_spec)
    module = AnsibleModule(argument_spec=spec, supports_check_mode=True, **kwargs)
    module.no_log_values.update(masked_values(definition.get("masked"), module.params))
    try:
        client = CloudflareClient.from_params(module.params)
        resource = resource_class(client, definition, module.params, module.check_mode)
        resource.resolve_scopes()
        resource.resolve_references()
        resource.prepare()
        wanted = module.params.get("state") or "present"
        changed, before, after = resource.absent() if wanted == "absent" else resource.present()
    except ResourceError as error:
        module.fail_json(msg=str(error))
    except CloudflareError as error:
        module.fail_json(msg=error.message, **error.as_result())
    except Exception as error:  # a reply in a shape nobody expected
        module.fail_json(msg=unexpected(error), exception=traceback.format_exc())
    for warning in resource.warnings:
        module.warn(warning)
    module.exit_json(**present_result(resource, changed, before, after))


def present_result(resource, changed, before, after):
    """Build the values a resource module returns."""
    tree = resource.fields
    old, new = (from_wire(tree, b) if b is not None else None for b in (before, after))
    result = dict(changed=changed, resource=new if new is not None else {})
    result["id"] = resource.identify(after if after is not None else before)
    if changed:
        sensitive = resource.definition.get("sensitive")
        result["diff"] = dict(
            before=secret_free(tree, old, sensitive) or {}, after=secret_free(tree, new, sensitive) or {}
        )
    return result
