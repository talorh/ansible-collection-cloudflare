# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import pytest

from ansible_collections.talorh.cloudflare.plugins.module_utils.client import CloudflareClient
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import Resource, ResourceError
from ansible_collections.talorh.cloudflare.tests.unit.plugins.module_utils.fake_api import BASE, FakeApi

ACCOUNT, ZONE = "a" * 32, "b" * 32
TUNNELS = "/accounts/%s/tunnels" % ACCOUNT
ROUTES = "/accounts/%s/routes" % ACCOUNT
POOLS = "/accounts/%s/pools" % ACCOUNT
BALANCERS = "/zones/%s/load_balancers" % ZONE
LEVELS = "/accounts/%s/groups/%s/levels"
TUNNEL = {"label": "tunnel", "list": "/accounts/{account_id}/tunnels", "name": "name", "id": "id"}
ROUTE = {
    "name": "tunnel_route",
    "fields": {"network": {}, "tunnel_id": {"ref": "tunnel"}},
    "create": ["POST", "/accounts/{account_id}/routes"],
    "read": ["GET", "/accounts/{account_id}/routes/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/routes/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/routes/{id}"],
    "list": "/accounts/{account_id}/routes",
    "match": ["network"],
    "targets": {"tunnel": dict(TUNNEL, dead={"deleted_at": ["*"]})},
}
CONFIG = {
    "name": "tunnel_config",
    "fields": {"mode": {}},
    "create": ["PUT", "/accounts/{account_id}/tunnels/{tunnel_id}/config"],
    "read": ["GET", "/accounts/{account_id}/tunnels/{tunnel_id}/config"],
    "update": ["PUT", "/accounts/{account_id}/tunnels/{tunnel_id}/config"],
    "delete": ["DELETE", "/accounts/{account_id}/tunnels/{tunnel_id}/config"],
    "path_refs": {"tunnel_id": "tunnel"},
    "targets": {"tunnel": TUNNEL},
}
POOL = {"label": "pool", "list": "/accounts/{account_id}/pools", "name": "name", "id": "id"}


@pytest.fixture(name="api")
def fixture_api():
    api = FakeApi()
    api.store[ROUTES] = {}
    api.store[TUNNELS] = {}
    return api


def make(api, definition, check_mode=False, **params):
    client = CloudflareClient(api_token="t", base_url=BASE, opener=api, sleep=lambda s: None)
    if "zone_id" not in params:
        params["account_id"] = ACCOUNT
    resource = Resource(client, definition, dict(dict(state="present"), **params), check_mode)
    resource.resolve_references()
    return resource


def test_a_name_becomes_an_id(api):
    api.add(TUNNELS, name="sydney", deleted_at="2026-01-01T00:00:00Z")
    tunnel = api.add(TUNNELS, name="sydney")
    make(api, ROUTE, network="10.0.0.0/8", tunnel_id="sydney").present()
    assert api.writes()[0][3] == {"network": "10.0.0.0/8", "tunnel_id": tunnel["id"]}
    assert make(api, ROUTE, network="10.0.0.0/8", tunnel_id="sydney").present()[0] is False


@pytest.mark.parametrize("given", ["c" * 32, "91ab5cd3-8a85-4b36-b25a-7c0495bb05f0"])
def test_an_id_is_used_without_looking_it_up(api, given):
    assert make(api, ROUTE, network="10.0.0.0/8", tunnel_id=given).params["tunnel_id"] == given
    assert api.requests == []


def test_an_unusual_id_still_works(api):
    api.add(TUNNELS, id="42", name="sydney")
    assert make(api, ROUTE, network="10.0.0.0/8", tunnel_id="42").params["tunnel_id"] == "42"


def test_an_unknown_name_is_an_error_that_lists_the_known_ones(api):
    api.add(TUNNELS, name="sydney")
    with pytest.raises(ResourceError, match="tunnel_id: There is no tunnel called 'sydny'. Known names: sydney"):
        make(api, ROUTE, network="10.0.0.0/8", tunnel_id="sydny")


def test_a_name_that_is_used_twice_is_an_error(api):
    first, second = api.add(TUNNELS, name="sydney"), api.add(TUNNELS, name="sydney")
    with pytest.raises(ResourceError) as caught:
        make(api, ROUTE, network="10.0.0.0/8", tunnel_id="sydney")
    assert first["id"] in str(caught.value)
    assert second["id"] in str(caught.value)


def test_check_mode_allows_a_name_that_an_earlier_task_creates(api):
    route = make(api, ROUTE, True, network="10.0.0.0/8", tunnel_id="new")
    assert route.present()[0] is True
    assert "There is no tunnel called 'new'" in route.warnings[0]
    config = make(api, CONFIG, True, tunnel_id="new", mode="on")
    assert config.present()[0] is True
    assert api.writes() == []


def test_removing_something_from_an_object_that_is_gone_changes_nothing(api):
    assert make(api, CONFIG, tunnel_id="gone", state="absent").absent() == (False, None, None)
    assert api.writes() == []


def test_a_name_that_does_not_matter_when_deleting_is_ignored(api):
    api.add(ROUTES, network="10.0.0.0/8", tunnel_id="c" * 32)
    route = make(api, ROUTE, network="10.0.0.0/8", tunnel_id="gone", state="absent")
    assert route.absent()[0] is True


def test_names_work_inside_lists_and_dictionaries_and_from_a_zone(api):
    definition = {
        "name": "load_balancer",
        "fields": {
            "name": {},
            "default_pools": {"ref": "pool"},
            "region_pools": {"map": True, "ref": "pool"},
            "rules": {"fields": {"overrides": {"fields": {"fallback_pool": {"ref": "pool"}}}}},
        },
        "create": ["POST", "/zones/{zone_id}/load_balancers"],
        "list": "/zones/{zone_id}/load_balancers",
        "match": ["name"],
        "targets": {"pool": POOL},
    }
    api.singletons["/zones/" + ZONE] = {"id": ZONE, "account": {"id": ACCOUNT}}
    api.store[BALANCERS] = {}
    one, two = api.add(POOLS, name="one")["id"], api.add(POOLS, name="two")["id"]
    given = dict(
        default_pools=["one", two],
        region_pools={"OC": ["two"]},
        rules=[{"overrides": {"fallback_pool": "one"}}],
    )
    balancer = make(api, definition, zone_id=ZONE, name="www", **given)
    balancer.present()
    sent = api.writes()[0][3]
    assert sent["default_pools"] == [one, two]
    assert sent["region_pools"] == {"OC": [two]}
    assert sent["rules"] == [{"overrides": {"fallback_pool": one}}]
    assert len([r for r in api.requests if r[1] == POOLS]) == 1
    assert given["rules"] == [{"overrides": {"fallback_pool": "one"}}]


def test_a_name_can_depend_on_the_option_beside_it(api):
    group = api.add("/accounts/%s/groups" % ACCOUNT, name="Policy")["id"]
    level = api.add(LEVELS % (ACCOUNT, group), name="Secret")["id"]
    definition = {
        "name": "data_class",
        "fields": {"levels": {"fields": {"group_id": {"ref": "group"}, "level_id": {"ref": "level"}}}},
        "targets": {
            "group": dict(TUNNEL, label="group", list="/accounts/{account_id}/groups"),
            "level": dict(TUNNEL, label="level", list="/accounts/{account_id}/groups/{group_id}/levels"),
        },
    }
    made = make(api, definition, levels=[{"group_id": "Policy", "level_id": "Secret"}])
    assert made.params["levels"] == [{"group_id": group, "level_id": level}]
