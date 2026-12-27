# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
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

A path can also hold {scope}, which becomes accounts/<id> or zones/<id>.
"""

from __future__ import annotations

import re

from ansible.module_utils.basic import AnsibleModule, env_fallback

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

HOLE = re.compile(r"\{(\w+)\}")
CLOUDFLARE_ID = re.compile(r"^[0-9a-f]{32}$")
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

    def resolve_scopes(self):
        """Turn an account or zone name into its ID."""
        for option, kind in SCOPES.items():
            value = self.params.get(option)
            if not value or CLOUDFLARE_ID.match(value):
                continue
            found = [i for i in self.client.paginate("/" + kind, {"name": value}) if i.get("name") == value]
            if len(found) != 1:
                raise ResourceError(
                    "%s: found %s named %r. Give its 32-character ID, or check that the token can read it."
                    % (option, "no " + kind if not found else "%d %s" % (len(found), kind), value)
                )
            self.params[option] = found[0]["id"]

    def path(self, template, object_id=None):
        def fill(match):
            name = match.group(1)
            if name == "scope":
                return next("%s/%s" % (k, quote_segment(self.params[o])) for o, k in SCOPES.items() if self.params.get(o))
            value = object_id if name == "id" and object_id is not None else self.params.get(name)
            if value in (None, ""):
                raise ResourceError("The option %s is needed for this %s." % (name, self.label))
            return quote_segment(value)

        return HOLE.sub(fill, template)

    @property
    def label(self):
        return self.definition["name"].replace("_", " ")

    def query(self):
        given = self.definition.get("path_query") or {}
        return dict((wire, self.params[name]) for name, wire in given.items() if self.params.get(name) is not None)

    def headers(self):
        out = dict(self.definition.get("headers") or {})
        for name, header in (self.definition.get("option_headers") or {}).items():
            if self.params.get(name) is not None:
                out[header] = str(self.params[name])
        return out

    def call(self, action, object_id=None, body=None):
        method, template = self.definition[action][:2]
        if len(self.definition[action]) > 2:
            body = self.definition[action][2]
        if action == "create" and self.definition.get("body") == "list":
            body = [body]
        path = self.path(template, object_id)
        return self.client.result(method, path, query=self.query(), body=body, headers=self.headers())

    def identify(self, body):
        """Return an API object's ID."""
        return body.get(self.id_field) if isinstance(body, dict) else None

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
        if not found:
            return None
        if len(found) > 1:
            ids = ", ".join(str(self.identify(i)) for i in found[:10])
            raise ResourceError(
                "%d %s objects match %s (%s). Set id, or add options to match_on so only one matches."
                % (len(found), self.label, self.describe_match(), ids)
            )
        object_id = self.identify(found[0])
        if read and object_id is not None:
            return self.get(object_id) or found[0]
        return found[0]

    def get(self, object_id):
        if not self.definition.get("read"):
            wanted = [i for i in self.all() if str(self.identify(i)) == str(object_id)]
            return wanted[0] if wanted else None
        path = self.path(self.definition["read"][1], object_id)
        found = self.client.get_or_none(path, query=self.query(), headers=self.headers())
        if isinstance(found, list):
            return found[0] if found else None
        return found or None

    def all(self, query=None):
        query = dict(self.query(), **(query or {}))
        return self.client.paginate(self.path(self.definition["list"]), query, headers=self.headers())

    def match_options(self):
        return self.params.get("match_on") or self.definition.get("match") or []

    def matches(self):
        """Return every existing object whose identifying options equal the user's."""
        options = [n for n in self.match_options() if self.params.get(n) is not None]
        if not options:
            needed = " or ".join(["id", "all of " + ", ".join(self.match_options())] if self.match_options() else ["id"])
            raise ResourceError("Set %s so the module can tell which %s you mean." % (needed, self.label))
        known = self.definition.get("query") or {}
        query = dict((parameter, self.option(path)) for path, parameter in known.items())
        wanted = to_wire(self.fields, dict((n, self.params[n]) for n in options))
        by_wire = dict((self.fields[n].get("wire", n), self.fields[n]) for n in options if n in self.fields)
        return [
            item
            for item in self.all(query)
            if isinstance(item, dict) and all(same(by_wire[w], v, item.get(w)) for w, v in wanted.items())
        ]

    def option(self, path):
        """Return an option's value from its dotted path, or None."""
        value = self.params
        for part in path.split("."):
            value = value.get(part) if isinstance(value, dict) else None
        return value

    def describe_match(self):
        return ", ".join("%s=%s" % (n, self.params[n]) for n in self.match_options() if self.params.get(n) is not None)

    def present(self):
        """Create or update the object, and return (changed, before, after)."""
        current = self.find()
        desired = to_wire(self.fields, self.params)
        if current is None:
            return self.create(desired)

        object_id = self.identify(current)
        changed = differences(self.fields, desired, current)
        if self.params.get("update_secrets") == "always":
            changed += [w for w in unknown_secrets(self.fields, desired, current) if w not in changed]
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

    def option_names(self, wires):
        names = dict((field.get("wire", name), name) for name, field in self.fields.items())
        return [names.get(w, w) for w in wires]

    def immutable(self, changed):
        fixed = self.definition.get("immutable") or []
        return [n for n in self.option_names(changed) if n in fixed]

    def create(self, desired):
        missing = [n for n in self.definition.get("required") or [] if self.params.get(n) is None]
        if missing:
            raise ResourceError(
                "This %s doesn't exist yet, and creating it needs: %s." % (self.label, ", ".join(missing))
            )
        body = dict((k, v) for k, v in (self.definition.get("defaults") or {}).items() if k not in desired)
        body.update(desired)
        if self.check_mode:
            return True, None, body
        return True, None, self.settle(self.call("create", body=body), body)

    def update(self, current, object_id, desired, changed):
        keep = writable(self.fields, current)
        full = merge(self.fields, keep, desired)
        body = full
        if self.definition["update"][0] == "PATCH":
            hidden = unknown_secrets(self.fields, desired, current)
            body = dict((k, v) for k, v in full.items() if k in changed or k in hidden)
        if self.check_mode:
            return True, current, merge(self.fields, current, desired)
        return True, current, self.settle(self.call("update", object_id, body), dict(current, **body), object_id)

    def recreate(self, current, object_id, desired, fixed):
        if not self.params.get("recreate"):
            raise ResourceError(
                "Cloudflare can't change %s on an existing %s. Set recreate=true to delete it and create it again, "
                "which gives it a new ID." % (", ".join(fixed), self.label)
            )
        body = merge(self.fields, writable(self.fields, current), desired)
        if self.check_mode:
            return True, current, body
        self.call("delete", object_id)
        return True, current, self.settle(self.call("create", body=body), body)

    def settle(self, reply, sent, object_id=None):
        """Return the object after a write, reading it back when the reply doesn't include it."""
        if isinstance(reply, list) and len(reply) == 1:
            reply = reply[0]
        if isinstance(reply, dict) and (self.identify(reply) is not None or set(sent) & set(reply)):
            return reply
        read = self.definition.get("read")
        if read and ("{id}" not in read[1] or object_id):
            return self.get(object_id) or sent
        return sent

    def absent(self):
        """Delete the object if it exists, and return (changed, before, after)."""
        current = self.find()
        if current is None or self.is_off(current):
            return False, None, None
        if self.check_mode:
            return True, current, None
        try:
            self.call("delete", self.identify(current))
        except CloudflareError as error:
            if error.status != 404:
                raise
        if self.is_setting:
            # Deleting a setting returns it to its default, which it may already have had.
            return self.get(None) != current, current, None
        return True, current, None

    @property
    def is_setting(self):
        read = self.definition.get("read")
        return bool(read and not self.definition.get("list") and HOLE.findall(read[1]) in (["scope"], ["account_id"], ["zone_id"]))

    def is_off(self, current):
        gone = self.definition.get("gone") or {}
        return bool(gone) and all(current.get(name) in values for name, values in gone.items())


