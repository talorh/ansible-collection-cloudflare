"""Load the hand-written catalogue: how each resource is described, matched and shown in examples.

Each file in catalog/ is one area, which is also the role that manages it. Every entry can have:

title      what the module manages, in the plural, as in "Manage Cloudflare <title>"
about      one or more sentences saying what it is for
docs       path of the product page on developers.cloudflare.com
examples   list of {name, options, state, task, hint} shown in the module's documentation. "existing" marks one that changes an
           object that must already exist, and "raw" holds a whole task that uses another module
match      options that identify an existing object
notes      extra documentation notes
exclude    why the resource has no module
rename     {option: new name}, for options that clash with Ansible's own
drop       options to leave out
options    corrections to an option, as {path.to.option: {attribute: value}}
endpoints  corrections to a call, as {create: [METHOD, path]}
gone       values that mean a setting is already off, as {API field: [value, ...]}
scopes     account_id or zone_id, when the module needs one that isn't in its paths
identity   how the handler finds an existing object, for a module without a match_on option
permissions  token permissions, when the API schema doesn't list them
only       values an object must have for this module to manage it, as {API field: [value, ...]}, when a list has
           other kinds of object too
builtin    values that mark objects Cloudflare makes itself, as {API field: [value, ...]}. resource_info leaves them
           out when it returns options
handler    file.Class in plugins/module_utils, for a resource the shared engine can't manage alone

The keys whole, dead, list_query, read_query, partial, body, query, headers and option_headers are copied to the
module. plugins/module_utils/resource.py explains them.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import yaml

KNOWN = {
    "sensitive",
    "title", "about", "docs", "examples", "match", "notes", "exclude", "rename", "drop", "options",
    "endpoints", "id_field", "query", "headers", "option_headers", "handler", "mutable", "body", "required",
    "defaults", "list_path", "returns", "singular", "tolerate", "deprecated", "plans", "gone", "label", "order",
    "whole", "dead", "list_query", "read_query", "partial", "missing", "scopes", "permissions", "identity", "embedded",
    "slow_list", "builtin", "only", "complete_list",
}  # fmt: skip


@dataclass
class Area:
    name: str
    title: str
    about: str
    scope: str
    entries: dict[str, dict] = field(default_factory=dict)


def load(folder: Path) -> dict[str, Area]:
    areas = {}
    seen: dict[str, str] = {}
    for file in sorted(folder.glob("*.yml")):
        document = yaml.safe_load(file.read_text(encoding="utf-8"))
        head = document.pop("_area")
        area = Area(file.stem, head["title"], head["about"], head["scope"], document)
        for name, entry in document.items():
            unknown = set(entry) - KNOWN
            if unknown:
                raise SystemExit(f"{file.name}: {name} has unknown keys {sorted(unknown)}")
            if name in seen:
                raise SystemExit(f"{file.name}: {name} is already in {seen[name]}")
            seen[name] = file.name
        areas[area.name] = area
    return areas
