"""Write every resource module: python -m cfgen --facts facts.json --openapi openapi.json --out <collection>."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

from .apply import apply
from .calls import SDK
from .catalog import load
from .define import define
from .openapi import OpenAPI
from .references import link, load as load_references, targets
from .render import Module

HERE = Path(__file__).resolve().parent.parent


def build(facts_file: Path, openapi_file: Path) -> tuple[list[Module], list[str]]:
    """Return every module, and the problems that need a catalogue entry."""
    facts = json.loads(facts_file.read_text(encoding="utf-8"))
    api = OpenAPI(json.loads(openapi_file.read_text(encoding="utf-8")))
    sdk = SDK(facts["sdk"])
    modules, problems = [], []
    rules = load_references(HERE / "references.yml")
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
    return modules, problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--facts", type=Path, required=True)
    parser.add_argument("--openapi", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--allow-problems", action="store_true", help="write what is ready and list the rest")
    args = parser.parse_args()
    modules, problems = build(args.facts, args.openapi)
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
    if written:
        subprocess.run(["ruff", "format", "-q", "--line-length", "120", *written], check=True)
    print(f"{len(written)} modules written, {len(problems)} problems")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
