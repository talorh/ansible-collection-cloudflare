# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import pytest

from ansible_collections.talorh.cloudflare.plugins.module_utils.client import CloudflareClient
from ansible_collections.talorh.cloudflare.plugins.module_utils.dns import DnsRecord, full_name
from ansible_collections.talorh.cloudflare.tests.unit.plugins.module_utils.fake_api import BASE, FakeApi, error

ZONE = "b" * 32
RECORDS = "/zones/%s/dns_records" % ZONE
RECORD = {
    "name": "dns_record",
    "fields": {"name": {"nocase": True}, "type": {}, "content": {"txt": True}, "ttl": {}},
    "create": ["POST", "/zones/{zone_id}/dns_records"],
    "read": ["GET", "/zones/{zone_id}/dns_records/{id}"],
    "update": ["PUT", "/zones/{zone_id}/dns_records/{id}"],
    "delete": ["DELETE", "/zones/{zone_id}/dns_records/{id}"],
    "list": "/zones/{zone_id}/dns_records",
    "match": ["name", "type", "content"],
    "query": {"name": "name", "type": "type"},
}


@pytest.fixture
def api():
    fake = FakeApi()
    fake.add("/zones", id=ZONE, name="example.com")
    fake.store[RECORDS] = {}
    return fake


@pytest.fixture
def record(api):
    client = CloudflareClient(api_token="test", base_url=BASE, opener=api, sleep=lambda s: None)
    return lambda **params: DnsRecord(client, RECORD, dict(params, zone_id=ZONE))


@pytest.mark.parametrize(
    "name, expected",
    [
        ("www", "www.example.com"),
        ("@", "example.com"),
        ("a.b", "a.b.example.com"),
        ("example.com", "example.com"),
        ("www.example.com", "www.example.com"),
        ("www.example.com.", "www.example.com"),
        ("WWW.Example.COM", "WWW.Example.COM"),
        ("notexample.com", "notexample.com.example.com"),
    ],
)
def test_full_name(name, expected):
    assert full_name(name, "example.com") == expected


def test_a_short_name_finds_the_record_the_second_time(api, record):
    options = dict(name="www", type="A", content="192.0.2.1", ttl=1)
    assert record(**options).present()[0] is True
    assert api.writes()[0][3]["name"] == "www.example.com"
    assert record(**options).present()[0] is False


def test_two_addresses_on_one_name_are_two_records(api, record):
    record(name="www.example.com", type="A", content="192.0.2.1").present()
    record(name="www.example.com", type="A", content="192.0.2.2").present()
    assert len(api.store[RECORDS]) == 2


def test_match_on_changes_an_address_in_place(api, record):
    record(name="www.example.com", type="A", content="192.0.2.1").present()
    changed = record(name="www.example.com", type="A", content="192.0.2.2", match_on=["name", "type"]).present()[0]
    assert changed is True
    assert [r["content"] for r in api.store[RECORDS].values()] == ["192.0.2.2"]


def test_a_token_that_cannot_read_the_zone_still_works(api, record):
    api.failures = [None, error(403, 9109, "Unauthorized")]
    assert record(name="www.example.com", type="A", content="192.0.2.1").present()[0] is True
