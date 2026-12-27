"""Work out each module's definition: its endpoints, ID, and how to match an existing object."""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from .calls import SDK, Call, resource_calls
from .model import Field, model_struct, resource_fields, scopes, tag_values
from .openapi import OpenAPI

SCOPE = "/{account_or_zone}/{account_or_zone_id}/"
WRITES = ("POST", "PUT", "PATCH")
MATCH_FIRST = ("name", "hostname", "title", "label", "domain", "email", "url", "pattern", "host", "tag")


@dataclass
class Resource:
    """Everything the templates need to write one module."""

    name: str
    fields: dict[str, Field]
    scopes: list[str]
    create: tuple[str, str] | None = None
    read: tuple[str, str] | None = None
    update: tuple[str, str] | None = None
    delete: tuple[str, str] | None = None
    list_path: str | None = None
    id_field: str = "id"
    match: list[str] = field(default_factory=list)
    query: dict[str, str] = field(default_factory=dict)
    problems: list[str] = field(default_factory=list)

    @property
    def paths(self) -> list[str]:
        return [e[1] for e in (self.create, self.read, self.update, self.delete) if e]

    @property
    def uses_id(self) -> bool:
        return any("{id}" in p for p in self.paths)


def go_names(service: dict) -> dict[str, str]:
    out = {}
    for item in service["structs"].get(model_struct(service), []):
        tags = tag_values(item.get("tag", ""))
        if "tfsdk" in tags:
            out[item["name"]] = tags["tfsdk"][0]
    return out


def option_path(
    call: Call, names: dict[str, str], fields: dict[str, Field], own_ids: set[str]
) -> tuple[str, str | None]:
    """Rewrite a call's placeholders to option names. The object's own ID becomes {id}."""
    path, identity = call.path.replace(SCOPE, "/{scope}/"), None
    for label, go in call.fields:
        if label in ("account_or_zone", "account_or_zone_id"):
            continue
        name = names.get(go) or (label if label in fields else None)
        if name is None and label in ("account_id", "zone_id"):
            name = label
        known = fields.get(name) if name else None
        given_id = known and known.where == "path" and not known.required and name not in ("account_id", "zone_id")
        if name is None or name in own_ids or given_id or (known and not known.is_option) or name == "id":
            identity = name or "id"
            path = path.replace("{%s}" % label, "{id}")
            if given_id and name != "id":
                fields.pop(name)
                own_ids.add(name)
        else:
            path = path.replace("{%s}" % label, "{%s}" % name)
    return path, identity


def pick(calls: list[Call], methods: tuple[str, ...]) -> Call | None:
    return next((c for c in calls if c.method in methods), None)


def define(name: str, service: dict, sdk: SDK, api: OpenAPI) -> Resource:
    fields = resource_fields(service)
    made = Resource(name, fields, scopes(service))
    calls, _unresolved = resource_calls(sdk, service)
    names = go_names(service)
    wanted = {"create": WRITES, "read": ("GET",), "update": WRITES, "delete": ("DELETE",)}
    identity, own_ids = None, set()
    for action, methods in wanted.items():
        call = pick(calls.get(action, []), methods)
        if action == "read":
            # The provider can list objects first, for example to find one by an old kind of ID. Read the one it changes.
            written = {c.path for a in ("update", "delete") for c in calls.get(a, []) if c.method in wanted[a]}
            call = next((c for c in calls.get("read", []) if c.method == "GET" and c.path in written), call)
        if call:
            path, found = option_path(call, names, fields, own_ids)
            setattr(made, action, (call.method, path))
            identity = identity or found
    if identity:
        known = fields.get(identity)
        made.id_field = known.wire if known and known.wire != "-" else "id"
    if made.create and made.uses_id:
        find_list(made, api)
    if made.uses_id:
        choose_match(made, api)
    return made


def find_list(made: Resource, api: OpenAPI) -> None:
    """Use the collection path for listing when the API has a GET there."""
    candidates = [made.create[1]]
    if made.read:
        candidates.append(re.sub(r"/\{id\}.*$", "", made.read[1]))
    for path in candidates:
        operation = api.find("GET", path)
        if operation and "{id}" not in path and api.list_item(operation) is not None:
            made.list_path = path
            return
    made.problems.append("no list")


def choose_match(made: Resource, api: OpenAPI) -> None:
    """Choose the options that identify an object when its ID isn't given."""
    operation = api.find("GET", made.list_path) if made.list_path else None
    listed = api.properties(api.list_item(operation)) if operation else set()
    usable = {
        n: f
        for n, f in made.fields.items()
        if f.is_option and f.where == "body" and f.type in ("str", "int", "float") and (not listed or f.wire in listed)
    }
    first = next((n for n in MATCH_FIRST if n in usable), None)
    if first is None:
        first = next((n for n, f in usable.items() if f.required), None)
    if first is None:
        made.problems.append("no match")
        return
    made.match = [first]
    if operation:
        filters = api.query_names(operation)
        made.query = {n: made.fields[n].wire for n in made.match if made.fields[n].wire in filters}
