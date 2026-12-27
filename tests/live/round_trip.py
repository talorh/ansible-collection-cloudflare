#!/usr/bin/env python3
"""Read what an account and a zone already have, and check that each module recognises it.

For every kind of object, resource_info returns the options that would create what is there. Each module then runs in
check mode with those options, and must find nothing to change. This only reads, so it is safe to run anywhere.

    CLOUDFLARE_API_TOKEN=... CLOUDFLARE_ACCOUNT_ID=... CLOUDFLARE_ZONE_ID=... tests/live/round_trip.py [resource ...]
"""

from __future__ import annotations

import collections
import os
import re
import sys

from run import argument_spec, difference, run

from ansible_collections.talorh.cloudflare.plugins.module_utils.registry import REGISTRY

EACH = int(os.environ.get("EACH", "5"))  # objects of each kind to check
# These make something new on every run, so there is nothing to recognise.
NEW_EACH_TIME = (
    "logpush_ownership_challenge",
    "stream_key",
    "worker_version",
    "workers_deployment",
    "zero_trust_gateway_certificate",
)


def scopes(name: str) -> list[dict]:
    """Return the account and zone options to read a resource with."""
    definition = REGISTRY[name]["definition"]
    source = definition.get("list") or (definition.get("read") or [None, ""])[1]
    account = {"account_id": os.environ["CLOUDFLARE_ACCOUNT_ID"]}
    zone = {"zone_id": os.environ["CLOUDFLARE_ZONE_ID"]}
    if "{scope}" in source:
        return [account, zone]
    return [zone if "{zone_id}" in source else account if "{account_id}" in source else {}]


def check(name: str, scope: dict) -> tuple[str, str]:
    """Return an outcome and its details for one kind of object."""
    found = run("resource_info", {"resource": name, "as_options": True, **scope})
    if found.get("failed") and "under inside" in found["msg"]:
        return "needs more", found["msg"]
    if found.get("failed"):
        return ("no access" if found.get("status") in (400, 401, 403, 404) else "UNREADABLE"), found["msg"][:300]
    if not found["resources_options"]:
        return "none there", ""
    spec = argument_spec(name)
    secret = {s["index"]: s["options"] for s in found["secrets"]}
    for index, options in list(enumerate(found["resources_options"]))[:EACH]:
        given = {**{k: v for k, v in scope.items() if k in spec}, **options}
        object_id = found["resources"][index].get("id")
        if "id" in spec and object_id and "id" not in options:
            given["id"] = object_id
        result = run(name, given, check=True)
        label = options.get("name") or object_id or next(iter(options.values()), "")
        if result.get("failed"):
            return "FAILED", f"{label}: {result['msg'][:600]}"
        if result["changed"]:
            return "CHANGED", f"{label}: {difference(result.get('diff') or {})[:900]} (secrets: {secret.get(index)})"
    return "same", f"{len(found['resources'])} found"


def main() -> int:
    totals: collections.Counter = collections.Counter()
    for name in sys.argv[1:] or sorted(REGISTRY):
        if name in NEW_EACH_TIME:
            continue
        if not REGISTRY[name]["definition"].get("list") and not REGISTRY[name]["definition"].get("read"):
            continue
        for scope in scopes(name):
            outcome, details = check(name, scope)
            totals[outcome] += 1
            if outcome != "none there":
                print(f"{outcome:11}{name} {'/'.join(re.sub('_id$', '', s) for s in scope)}  {details}", flush=True)
    print(dict(totals))
    return 1 if totals["FAILED"] or totals["CHANGED"] or totals["UNREADABLE"] else 0


if __name__ == "__main__":
    sys.exit(main())
