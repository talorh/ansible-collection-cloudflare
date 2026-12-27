# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import pytest

from ansible_collections.talorh.cloudflare.plugins.module_utils.client import CloudflareClient
from ansible_collections.talorh.cloudflare.plugins.module_utils.security import AccessRule, ListedByPost, PageRule
from ansible_collections.talorh.cloudflare.tests.unit.plugins.module_utils.fake_api import BASE, FakeApi

ZONE = "b" * 32


@pytest.fixture
def api():
    return FakeApi()


@pytest.fixture
def client(api):
    return CloudflareClient(api_token="test", base_url=BASE, opener=api, sleep=lambda s: None)


def resource(name, path, fields, match):
    return {
        "name": name,
        "fields": fields,
        "create": ["POST", path],
        "read": ["GET", path + "/{id}"],
        "update": ["PUT", path + "/{id}"],
        "delete": ["DELETE", path + "/{id}"],
        "list": path,
        "match": match,
    }


def test_a_rule_inherited_from_the_account_is_not_the_zones_own(api, client):
    definition = resource(
        "access_rule", "/{scope}/firewall/access_rules/rules", {"mode": {}, "configuration": {}}, ["configuration"]
    )
    path = "/zones/%s/firewall/access_rules/rules" % ZONE
    options = dict(zone_id=ZONE, mode="block", configuration={"target": "ip", "value": "192.0.2.1"})
    api.add(path, mode="block", configuration=options["configuration"], scope={"type": "organization"})
    assert AccessRule(client, definition, options).present()[0] is True
    api.store[path].popitem()
    api.add(path, mode="block", configuration=options["configuration"], scope={"type": "zone"})
    assert AccessRule(client, definition, options).present()[0] is False


@pytest.fixture
def page_rule(api, client):
    actions = {
        "replace": True,
        "fields": {"cache_level": {}, "always_use_https": {}, "cache_key_fields": {"kept": True}},
    }
    definition = resource("page_rule", "/zones/{zone_id}/pagerules", {"target": {}, "actions": actions}, ["target"])
    api.store["/zones/%s/pagerules" % ZONE] = {}
    return lambda **params: PageRule(client, definition, dict(params, zone_id=ZONE))


def test_a_page_rule_is_sent_the_way_the_api_wants_it(api, page_rule):
    options = dict(target="example.com/*", actions={"cache_level": "bypass", "always_use_https": True})
    assert page_rule(**options).present()[0] is True
    assert api.writes()[0][3] == {
        "targets": [{"target": "url", "constraint": {"operator": "matches", "value": "example.com/*"}}],
        "actions": [{"id": "cache_level", "value": "bypass"}, {"id": "always_use_https"}],
    }
    assert page_rule(**options).present()[0] is False


def test_an_action_left_out_of_a_page_rule_is_removed(api, page_rule):
    page_rule(target="example.com/*", actions={"cache_level": "bypass", "always_use_https": True}).present()
    assert page_rule(target="example.com/*", actions={"cache_level": "bypass"}).present()[0] is True
    assert api.writes()[-1][3]["actions"] == [{"id": "cache_level", "value": "bypass"}]


def test_a_cache_key_is_filled_in_and_can_ignore_every_query_string(api, page_rule):
    key = {"query_string": {"exclude": ["*"]}}
    made = page_rule(target="example.com/*", actions={"cache_key_fields": key})
    made.present()
    value = api.writes()[0][3]["actions"][0]["value"]
    assert value["query_string"] == {"include": [], "exclude": "*"}
    assert value["host"] == {"resolved": False}
    assert made.find()["actions"]["cache_key_fields"]["query_string"]["exclude"] == ["*"]


def test_objects_listed_by_post_are_read_page_by_page(api, client):
    path = "/accounts/{account_id}/cloudforce-one/requests"
    made = ListedByPost(client, {"name": "r", "fields": {}, "list": path}, {"account_id": "a" * 32})
    api.failures = [api.reply([{"id": str(i)} for i in range(50)]), api.reply([{"id": "50"}])]
    assert len(made.all()) == 51
    assert [c[3]["page"] for c in api.requests] == [1, 2]
