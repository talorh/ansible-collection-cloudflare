# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import json

import pytest

from ansible_collections.talorh.cloudflare.plugins.module_utils import multipart
from ansible_collections.talorh.cloudflare.plugins.module_utils.client import CloudflareClient
from ansible_collections.talorh.cloudflare.plugins.module_utils.email_routing import RoutingDns
from ansible_collections.talorh.cloudflare.plugins.module_utils.storage import (
    EventNotification,
    KvValue,
    QueueConsumer,
    R2Bucket,
    R2CustomDomain,
)
from ansible_collections.talorh.cloudflare.tests.unit.plugins.module_utils.fake_api import BASE, error

IDS = dict(account_id="a" * 32, zone_id="b" * 32)


class Api:
    """Answers each request with a function, and remembers what was sent."""

    def __init__(self, answer):
        self.answer = answer
        self.sent = []

    def __call__(self, method, url, headers, body):
        path = url[len(BASE) :]
        self.sent.append((method, path, headers, body))
        reply = self.answer(method, path, headers, body)
        return reply if isinstance(reply, tuple) else (200, {}, json.dumps({"success": True, "result": reply}).encode())

    def writes(self):
        return [(m, p) for m, p, _h, _b in self.sent if m != "GET"]


def make(kind, answer, definition, **params):
    api = Api(answer)
    client = CloudflareClient(api_token="t", base_url=BASE, opener=api, sleep=lambda s: None)
    return api, kind(client, definition, dict(IDS, **params))


BUCKETS = "/accounts/{account_id}/r2/buckets"
BUCKET = {
    "name": "r2_bucket",
    "id": "name",
    "fields": {"name": {}, "location": {"nocase": True}, "storage_class": {}},
    "create": ["POST", BUCKETS],
    "read": ["GET", BUCKETS + "/{name}"],
    "update": ["PATCH", BUCKETS + "/{name}"],
    "option_headers": {"jurisdiction": "cf-r2-jurisdiction"},
}


def test_a_bucket_is_created_with_the_names_the_api_expects():
    def answer(method, path, headers, body):
        return error(404, 10006, "no bucket") if method == "GET" else {"name": "logs", "location": "APAC"}

    options = dict(name="logs", location="apac", storage_class="Standard", jurisdiction="eu")
    api, bucket = make(R2Bucket, answer, BUCKET, **options)
    assert bucket.present()[0] is True
    _method, _path, headers, body = api.sent[-1]
    assert json.loads(body) == {"name": "logs", "locationHint": "apac", "storageClass": "Standard"}
    assert headers["cf-r2-jurisdiction"] == "eu"


def test_a_bucket_changes_class_with_a_header_and_never_moves():
    def answer(method, path, headers, body):
        return {"name": "logs", "location": "WEUR", "storage_class": headers.get("cf-r2-storage-class", "Standard")}

    api, bucket = make(R2Bucket, answer, BUCKET, name="logs", location="apac", storage_class="InfrequentAccess")
    changed, _before, after = bucket.present()
    assert (changed, after["storage_class"]) == (True, "InfrequentAccess")
    assert api.sent[-1][3] is None
    assert "can't be moved" in bucket.warnings[0]


def test_a_bucket_in_another_place_is_not_a_change():
    api, bucket = make(R2Bucket, lambda *a: {"name": "logs", "location": "WEUR"}, BUCKET, name="logs", location="apac")
    assert bucket.present()[0] is False
    assert api.writes() == []


def test_new_event_rules_replace_the_old_ones():
    path = "/accounts/{account_id}/event_notifications/r2/{bucket_name}/configuration/queues/{queue_id}"
    definition = {
        "name": "event_notification",
        "fields": {"rules": {"unordered": True, "fields": {"prefix": {}, "actions": {"unordered": True}}}},
        "create": ["PUT", path],
        "read": ["GET", path],
        "update": ["PUT", path],
        "delete": ["DELETE", path],
    }

    def answer(method, _path, headers, body):
        return (
            {"rules": [{"ruleId": "1", "prefix": "", "actions": ["PutObject", "CopyObject"]}]}
            if method == "GET"
            else {}
        )

    same = [{"prefix": None, "actions": ["CopyObject", "PutObject"]}]
    options = dict(bucket_name="b", queue_id="q")
    assert make(EventNotification, answer, definition, rules=same, **options)[1].present()[0] is False
    api, changed = make(
        EventNotification, answer, definition, rules=[{"prefix": "in/", "actions": ["PutObject"]}], **options
    )
    assert changed.present()[0] is True
    assert [m for m, _p in api.writes()] == ["DELETE", "PUT"]


