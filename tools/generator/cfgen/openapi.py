"""Look up operations in Cloudflare's OpenAPI schema."""

from __future__ import annotations

import re

PLANS = ("free", "pro", "business", "enterprise")


def shape(path: str) -> str:
    """Return a path with its placeholder names removed, so paths from two sources can be compared."""
    path = path.replace("{scope}", "{}/{}").rstrip("/")
    return re.sub(r"\{[^}]*\}", "{}", path)


class OpenAPI:
    """Index operations by method and path shape."""

    def __init__(self, document: dict):
        self.document = document
        self.operations: dict[tuple[str, str], tuple[str, dict]] = {}
        for path, methods in document["paths"].items():
            for method, operation in methods.items():
                if isinstance(operation, dict) and "responses" in operation:
                    self._add(method.upper(), path, operation)

    def _add(self, method: str, path: str, operation: dict) -> None:
        self.operations.setdefault((method, shape(path)), (path, operation))
        for kind in ("accounts", "zones"):
            if path.startswith(f"/{kind}/{{"):
                generic = shape("/{}/{}" + path.split("}", 1)[1])
                self.operations.setdefault((method, generic), (path, operation))

    def find(self, method: str, path: str) -> dict | None:
        found = self.operations.get((method, shape(path)))
        return found[1] if found else None

    def resolve(self, schema):
        """Follow references and merge allOf into one schema."""
        seen = 0
        while isinstance(schema, dict) and "$ref" in schema and seen < 20:
            node = self.document
            for part in schema["$ref"].lstrip("#/").split("/"):
                node = node[part]
            schema, seen = node, seen + 1
        if isinstance(schema, dict) and "allOf" in schema:
            merged = {k: v for k, v in schema.items() if k != "allOf"}
            merged["properties"] = dict(merged.get("properties") or {})
            for part in schema["allOf"]:
                part = self.resolve(part)
                merged["properties"].update(part.get("properties") or {})
                for key in ("type", "items", "oneOf", "anyOf"):
                    if key in part:
                        merged.setdefault(key, part[key])
            return merged
        return schema

    def result_schema(self, operation: dict):
        """Return the schema of a successful reply's result."""
        for status, response in operation["responses"].items():
            if str(status).startswith("2") or str(status).upper() == "2XX":
                response = self.resolve(response)
                body = (response.get("content") or {}).get("application/json") or {}
                reply = self.resolve(body.get("schema") or {})
                return self.resolve((reply.get("properties") or {}).get("result") or {})
        return {}

    def list_item(self, operation: dict) -> dict | None:
        """Return the schema of one listed object, or None when the reply isn't a list."""
        result = self.result_schema(operation)
        if result.get("type") == "array" or "items" in result:
            return self.resolve(result.get("items") or {})
        for part in result.get("oneOf") or result.get("anyOf") or []:
            part = self.resolve(part)
            if "items" in part:
                return self.resolve(part["items"])
        lists = [self.resolve(p) for p in (result.get("properties") or {}).values()]
        lists = [p for p in lists if p.get("type") == "array"]
        return self.resolve(lists[0].get("items") or {}) if len(lists) == 1 else None

    def properties(self, schema: dict | None) -> set[str]:
        """Return the property names of an object, across its variants."""
        schema = self.resolve(schema or {})
        names = set(schema.get("properties") or {})
        for part in (schema.get("oneOf") or []) + (schema.get("anyOf") or []):
            names |= self.properties(part)
        return names

    def query_names(self, operation: dict) -> set[str]:
        names = set()
        for parameter in operation.get("parameters") or []:
            parameter = self.resolve(parameter)
            if parameter.get("in") == "query":
                names.add(parameter["name"])
        return names


def plans(operation: dict | None) -> list[str]:
    """Return the plans an operation is available on, or an empty list when the schema doesn't say."""
    found = (operation or {}).get("x-cfPlanAvailability")
    return [p for p in PLANS if found.get(p)] if isinstance(found, dict) else []


def permissions(operation: dict | None) -> list[str]:
    found = (operation or {}).get("x-api-token-group")
    return sorted(set(found)) if isinstance(found, list) else []
