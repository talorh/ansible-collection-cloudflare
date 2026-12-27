"""Write every resource module and role: python -m cfgen --facts facts.json --openapi openapi.json --out <collection>."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

import yaml

from . import bulk, coverage, prose, roles
from .apply import apply
from .calls import SDK
from .catalog import load
from .define import define
from .openapi import OpenAPI
from .references import link, load as load_references, targets
from .registry import text as registry_text
from .render import Module

HERE = Path(__file__).resolve().parent.parent


def build(facts_file: Path, openapi_file: Path) -> tuple[list[Module], str, list[str], dict, dict]:
    """Return every module, the registry's source, what needs a catalogue entry, the areas and the reference rules."""
    facts = json.loads(facts_file.read_text(encoding="utf-8"))
    api = OpenAPI(json.loads(openapi_file.read_text(encoding="utf-8")))
    sdk = SDK(facts["sdk"])
    modules, problems = [], []
    rules = load_references(HERE / "references.yml")
    prose.DESCRIPTIONS.known.update(yaml.safe_load((HERE / "descriptions.yml").read_text(encoding="utf-8")))
    areas = load(HERE / "catalog")
    known = {name for area in areas.values() for name in area.entries}
    problems += [f"{n}: not in the catalogue" for n in sorted(set(facts["resources"]) - known)]
    problems += [
        f"{n}: in the catalogue, but the provider has no such resource" for n in sorted(known - set(facts["resources"]))
    ]
    for area in areas.values():
        for name, entry in area.entries.items():
            if "exclude" in entry or name not in facts["resources"]:
                continue
            made = apply(define(name, facts["resources"][name], sdk, api), entry, api)
            problems += link(made, rules)
            module = Module(made, area, entry, api)
            if not (module.own_id or not module.has_id_option):
                problems += [f"{name}: {p}" for p in made.problems]
            modules.append(module)
    found = targets(rules, {m.name: m.made for m in modules}, {m.name: m.entry for m in modules})
    for module in modules:
        module.targets = found
        problems += module.check_examples()
    registry, found = registry_text(modules, rules)
    names, left_out = roles.load(HERE / "roles.yml")
    by_name = {m.name: m for m in modules}
    found += roles.problems(names, left_out, by_name)
    found += roles.missing_examples([roles.Role(areas[area], parts, by_name) for area, parts in names.items()])
    found += undescribed(modules)
    found += coverage.problems(coverage.load(HERE / "coverage.yml"), modules, api)
    return modules, registry, problems + found, areas, rules


def undescribed(modules: list[Module]) -> list[str]:
    """Write every module's documentation once, and list the options that nothing explains."""
    for module in modules:
        module.documentation()
    known = prose.DESCRIPTIONS
    return [f"{path}: has no description. Add one to descriptions.yml" for path in sorted(known.missing)] + [
        f"descriptions.yml: nothing uses {key}" for key in sorted(set(known.known) - known.used)
    ]


def write_runtime(out: Path) -> None:
    """List every module in the action group, so module_defaults can set the token for all of them at once."""
    names = sorted(f.stem for f in (out / "plugins/modules").glob("*.py") if f.stem != "__init__")
    lines = ["---", 'requires_ansible: ">=2.16.0"', "action_groups:", "  all:", *(f"    - {n}" for n in names)]
    (out / "meta/runtime.yml").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--facts", type=Path, required=True)
    parser.add_argument("--openapi", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--examples", type=Path, help="where to write the example vars files")
    parser.add_argument("--coverage", type=Path, help="where to write the page that says what is covered")
    parser.add_argument("--allow-problems", action="store_true", help="write what is ready and list the rest")
    args = parser.parse_args()
    modules, registry, problems, areas, rules = build(args.facts, args.openapi)
    for problem in problems:
        print(problem, file=sys.stderr)
    if problems and not args.allow_problems:
        return 1
    folder = args.out / "plugins/modules"
    folder.mkdir(parents=True, exist_ok=True)
    written = []
    for module in modules:
        target = folder / f"{module.name}.py"
        target.write_text(module.text(), encoding="utf-8")
        written.append(str(target))
    by_name = {m.name: m for m in modules}
    many = folder / f"{bulk.NAME}.py"
    many.write_text(bulk.text(by_name[bulk.SOURCE]), encoding="utf-8")
    written.append(str(many))
    index = args.out / "plugins/module_utils/registry.py"
    index.write_text(registry, encoding="utf-8")
    subprocess.run(["ruff", "format", "-q", "--line-length", "120", *written, str(index)], check=True)
    write_runtime(args.out)
    names, left_out = roles.load(HERE / "roles.yml")
    if args.coverage:
        parts = {
            p.module.name: p for area, given in names.items() for p in roles.Role(areas[area], given, by_name).parts
        }
        text = coverage.page(coverage.load(HERE / "coverage.yml"), areas, modules, parts, left_out)
        args.coverage.write_text(text, encoding="utf-8")
    count = roles.write(args.out, args.examples, areas, names, by_name, rules)
    print(f"{len(written)} modules and {count} roles written, {len(problems)} problems")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
