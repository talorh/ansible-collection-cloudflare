"""Load the hand-written catalogue: how each resource is described, matched and shown in examples.

Each file in catalog/ is one area, which is also the role that manages it. Every entry can have:

title      what the module manages, in the plural, as in "Manage Cloudflare <title>"
about      one or more sentences saying what it is for
docs       path of the product page on developers.cloudflare.com
examples   list of {name, options, state} shown in the module's documentation
match      options that identify an existing object
notes      extra documentation notes
plural     name of the role variable, without the role's prefix
exclude    why the resource has no module
rename     {option: new name}, for options that clash with Ansible's own
drop       options to leave out
options    corrections to an option, as {path.to.option: {attribute: value}}
endpoints  corrections to a call, as {create: [METHOD, path]}
gone       values that mean a setting is already off, as {API field: [value, ...]}
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import yaml

KNOWN = {
    "title", "about", "docs", "examples", "match", "notes", "plural", "exclude", "rename", "drop", "options",
    "endpoints", "id_field", "query", "headers", "option_headers", "handler", "mutable", "body", "required",
    "defaults", "list_path", "returns", "singular", "tolerate", "deprecated", "plans", "gone", "label", "order",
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
