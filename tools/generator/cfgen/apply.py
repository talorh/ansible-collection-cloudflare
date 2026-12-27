"""Apply the catalogue's corrections to a derived definition."""

from __future__ import annotations

import re

from .define import Resource, choose_match, find_list
from .model import Field
from .openapi import OpenAPI


NOT_SENT = ("id", "account_id", "zone_id")
HOLE = re.compile(r"\{(\w+)\}")


def find_field(fields: dict[str, Field], path: str) -> Field:
    head, _dot, rest = path.partition(".")
    if head not in fields:
        raise KeyError(path)
    return find_field(fields[head].fields or {}, rest) if rest else fields[head]


def drop(fields: dict[str, Field], path: str) -> None:
    head, _dot, rest = path.partition(".")
    if head not in fields:
        raise ValueError(f"drop: there is no option called {path}")
    if rest:
        drop(fields[head].fields or {}, rest)
    else:
        del fields[head]


def to_body(field: Field) -> None:
    """Mark a field the provider keeps in an embedded struct, so it looks as if it is never sent."""
    field.where = "body"
    for inner in (field.fields or {}).values():
        to_body(inner)


def lists_its_parent(made: Resource) -> bool:
    """Say whether the list path names every parent in the create path. If it doesn't, it lists something else."""
    return bool(made.list_path) and set(HOLE.findall(made.create[1])) <= set(HOLE.findall(made.list_path))


def apply(made: Resource, entry: dict, api: OpenAPI) -> Resource:
    """Return the resource with the catalogue's corrections made."""
    for name, field in list(made.fields.items()):
        if field.wire == "-":
            del made.fields[name]
        elif entry.get("embedded") and field.where == "none" and field.is_option and name not in NOT_SENT:
            to_body(field)
    for path in entry.get("drop") or []:
        drop(made.fields, path)
    for path, changes in (entry.get("options") or {}).items():
        head, _dot, last = path.rpartition(".")
        parent = find_field(made.fields, head).fields if head else made.fields
        if last not in parent:
            is_option = not (changes.get("required") or changes.get("computed"))
            parent[last] = Field(
                name=last, type=changes.get("type", "str"), wire=changes.get("wire", last), optional=is_option
            )
        for key, value in changes.items():
            if not hasattr(parent[last], key):
                raise KeyError(f"{made.name}.{path}: {key}")
            setattr(parent[last], key, value)
        if changes.get("required") is False:
            parent[last].optional = True
    for old, new in (entry.get("rename") or {}).items():
        head, _dot, last = old.rpartition(".")
        parent = find_field(made.fields, head).fields if head else made.fields
        field = parent.pop(last)
        field.name = new
        parent[new] = field
    for action, call in (entry.get("endpoints") or {}).items():
        setattr(made, action, tuple(call) if call else None)
    if "id_field" in entry:
        made.id_field = entry["id_field"]
    if "id" in made.fields and made.fields["id"].is_option:
        made.list_path = made.list_path if made.list_path else None
    if entry.get("endpoints") and made.uses_id and made.create and not lists_its_parent(made):
        made.list_path = None
        made.problems = [p for p in made.problems if p != "no list"]
        find_list(made, api)
    if "list_path" in entry:
        made.list_path = entry["list_path"]
        made.problems = [p for p in made.problems if p != "no list"]
    if "match" in entry:
        made.match, made.query = list(entry["match"]), {}
        made.problems = [p for p in made.problems if p != "no match"]
        operation = api.find("GET", made.list_path) if made.list_path else None
        if operation:
            filters = api.query_names(operation)
            made.query = {n: made.fields[n].wire for n in made.match if made.fields[n].wire in filters}
    elif made.uses_id and not made.match:
        choose_match(made, api)
    if "query" in entry:
        made.query = entry["query"] or {}
    for name in entry.get("mutable") or []:
        find_field(made.fields, name).immutable = False
    return made
