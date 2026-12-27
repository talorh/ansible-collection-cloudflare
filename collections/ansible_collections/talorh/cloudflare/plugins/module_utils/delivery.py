"""Snippets, speed tests and Web Analytics, whose requests need more than the shared engine does."""

from __future__ import annotations

from ansible.module_utils.common.text.converters import to_text

from ansible_collections.talorh.cloudflare.plugins.module_utils import multipart
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import Resource

JAVASCRIPT = "application/javascript+module"


class Snippet(Resource):
    """A snippet, which is uploaded as files and read back from its own endpoint."""

    CONTENT = "/zones/{zone_id}/snippets/{snippet_name}/content"

    def is_missing(self, error):
        # A snippet that doesn't exist gets a 400 with no error code.
        return super().is_missing(error) or (error.status == 400 and "snippet not found" in error.message)

    def get(self, object_id):
        found = super().get(object_id)
        if found is None:
            return None
        headers, content = self.client.download(self.path(self.CONTENT)) or ({}, b"")
        files = multipart.decode(content, headers.get("content-type"))
        if not files and content:
            files = {self.params.get("main_module"): content}
        return dict(found, files=[{"name": n, "content": to_text(c)} for n, c in files.items()])

    def call(self, action, object_id=None, body=None):
        if action not in ("create", "update"):
            return super().call(action, object_id, body)
        parts = [multipart.json_part("metadata", {"main_module": body["main_module"]})]
        parts += [multipart.part("files", f["content"], f["name"], JAVASCRIPT) for f in body["files"]]
        content, content_type = multipart.encode(parts)
        method, path = self.definition[action]
        self.client.result(method, self.path(path), body=content, content_type=content_type)
        return self.get(None)


class SnippetRules(Resource):
    """The rules that say when a snippet runs, which the API returns as a bare list."""

    def usable(self, found):
        return {"rules": found or []} if isinstance(found, list) or found is None else super().usable(found)


class SpeedTest(Resource):
    """A scheduled speed test. Its settings go in the query, and replies wrap the schedule."""

    def call(self, action, object_id=None, body=None):
        method, path = self.definition[action][:2]
        query = self.query()
        if action == "create":
            query.update(body)
        return self.client.result(method, self.path(path), query=query)

    def usable(self, found):
        if isinstance(found, dict) and isinstance(found.get("schedule"), dict):
            found = found["schedule"]
        return super().usable(found)


class AnalyticsSite(Resource):
    """A Web Analytics site. The API nests most of its settings under the ruleset that measures it."""

    def tidy(self, body):
        rules = body.get("ruleset") or {}
        host = body.get("host") or rules.get("zone_name")
        return dict({"host": host, "zone_tag": rules.get("zone_tag"), "enabled": rules.get("enabled")}, **body)


class AnalyticsRule(Resource):
    """A Web Analytics rule, listed together with the ruleset it belongs to."""

    def all(self, query=None):
        found = self.client.result("GET", self.path(self.definition["list"])) or {}
        return [r for r in found.get("rules") or [] if isinstance(r, dict)]

    def get(self, object_id):
        return next((r for r in self.all() if str(r.get("id")) == str(object_id)), None)