def test_a_custom_domain_ignores_settings_missing_from_a_partial_reply():
    path = BUCKETS + "/{bucket_name}/domains/custom/{domain}"
    definition = {
        "name": "r2_custom_domain",
        "id": "domain",
        "fields": {"enabled": {}, "min_tls": {"wire": "minTLS"}, "ciphers": {"unordered": True}},
        "read": ["GET", path],
        "create": ["POST", BUCKETS],
        "update": ["PUT", path],
    }
    options = dict(bucket_name="b", domain="x.example.com", enabled=True, min_tls="1.2", ciphers=None)
    partial = {"domain": "x.example.com", "enabled": True, "status": {"ssl": "unknown", "ownership": "unknown"}}
    assert make(R2CustomDomain, lambda *a: partial, definition, **options)[1].present()[0] is False
    complete = dict(partial, minTLS="1.0", status={"ssl": "active", "ownership": "active"})
    assert make(R2CustomDomain, lambda *a: complete, definition, **options)[1].present()[0] is True


def test_a_pull_consumer_leaves_out_the_settings_the_api_refuses():
    _api, consumer = make(QueueConsumer, None, {"name": "queue_consumer"})
    found = consumer.tidy({"type": "http_pull", "settings": {"batch_size": 5, "max_wait_time_ms": 0}})
    assert found["settings"] == {"batch_size": 5}


def test_a_queue_consumer_is_found_by_its_script():
    path = "/accounts/{account_id}/queues/{queue_id}/consumers"
    definition = {
        "name": "queue_consumer",
        "id": "consumer_id",
        "match": ["type", "script_name"],
        "fields": {"type": {}, "script_name": {}, "dead_letter_queue": {}},
        "list": path,
        "read": ["GET", path + "/{id}"],
        "create": ["POST", path],
    }
    found = {"consumer_id": "1", "type": "worker", "script": "reader", "dead_letter_queue": ""}

    def answer(method, path, headers, body):
        return found if path.endswith("/1") else [found]

    options = dict(queue_id="q", type="worker", script_name="reader", dead_letter_queue=None)
    assert make(QueueConsumer, answer, definition, **options)[1].present()[0] is False


KV = "/accounts/{account_id}/storage/kv/namespaces/{namespace_id}/values/{key_name}"
VALUE = {
    "name": "kv_value",
    "fields": {"value": {}, "metadata": {"map": True}},
    "create": ["PUT", KV],
    "read": ["GET", KV],
    "update": ["PUT", KV],
    "delete": ["DELETE", KV],
    "path_query": {"expiration_ttl": "expiration_ttl"},
}


@pytest.mark.parametrize(
    "value, metadata, changed",
    [("on\n", {"by": "me"}, False), ("on\n", None, False), ("off", {"by": "me"}, True), ("on\n", {}, True)],
)
def test_a_kv_value_is_written_only_when_it_differs(value, metadata, changed):
    def answer(method, path, headers, body):
        if method == "GET":
            return {"by": "me"} if "/metadata/" in path else (200, {"content-type": "text/plain"}, b"on\n")
        return {}

    options = dict(namespace_id="n", key_name="a/b", value=value, metadata=metadata, expiration_ttl=60)
    api, kv = make(KvValue, answer, VALUE, **options)
    assert kv.present()[0] is changed
    if changed:
        _method, path, headers, body = api.sent[-1]
        assert path.endswith("/values/a%2Fb?expiration_ttl=60")
        assert multipart.decode(body, headers["Content-Type"])["value"].decode() == value


def test_a_missing_kv_value_is_created():
    api, kv = make(
        KvValue,
        lambda m, *a: error(404, 10009, "no key") if m == "GET" else {},
        VALUE,
        **dict(namespace_id="n", key_name="k", value="1", metadata=None),
    )
    assert kv.present()[0] is True


@pytest.mark.parametrize(
    "there, changed",
    [(["route1.mx.cloudflare.net"], True), (["ROUTE1.mx.cloudflare.net.", "route2.mx.cloudflare.net"], False)],
)
def test_email_routing_is_on_only_when_its_mail_records_exist(there, changed):
    needed = [{"type": "MX", "name": "example.com", "content": "route%d.mx.cloudflare.net" % n} for n in (1, 2)]
    needed.append({"type": "TXT", "name": "example.com", "content": "v=spf1"})

    def answer(method, path, headers, body):
        return [{"type": "MX", "content": c} for c in there] if "/dns_records" in path else needed

    path = "/zones/{zone_id}/email/routing/dns"
    definition = {
        "name": "dns",
        "fields": {"name": {}},
        "read": ["GET", path],
        "create": ["POST", path],
        "delete": ["DELETE", path],
    }
    api, dns = make(RoutingDns, answer, definition, name=None)
    assert dns.present()[0] is changed
    assert api.writes() == ([("POST", path.replace("{zone_id}", IDS["zone_id"]))] if changed else [])