def secret_free(tree, body):
    """Replace secret values so they never reach --diff output."""
    if not isinstance(body, dict):
        return body
    out = {}
    for name, value in body.items():
        field = tree.get(name, {})
        nested = field.get("fields")
        if (field.get("secret") or field.get("hidden")) and value not in (None, ""):
            value = "VALUE_HIDDEN"
        elif nested and field.get("map") and isinstance(value, dict):
            value = dict((k, secret_free(nested, v)) for k, v in value.items())
        elif nested and isinstance(value, list):
            value = [secret_free(nested, v) for v in value]
        elif nested:
            value = secret_free(nested, value)
        out[name] = value
    return out


def run_module(definition, argument_spec, resource_class=Resource, **kwargs):
    """Run a resource module from its definition."""
    spec = auth_argument_spec()
    spec.update(argument_spec)
    module = AnsibleModule(argument_spec=spec, supports_check_mode=True, **kwargs)
    try:
        client = CloudflareClient.from_params(module.params)
        resource = resource_class(client, definition, module.params, module.check_mode)
        resource.resolve_scopes()
        wanted = module.params.get("state") or "present"
        changed, before, after = resource.absent() if wanted == "absent" else resource.present()
    except ResourceError as error:
        module.fail_json(msg=str(error))
    except CloudflareError as error:
        module.fail_json(msg=error.message, **error.as_result())
    module.exit_json(**present_result(resource, changed, before, after))


def present_result(resource, changed, before, after):
    """Build the values a resource module returns."""
    tree = resource.fields
    old, new = (from_wire(tree, b) if b is not None else None for b in (before, after))
    result = dict(changed=changed, resource=new if new is not None else {})
    result["id"] = resource.identify(after if after is not None else before)
    if changed:
        result["diff"] = dict(before=secret_free(tree, old) or {}, after=secret_free(tree, new) or {})
    return result
