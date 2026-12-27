#!/usr/bin/env python3
"""Run modules against a real Cloudflare account and check that each one behaves.

Every case creates an object, runs again, changes it, runs again, deletes it and runs again. Preview runs come
before each write. Whatever a case creates is deleted at the end, even when a check fails.

    CLOUDFLARE_API_TOKEN=... CLOUDFLARE_ACCOUNT_ID=... CLOUDFLARE_ZONE_ID=... tests/live/run.py [case ...]

Use an account and zone you can afford to break. See the folder's README before you run it.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
MODULES = ROOT / "collections/ansible_collections/talorh/cloudflare/plugins/modules"
PREFIX = "ansible-test-"


class Failed(Exception):
    pass


def run(module: str, options: dict, check: bool = False) -> dict:
    """Run a module the way Ansible does and return its result."""
    args = json.dumps({"ANSIBLE_MODULE_ARGS": {**options, "_ansible_check_mode": check, "_ansible_diff": True}})
    env = {**os.environ, "PYTHONPATH": str(ROOT / "collections"), "PYTHONDONTWRITEBYTECODE": "1"}
    done = subprocess.run(
        [sys.executable, str(MODULES / f"{module}.py")], input=args, env=env, capture_output=True, text=True, check=False
    )
    try:
        return json.loads(done.stdout.strip().splitlines()[-1])
    except (ValueError, IndexError):
        return {"failed": True, "msg": f"no JSON returned: {done.stdout[-500:]} {done.stderr[-1500:]}"}


def fill(value, saved: dict):
    """Replace {{ name.key }} with a value saved by an earlier step."""
    if isinstance(value, dict):
        return {k: fill(v, saved) for k, v in value.items()}
    if isinstance(value, list):
        return [fill(v, saved) for v in value]
    if isinstance(value, str):
        whole = re.fullmatch(r"\{\{ ([\w.]+) \}\}", value)
        if whole:
            return look_up(whole.group(1), saved)
        return re.sub(r"\{\{ ([\w.]+) \}\}", lambda m: str(look_up(m.group(1), saved)), value)
    return value


def look_up(path: str, saved: dict):
    for part in path.split("."):
        saved = saved[int(part)] if isinstance(saved, list) else saved[part]
    return saved


def signing_request() -> str:
    """Return a new certificate signing request, whose key is thrown away."""
    command = "openssl req -new -newkey rsa:2048 -nodes -keyout /dev/null -subj /CN=ansible-test"
    return subprocess.run(command.split(), capture_output=True, text=True, check=True).stdout


def expect(result: dict, changed: bool, what: str) -> dict:
    if result.get("failed"):
        raise Failed(f"{what}: {result.get('msg')}")
    if result["changed"] is not changed:
        raise Failed(f"{what}: changed={result['changed']}, diff={json.dumps(result.get('diff'))[:1500]}")
    return result


def run_object(module: str, step: dict, saved: dict, cleanup: list) -> None:
    options = fill(step["options"], saved)
    expect(run(module, options, check=True), True, "preview of the create")
    made = run(module, options)
    if made.get("id") or not made.get("failed"):
        cleanup.append((module, {**options, "state": "absent"}, made.get("id")))
    expect(made, True, "create")
    saved[step.get("save", module)] = made["resource"]
    expect(run(module, options), False, "second run")
    expect(run(module, options, check=True), False, "preview of the second run")
    if step.get("change"):
        changed = {**options, **fill(step["change"], saved)}
        if step.get("change_by_id"):
            changed["id"] = made["id"]
        expect(run(module, changed, check=True), True, "preview of the change")
        after = expect(run(module, changed), True, "change")
        if made.get("id") and not changed.get("recreate") and str(after.get("id")) != str(made["id"]):
            raise Failed(f"the change made a new object: {made['id']} became {after.get('id')}")
        expect(run(module, changed), False, "second run of the change")
        cleanup[-1] = (module, {**changed, "state": "absent"}, after.get("id"))


def run_setting(module: str, step: dict, saved: dict, cleanup: list) -> None:
    """Change a setting, check it, then put the old values back."""
    options = fill(step["options"], saved)
    first = run(module, options, check=True)
    if first.get("failed"):
        raise Failed(f"preview: {first.get('msg')}")
    before = (first.get("diff") or {}).get("before") or {}
    if first["changed"]:
        cleanup.append((module, {k: before[k] if before.get(k) is not None else v for k, v in options.items()}, "restore"))
        expect(run(module, options), True, "change")
    expect(run(module, options), False, "second run")
    saved[step.get("save", module)] = first["resource"]


def clean(cleanup: list) -> list[str]:
    problems = []
    for module, options, object_id in reversed(cleanup):
        if object_id == "restore":
            result = run(module, options)
            if result.get("failed"):
                problems.append(f"could not restore {module}: {result.get('msg')}")
            continue
        if object_id:
            options = {**options, "id": object_id} if "id" in documented(module) else options
        result = run(module, options)
        if result.get("failed") or not result["changed"]:
            problems.append(f"{module} {object_id} may still exist: {result.get('msg', 'delete changed nothing')}")
            continue
        again = run(module, options)
        if again.get("failed") or again["changed"]:
            problems.append(f"{module}: deleting twice: {again.get('msg', 'reported a change')}")
    return problems


def documented(module: str) -> str:
    text = (MODULES / f"{module}.py").read_text(encoding="utf-8")
    return ["id"] if '\n    "id": dict' in text else []


def run_case(name: str, steps: list[dict]) -> list[str]:
    saved = {"env": {"zone": os.environ["CLOUDFLARE_ZONE_ID"], "account": os.environ["CLOUDFLARE_ACCOUNT_ID"]}}
    if "env.csr" in str(steps):
        saved["env"]["csr"] = signing_request()
    cleanup: list = []
    problems = []
    for step in steps:
        module = step["module"]
        try:
            (run_setting if step.get("setting") else run_object)(module, step, saved, cleanup)
        except Failed as failure:
            problems.append(f"{module}: {failure}")
            break
    return problems + clean(cleanup)


def main() -> int:
    for needed in ("CLOUDFLARE_API_TOKEN", "CLOUDFLARE_ACCOUNT_ID", "CLOUDFLARE_ZONE_ID"):
        if not os.environ.get(needed):
            sys.exit(f"Set {needed}. Read tests/live/README.md first.")
    cases = {}
    for file in sorted((HERE / "cases").glob("*.yml")):
        cases.update(yaml.safe_load(file.read_text(encoding="utf-8")))
    wanted = sys.argv[1:] or list(cases)
    failed = 0
    for name in wanted:
        found = [n for n in cases if n == name or n.startswith(name + ".")]
        for case in found:
            problems = run_case(case, cases[case])
            failed += bool(problems)
            print(f"{'FAIL' if problems else 'ok  '} {case}", flush=True)
            for problem in problems:
                print(f"       {problem}", flush=True)
        if not found:
            sys.exit(f"No case called {name}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
