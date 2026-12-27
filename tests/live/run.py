#!/usr/bin/env python3
"""Run modules against a real Cloudflare account and check that each one behaves.

Every case creates an object, runs again, changes it, runs again, deletes it and runs again. Preview runs come
before each write. Whatever a case creates is deleted at the end, even when a check fails.

    CLOUDFLARE_API_TOKEN=... CLOUDFLARE_ACCOUNT_ID=... CLOUDFLARE_ZONE_ID=... tests/live/run.py [case ...]

Use an account and zone you can afford to break. See the folder's README before you run it.
"""

from __future__ import annotations

import base64
import importlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
MODULES = ROOT / "collections/ansible_collections/talorh/cloudflare/plugins/modules"
PREFIX = "ansible-test-"

sys.path.insert(0, str(ROOT / "collections"))

from ansible_collections.talorh.cloudflare.plugins.module_utils.registry import REGISTRY  # noqa: E402


class Failed(Exception):
    pass


class NotAllowed(Failed):
    """The token or the plan doesn't allow the request, so there is nothing to learn about the module."""


def run(module: str, options: dict, check: bool = False) -> dict:
    """Run a module the way Ansible does and return its result."""
    args = json.dumps({"ANSIBLE_MODULE_ARGS": {**options, "_ansible_check_mode": check, "_ansible_diff": True}})
    env = {**os.environ, "PYTHONPATH": str(ROOT / "collections"), "PYTHONDONTWRITEBYTECODE": "1"}
    done = subprocess.run(
        [sys.executable, str(MODULES / f"{module}.py")],
        input=args,
        env=env,
        capture_output=True,
        text=True,
        check=False,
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


def difference(diff: dict) -> str:
    """Show only the values that differ."""
    before, after = diff.get("before") or {}, diff.get("after") or {}
    names = [n for n in {**before, **after} if before.get(n) != after.get(n)]
    return "; ".join(f"{n}: {json.dumps(before.get(n))[:400]} -> {json.dumps(after.get(n))[:400]}" for n in names)


def expect(result: dict, changed: bool, what: str, not_entitled: tuple = ()) -> dict:
    if result.get("failed"):
        codes = {error.get("code") for error in result.get("errors") or []}
        refused = result.get("status") == 403 or codes & set(not_entitled)
        refused = refused and what in ("preview", "preview of the create", "create")
        raise (NotAllowed if refused else Failed)(f"{what}: {result.get('msg')}")
    if result["changed"] is not changed:
        raise Failed(f"{what}: changed={result['changed']}, {difference(result.get('diff') or {})}")
    return result


def already_there(module: str, before) -> bool:
    """Say whether a preview found something, apart from a setting that is off or a list that is empty."""
    if not isinstance(before, dict):
        return bool(before)
    definition = REGISTRY[module]["definition"]
    fields = {rules.get("wire", name): name for name, rules in definition["fields"].items()}
    off = definition.get("gone") or {}
    if off and all(before.get(fields.get(name, name)) in values for name, values in off.items()):
        return False
    whole = definition.get("whole")
    return bool(before.get(fields.get(whole, whole)) if whole else before)


def run_object(module: str, step: dict, saved: dict, cleanup: list) -> None:
    options = fill(step["options"], saved)
    no_plan = step.get("not_entitled", ())
    preview = expect(run(module, options, check=True), True, "preview of the create", no_plan)
    if already_there(module, preview["diff"]["before"]) and not step.get("inside_our_object"):
        # Never go on: the next step would change, and then delete, something that isn't ours.
        raise Failed(f"this would change an object that already exists: {preview['diff']['before']}")
    made = run(module, options)
    keeps_history = "state" not in argument_spec(module)  # versions and deployments go away with their Worker
    if not keeps_history and (made.get("id") or not made.get("failed")):
        cleanup.append((module, {**options, "state": "absent"}, made.get("id"), options))
    expect(made, True, "create", no_plan)
    saved[step.get("save", module)] = made["resource"]
    time.sleep(step.get("settle", 0))
    expect(run(module, options), False, "second run")
    expect(run(module, options, check=True), False, "preview of the second run")
    if step.get("change"):
        changed = {**options, **fill(step["change"], saved)}
        if step.get("change_by_id"):
            changed["id"] = made["id"]
        expect(run(module, changed, check=True), True, "preview of the change")
        after = expect(run(module, changed), True, "change")
        if (
            made.get("id")
            and not keeps_history
            and not changed.get("recreate")
            and str(after.get("id")) != str(made["id"])
        ):
            raise Failed(f"the change made a new object: {made['id']} became {after.get('id')}")
        time.sleep(step.get("settle", 0))
        expect(run(module, changed), False, "second run of the change")
        if not keeps_history:
            gone = {**changed, **step.get("remove", {}), "state": "absent"}
            cleanup[-1] = (module, gone, after.get("id"), options)


def run_setting(module: str, step: dict, saved: dict, cleanup: list) -> None:
    """Change a setting, check it, then put the old values back."""
    options = fill(step["options"], saved)
    changes = [options] + ([{**options, **fill(step["change"], saved)}] if step.get("change") else [])
    restored = False
    for wanted in changes:
        first = run(module, wanted, check=True)
        expect(first, bool(first.get("changed")), "preview")
        if first["changed"]:
            before = accepted(argument_spec(module), first["diff"]["before"])
            if not restored:
                names = {name for change in changes for name in change}
                old = {**options, **{k: v for k, v in before.items() if k in names}}
                cleanup.append((module, old, "restore", None))
                restored = True
            expect(run(module, wanted), True, "change")
        expect(run(module, wanted), False, "second run")
    saved[step.get("save", module)] = first["resource"]


def run_check_only(module: str, step: dict, saved: dict, cleanup: list) -> None:
    """Preview a change to something people rely on, without making it."""
    options = fill(step["options"], saved)
    preview = expect(run(module, options, check=True), True, "preview")
    before = accepted(argument_spec(module), preview["diff"]["before"])
    never_set = set(argument_spec(module)) & set(preview["diff"]["after"]) - set(before)
    same = {
        **{k: v for k, v in options.items() if k not in never_set},
        **{k: before[k] for k in options if k in before},
    }
    expect(run(module, same, check=True), False, "preview of the values it has now")


def run_unchanged(module: str, step: dict, saved: dict, cleanup: list) -> None:
    """Preview options that describe what is already there."""
    result = expect(run(module, fill(step["options"], saved), check=True), False, "preview")
    saved[step.get("save", module)] = result["resource"]


def clean(cleanup: list) -> list[str]:
    problems = []
    for module, options, object_id, first in reversed(cleanup):
        if object_id == "restore":
            result = run(module, options)
            if result.get("failed") or run(module, options, check=True).get("changed") is not False:
                problems.append(f"PUT IT BACK BY HAND: could not restore {module} to {options}: {result.get('msg')}")
            continue
        if object_id:
            options = {**options, "id": object_id} if "id" in argument_spec(module) else options
        result = run(module, options)
        if result.get("failed") or not result["changed"]:
            problems.append(f"{module} {object_id} may still exist: {result.get('msg', 'delete changed nothing')}")
            continue
        again = run(module, options)
        if again.get("failed") or again["changed"]:
            problems.append(f"{module}: deleting twice: {again.get('msg', 'reported a change')}")
        there = run(module, first, check=True)
        if not there.get("failed") and already_there(module, (there.get("diff") or {"before": True})["before"]):
            problems.append(f"{module} {object_id} LEFT SOMETHING BEHIND: {there.get('diff')}")
    return problems


def argument_spec(module: str) -> dict:
    return importlib.import_module(f"ansible_collections.talorh.cloudflare.plugins.modules.{module}").ARGUMENT_SPEC


def accepted(spec: dict, value: dict) -> dict:
    """Keep only what the module accepts, because the API also returns read-only values."""
    out = {}
    for name, item in value.items():
        if name not in spec or item is None:
            continue
        nested = spec[name].get("options")
        if nested and isinstance(item, list):
            item = [accepted(nested, i) for i in item]
        elif nested and isinstance(item, dict):
            item = accepted(nested, item)
        out[name] = item
    return out


def run_case(name: str, steps: list[dict]) -> tuple[str, list[str]]:
    """Run one case and return its outcome, with anything that went wrong."""
    saved = {"env": {"zone": os.environ["CLOUDFLARE_ZONE_ID"], "account": os.environ["CLOUDFLARE_ACCOUNT_ID"]}}
    saved["env"]["run"] = f"{int(time.time()):x}"  # for names that can't be used twice
    saved["env"]["files"] = str(HERE / "files")
    if "env.csr" in str(steps):
        saved["env"]["csr"] = signing_request()
    if "env.tsig" in str(steps):
        saved["env"]["tsig"] = base64.b64encode(os.urandom(64)).decode()
    if "env.video" in str(steps):
        if not os.environ.get("LIVE_TEST_VIDEO_URL"):
            return "SKIP", ["set LIVE_TEST_VIDEO_URL to the address of a short public video file"]
        saved["env"]["video"] = os.environ["LIVE_TEST_VIDEO_URL"]
    cleanup: list = []
    problems = []
    kinds = {"check_only": run_check_only, "unchanged": run_unchanged, "setting": run_setting}
    skipped = None
    try:
        for step in steps:
            module = step["module"]
            try:
                kind = next((kinds[key] for key in kinds if step.get(key)), run_object)
                kind(module, step, saved, cleanup)
            except NotAllowed as failure:
                skipped = f"{module}: {failure}"
                break
            except Failed as failure:
                problems.append(f"{module}: {failure}")
                break
    finally:
        # Also after Ctrl-C or a crash, or the account keeps what the case made and the settings it changed.
        problems += clean(cleanup)
    if skipped and not problems:
        return "SKIP", [skipped]
    return "FAIL" if problems else "ok  ", problems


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
            outcome, problems = run_case(case, cases[case])
            failed += outcome == "FAIL"
            print(f"{outcome} {case}", flush=True)
            for problem in problems:
                print(f"       {problem}", flush=True)
        if not found:
            sys.exit(f"No case called {name}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
