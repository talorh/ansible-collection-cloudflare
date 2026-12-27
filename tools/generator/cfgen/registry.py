"""Write the index of every resource, which resource_info and the lookup plugin read."""

from __future__ import annotations

import re

from .render import LICENCE, NAMESPACE, Module

HOLE = re.compile(r"\{(\w+)\}")
FILLED_IN = {"scope", "account_id", "zone_id"}


def values(module: Module, rules: dict) -> tuple[dict, list[str]]:
    """Return where to find every value of the options in a resource's path, and any problems."""
    definition = module.definition()
    source = definition.get("list") or (definition.get("read") or [None, ""])[1]
    own = dict((rules["values"]["resources"] or {}).get(module.name) or {})
    out = {}
    for hole in HOLE.findall(source):
        if hole in FILLED_IN or hole in (definition.get("path_refs") or {}):
            continue
        found = own.pop(hole, None) or rules["values"]["everywhere"].get(hole)
        if found:
            out[hole] = found
    return out, [f"{module.name}: references.yml has values for {n}, which isn't in {source}" for n in own]


def can_list(module: Module, rules: dict) -> bool:
    """Say whether resource_info can read every object of this kind without being told which."""
    definition = module.definition()
    source = definition.get("list") or (definition.get("read") or [None, None])[1]
    every, _problems = values(module, rules)
    known = FILLED_IN | set(every) | set(definition.get("path_refs") or {})
    return bool(source) and set(HOLE.findall(source)) <= known


def text(modules: list[Module], rules: dict) -> tuple[str, list[str]]:
    """Return the registry's source, and any problems."""
    entries, files, problems = [], set(), []
    for module in sorted(modules, key=lambda m: m.name):
        every, found = values(module, rules)
        problems += found
        line = f'    "{module.name}": {{"definition": {module.definition()!r}'
        if module.entry.get("handler"):
            files.add(module.entry["handler"].split(".")[0])
            line += f', "handler": {module.entry["handler"]}'
        for key in ("builtin", "only"):
            if module.entry.get(key):
                line += f', "{key}": {module.entry[key]!r}'
        if every:
            line += f', "every": {every!r}'
        entries.append(line + "},")
    imports = ",\n    ".join(sorted(files))
    return (
        LICENCE
        + '"""Every resource this collection manages: how to find it, and what its options are.\n\n'
        + "builtin     values that mark objects Cloudflare makes itself, as {API field: [value, ...]}\n"
        + "definition  see resource.py\nhandler     the class that manages the resource, when it isn't Resource\n"
        + "every       options in the path, and where to find every value they can have\n"
        + 'only        values an object must have for its module to manage it, in the same form as builtin\n"""\n\n'
        + "from __future__ import annotations\n\n"
        + f"from ansible_collections.{NAMESPACE}.plugins.module_utils import (\n    {imports},\n)\n\n"
        + "REGISTRY = {\n"
        + "\n".join(entries)
        + "\n}\n",
        problems,
    )
