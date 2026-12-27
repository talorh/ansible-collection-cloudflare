"""Mark the options that hold the ID of another object, so its name works too."""

from __future__ import annotations

from pathlib import Path

import yaml

from .define import Resource
from .model import Field


def load(file: Path) -> dict:
    return yaml.safe_load(file.read_text(encoding="utf-8"))


def options(fields: dict[str, Field], prefix: str = ""):
    """Yield the path of every option, with the option."""
    for name, field in fields.items():
        if not field.is_option:
            continue
        yield prefix + name, field
        if field.fields:
            yield from options(field.fields, f"{prefix}{name}.")


def link(made: Resource, rules: dict) -> list[str]:
    """Set the target of every option in a resource that a rule matches, and return the rules that match nothing."""
    own = dict((rules["resources"] or {}).get(made.name) or {})
    for path, field in options(made.fields):
        if path in own:
            field.ref = own.pop(path)
            continue
        # The longest rule wins, so include.group.id beats group.id.
        for suffix in sorted(rules["everywhere"], key=len, reverse=True):
            if path == suffix or path.endswith("." + suffix):
                if rules["everywhere"][suffix] != made.name:
                    field.ref = rules["everywhere"][suffix]
                break
    return [f"{made.name}: references.yml has an option called {path}, which doesn't exist" for path in own]


def targets(rules: dict, resources: dict[str, Resource], entries: dict[str, dict]) -> dict[str, dict]:
    """Return how to look up each kind of object."""
    out = {}
    for name, rule in rules["targets"].items():
        if "resource" not in rule:
            out[name] = dict(rule)
            continue
        made, entry = resources[rule["resource"]], entries[rule["resource"]]
        out[name] = {
            "label": entry["singular"],
            "list": made.list_path,
            "name": made.fields[made.match[0]].wire,
            "id": made.id_field,
        }
        for key in ("list_query", "dead"):
            if entry.get(key):
                out[name][key] = entry[key]
    return out


def used(fields: dict[str, Field]) -> set[str]:
    return {field.ref for _path, field in options(fields) if field.ref}
