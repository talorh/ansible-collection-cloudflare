# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import json

import pytest

from ansible_collections.talorh.cloudflare.plugins.module_utils import multipart
from ansible_collections.talorh.cloudflare.plugins.module_utils.client import CloudflareClient, CloudflareError
from ansible_collections.talorh.cloudflare.plugins.module_utils.delivery import (
    AnalyticsRule,
    AnalyticsSite,
    Snippet,
    SpeedTest,
)
from ansible_collections.talorh.cloudflare.tests.unit.plugins.module_utils.fake_api import BASE, error

ZONE = "b" * 32
SNIPPET = {
    "name": "snippet",
    "fields": {"files": {"unordered": True, "fields": {"name": {}, "content": {}}}, "main_module": {"hidden": True}},
    "create": ["PUT", "/zones/{zone_id}/snippets/{snippet_name}"],
    "read": ["GET", "/zones/{zone_id}/snippets/{snippet_name}"],
    "update": ["PUT", "/zones/{zone_id}/snippets/{snippet_name}"],
    "required": ["files", "main_module"],
}


class SnippetApi:
    """Stores one snippet the way Cloudflare does."""

    def __init__(self):
        self.stored = None
        self.uploads = []

    def __call__(self, method, url, headers, body):
        if method == "PUT":
            self.stored = multipart.decode(body, headers["Content-Type"])
            self.uploads.append(dict(self.stored))
            self.stored.pop("metadata")
            return self.reply({"snippet_name": "geo"})
        if self.stored is None:
            return error(404, 1000, "not found")
        if url.endswith("/content"):
            content, kind = multipart.encode([multipart.part("files", c, n) for n, c in self.stored.items()])
            return 200, {"content-type": kind}, content
        return self.reply({"snippet_name": "geo", "created_on": "2026-01-01T00:00:00Z"})

    @staticmethod
    def reply(result):
        return 200, {}, json.dumps({"success": True, "result": result}).encode()


def snippet(api, content):
    client = CloudflareClient(api_token="test", base_url=BASE, opener=api, sleep=lambda s: None)
    files = [{"name": "main.js", "content": content}]
    return Snippet(client, SNIPPET, dict(zone_id=ZONE, snippet_name="geo", main_module="main.js", files=files))


def test_a_snippet_is_uploaded_only_when_its_code_changes():
    api = SnippetApi()
    code = "export default {}; // caf\u00e9\n"
    assert snippet(api, code).present()[0] is True
    assert json.loads(api.uploads[0]["metadata"]) == {"main_module": "main.js"}
    assert api.uploads[0]["main.js"].decode() == code
    assert snippet(api, code).present()[0] is False
    assert snippet(api, code + "// new").present()[0] is True


def test_parts_survive_encoding():
    parts = [multipart.part("a", b"\x00\xff\r\n--", 'x"y.bin'), multipart.json_part("b", {"c": 1})]
    assert multipart.decode(*multipart.encode(parts)) == {'x"y.bin': b"\x00\xff\r\n--", "b": b'{"c": 1}'}


def test_a_failed_download_is_explained():
    client = CloudflareClient(
        api_token="t", base_url=BASE, opener=lambda *a: error(400, 1, "bad"), sleep=lambda s: None
    )
    with pytest.raises(CloudflareError, match="bad"):
        client.download("/x")


def test_analytics_settings_come_from_the_ruleset():
    site = AnalyticsSite(None, {"name": "s"}, {}).tidy(
        {"site_tag": "1", "ruleset": {"zone_name": "example.com", "enabled": True}}
    )
    assert (site["host"], site["enabled"]) == ("example.com", True)


def test_analytics_rules_are_read_from_their_ruleset():
    def opener(*args):
        return SnippetApi.reply({"ruleset": {"id": "r"}, "rules": [{"id": "1", "host": "a"}, {"id": "2", "host": "b"}]})

    client = CloudflareClient(api_token="t", base_url=BASE, opener=opener, sleep=lambda s: None)
    rule = AnalyticsRule(client, {"name": "r", "list": "/x"}, {})
    assert rule.get("2") == {"id": "2", "host": "b"}
    assert rule.get("3") is None


def test_a_speed_test_sends_its_settings_in_the_query():
    seen = []

    def opener(method, url, headers, body):
        seen.append((method, url, body))
        if method == "GET":
            return error(404, 404, "schedule_not_found")
        return SnippetApi.reply(
            {"schedule": {"url": "example.com/", "region": "us-east1", "frequency": "WEEKLY"}, "test": {}}
        )

    client = CloudflareClient(api_token="t", base_url=BASE, opener=opener, sleep=lambda s: None)
    path = "/zones/{zone_id}/speed_api/schedule/{url}"
    definition = {
        "name": "speed_test",
        "fields": {"frequency": {}},
        "create": ["POST", path],
        "read": ["GET", path],
        "path_query": {"region": "region"},
    }
    params = dict(zone_id=ZONE, url="example.com/", region="us-east1", frequency="WEEKLY")
    changed, _before, after = SpeedTest(client, definition, params).present()
    assert (changed, after["frequency"]) == (True, "WEEKLY")
    method, url, body = seen[-1]
    assert (method, body) == ("POST", None)
    assert url.endswith("/schedule/example.com%2F?frequency=WEEKLY&region=us-east1")
