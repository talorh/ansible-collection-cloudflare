"""Resolve the API calls behind each Terraform resource to HTTP methods and paths."""

from __future__ import annotations

import re
from dataclasses import dataclass, field

ACTIONS = ("Create", "Read", "Update", "Delete")
PATH_FIELD = re.compile(r"^(?:data|state|plan|m|model|config)\.(\w+)(?:\.Value\w+)?$")


@dataclass
class Call:
    """One HTTP request a resource makes."""

    method: str
    path: str
    # Path placeholder -> Go field on the resource model, in path order.
    fields: list[tuple[str, str]] = field(default_factory=list)
    paged: bool = False
    has_body: bool = False


def go_field(arg) -> str | None:
    """Return the model field an argument reads, such as AccountID for data.AccountID.ValueString()."""
    if isinstance(arg, dict):
        if "$call" in arg:
            name = arg["$call"]
            match = PATH_FIELD.match(name)
            if match:
                return match.group(1)
            for inner in arg.get("args") or []:
                found = go_field(inner)
                if found:
                    return found
        if "$id" in arg:
            match = PATH_FIELD.match(arg["$id"])
            if match:
                return match.group(1)
            return "$" + arg["$id"]
        if "$type" in arg:
            for value in (arg.get("fields") or {}).values():
                found = go_field(value)
                if found:
                    return found
    return None


class SDK:
    """Look up SDK methods by the call chain the provider uses."""

    def __init__(self, services: dict):
        self.services = services

    def method(self, chain: list[str]):
        service = "cloudflare.Client"
        for name in chain[:-1]:
            service = (self.services.get(service, {}).get("fields") or {}).get(name)
            if service is None:
                return None
        return (self.services.get(service, {}).get("methods") or {}).get(chain[-1])


def resolve(sdk: SDK, target: str, args: list) -> Call | None:
    """Turn one SDK call from the provider into a Call, or None when it isn't an SDK call."""
    chain = re.sub(r"^.*?client\.", "", target, count=1).split(".")
    found = sdk.method(chain)
    if not found:
        return None
    path = found["path"]
    if isinstance(path, str):
        template, holes = path, []
    elif path.get("$call") == "fmt.Sprintf":
        template, holes = path["args"][0], path["args"][1:]
    else:
        return None
    by_param = dict(zip(found["params"], args))
    fields = []
    for hole in holes:
        name = hole.get("$id", "?") if isinstance(hole, dict) else "?"
        root, _, attr = name.partition(".")
        given = by_param.get(root)
        if attr and isinstance(given, dict):
            given = (given.get("fields") or {}).get(attr)
        label = re.sub(r"(?<!^)(?=[A-Z][a-z])|(?<=[a-z0-9])(?=[A-Z])", "_", attr or root).lower()
        fields.append((label, go_field(given) or "?"))
    parts = iter(fields)
    rendered = re.sub(r"%[sv]", lambda _: "{" + next(parts)[0] + "}", template)
    has_body = any(isinstance(a, dict) and "WithRequestBody" in str(a.get("$call")) for a in args)
    return Call(found["http"], "/" + rendered.lstrip("/"), fields, found.get("paged", False), has_body)


def resource_calls(sdk: SDK, service: dict) -> tuple[dict[str, list[Call]], list[str]]:
    """Return the calls each action makes, following helpers in the same package."""
    funcs = service["funcs"]
    receivers = {n.split(".")[0] for n in funcs if n.endswith(".Create") or n.endswith(".Metadata")}
    out: dict[str, list[Call]] = {}
    unresolved: list[str] = []

    def visit(name: str, seen: set[str]) -> list[Call]:
        if name in seen or name not in funcs:
            return []
        seen.add(name)
        body = funcs[name]
        calls = []
        for item in body.get("calls") or []:
            call = resolve(sdk, item["target"], item["args"])
            if call:
                calls.append(call)
            elif not item["target"].endswith(("Options", "GetClient")):
                unresolved.append(f"{name}: {item['target']}")
        for local in body.get("local") or []:
            short = local.split(".")[-1]
            for candidate in [local, *(f"{r}.{short}" for r in receivers if "." in local)]:
                calls += visit(candidate, seen)
        return calls

    for action in ACTIONS:
        for receiver in receivers:
            if receiver.endswith("DataSource"):
                continue
            calls = visit(f"{receiver}.{action}", set())
            if calls or f"{receiver}.{action}" in funcs:
                out[action.lower()] = calls
    return out, unresolved
