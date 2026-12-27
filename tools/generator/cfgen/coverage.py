"""Write docs/coverage.md: every Terraform resource and the module for it, and what nothing covers yet."""

from __future__ import annotations

import re
from pathlib import Path

import yaml

from .catalog import Area
from .openapi import OpenAPI
from .render import Module
from .roles import Part

INTRO = """# What the collection covers

Every Cloudflare product in the collection, the module for it, and what isn't covered. Look here first when you want to know whether Ansible can manage something.

The generator writes this page, from version {provider} of the Terraform provider and Cloudflare's API schema of {api_schema}. That provider has {resources} resources. {modules} have a module here and {excluded} don't, and [each of those has a reason](#terraform-resources-without-a-module).

Three more modules have no Terraform resource:

- `dns_records` applies a whole list of DNS records in a few requests. The `dns` role uses it.
- `resource_info` reads any object that has a module.
- `api` sends any request to Cloudflare's API. Use it for the products under [Not covered yet](#not-covered-yet).

The Terraform resource for a module has the same name with `cloudflare_` in front, so `dns_record` is `cloudflare_dns_record`.

A dash under plans means the API schema doesn't tie it to a plan. Your contract decides what is really turned on.
"""


def shape(path: str) -> str:
    return re.sub(r"\{[^}]+\}", "{}", path)


def paths(modules: list[Module]) -> set[str]:
    """Return every API path that a module uses, with account and zone paths for the ones that take either."""
    found = set()
    for module in modules:
        definition = module.definition()
        given = [definition[a][1] for a in ("create", "read", "update", "delete") if definition.get(a)]
        for path in [*given, definition.get("list") or ""]:
            found |= {shape(path.replace("{scope}", s)) for s in ("accounts/{account_id}", "zones/{zone_id}")}
    return found


def problems(extra: dict, modules: list[Module], api: OpenAPI) -> list[str]:
    known, used, names = {shape(p) for p in api.document["paths"]}, paths(modules), {m.name for m in modules}
    out = [f"coverage.yml: Cloudflare has no {g['path']}" for g in extra["gaps"] if shape(g["path"]) not in known]
    out += [f"coverage.yml: a module covers {g['path']}" for g in extra["gaps"] if shape(g["path"]) in used]
    for row in extra["options"]:
        out += [f"coverage.yml: no module {n}" for n in row["module"].split(", ") if n not in names]
    return out


def load(file: Path) -> dict:
    return yaml.safe_load(file.read_text(encoding="utf-8"))


def table(header: list[str], rows: list[list[str]]) -> list[str]:
    lines = [f"| {' | '.join(header)} |", f"| {' | '.join('---' for _ in header)} |"]
    return [*lines, *(f"| {' | '.join(row)} |" for row in rows), ""]


def page(extra: dict, areas: dict[str, Area], modules: list[Module], parts: dict[str, Part], left_out: dict) -> str:
    excluded = {n: e["exclude"] for a in areas.values() for n, e in a.entries.items() if "exclude" in e}
    counts = {"resources": len(modules) + len(excluded), "modules": len(modules), "excluded": len(excluded)}
    lines = [INTRO.format(**extra, **counts), "## Contents", ""]
    by_area: dict[str, list[Module]] = {}
    for module in modules:
        by_area.setdefault(module.area.name, []).append(module)
    for name in by_area:
        lines.append(
            f"- [{areas[name].title}](#{re.sub(r'[^a-z0-9 -]', '', areas[name].title.lower()).replace(' ', '-')})"
        )
    lines += [
        "- [Terraform resources without a module](#terraform-resources-without-a-module)",
        "- [Modules that no role uses](#modules-that-no-role-uses)",
        "- [Options left out](#options-left-out)",
        "- [Not covered yet](#not-covered-yet)",
        "",
    ]
    for name, found in by_area.items():
        lines += [f"## {areas[name].title}", "", f"{areas[name].about}", ""]
        rows = []
        for module in found:
            part = parts.get(module.name)
            on = ", ".join(p.capitalize() for p in module.plan_names()) if len(module.plan_names()) < 4 else ""
            title = module.title[0].upper() + module.title[1:]
            rows.append([title, f"`{module.name}`", f"`{part.variable}`" if part else "-", on or "-"])
        lines += table(["What", "Module", "Role variable", "Plans"], rows)
    lines += ["## Terraform resources without a module", ""]
    lines += table(["Terraform resource", "Why"], [[f"`cloudflare_{n}`", why] for n, why in sorted(excluded.items())])
    lines += ["## Modules that no role uses", "", "Call these from your own playbook.", ""]  # fmt: skip
    lines += table(["Module", "Why"], [[f"`{n}`", why] for n, why in left_out.items()])
    lines += ["## Options left out", "", "These options are in the Terraform resource and not in the module. Options that the provider marks as deprecated are left out too.", ""]  # fmt: skip
    lines += table(
        ["Module", "Options", "Why"], [[ticks(r["module"]), ticks(r["options"]), r["why"]] for r in extra["options"]]
    )
    lines += [
        "## Not covered yet",
        "",
        "Neither Terraform nor this collection manages these. The list comes from comparing Cloudflare's API schema and the "
        "commands of the `cf` CLI with the modules. It leaves out one-time actions, reports and billing.",
        "",
        "The `api` module can still read and change them, but it sends its request every time, so check first whether there "
        "is anything to do. `ansible-doc talorh.cloudflare.api` has an example.",
        "",
    ]
    lines += table(["What", "`cf` command", "API path"], [[g["what"], f"`cf {g['cf']}`", f"`{g['path']}`"] for g in extra["gaps"]])  # fmt: skip
    return "\n".join(lines).rstrip() + "\n"


def ticks(names: str) -> str:
    return ", ".join(f"`{n}`" for n in names.split(", "))
