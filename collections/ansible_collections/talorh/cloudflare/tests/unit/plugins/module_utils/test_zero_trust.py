from __future__ import annotations

import json

import pytest

from ansible_collections.talorh.cloudflare.plugins.module_utils import zero_trust
from ansible_collections.talorh.cloudflare.plugins.module_utils.client import CloudflareClient
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import ResourceError
from ansible_collections.talorh.cloudflare.plugins.modules import (
    zero_trust_device_posture_rule,
    zero_trust_dex_test,
    zero_trust_gateway_certificate,
    zero_trust_list,
    zero_trust_tunnel_cloudflared,
    zero_trust_tunnel_warp_connector,
)
from ansible_collections.talorh.cloudflare.tests.unit.plugins.module_utils.fake_api import BASE, FakeApi

ACCOUNT = "/accounts/" + "a" * 32


def make(kind, module, replies, check_mode=False, **params):
    """Return the resource and the list of (method, path, body) it sends."""
    sent = []

    def opener(method, url, headers, body):
        path = url[len(BASE + ACCOUNT) :].split("?")[0]
        if method != "GET":
            sent.append((method, path, json.loads(body) if body else None))
        return 200, {}, json.dumps({"success": True, "result": replies.get((method, path))}).encode()

    client = CloudflareClient(api_token="t", base_url=BASE, opener=opener, sleep=lambda s: None)
    made = kind(client, module.DEFINITION, dict(dict(account_id="a" * 32, state="present"), **params), check_mode)
    made.prepare()
    return made, sent


TUNNEL = {"id": "t1", "name": "sydney", "config_src": "cloudflare", "deleted_at": None}
TUNNELS = {
    ("GET", "/cfd_tunnel"): [dict(TUNNEL, id="t0", deleted_at="2026-01-01T00:00:00Z"), TUNNEL],
    ("GET", "/cfd_tunnel/t0"): dict(TUNNEL, id="t0", deleted_at="2026-01-01T00:00:00Z"),
    ("GET", "/cfd_tunnel/t1"): TUNNEL,
    ("GET", "/cfd_tunnel/t1/token"): "the-token",
}


def test_a_deleted_tunnel_with_the_same_name_is_ignored():
    tunnel, sent = make(zero_trust.Tunnel, zero_trust_tunnel_cloudflared, TUNNELS, name="sydney")
    changed, _before, after = tunnel.present()
    assert (changed, after["id"], sent) == (False, "t1", [])
    assert "token" not in after


def test_the_token_is_only_returned_when_asked_for():
    tunnel, _sent = make(zero_trust.Tunnel, zero_trust_tunnel_cloudflared, TUNNELS, name="sydney", include_token=True)
    assert tunnel.present()[2]["token"] == "the-token"


def test_a_tunnel_that_check_mode_would_create_has_no_token():
    tunnel, sent = make(
        zero_trust.Tunnel, zero_trust_tunnel_cloudflared, TUNNELS, True, name="melbourne", include_token=True
    )
    changed, _before, after = tunnel.present()
    assert (changed, sent, "token" in after) == (True, [], False)


@pytest.mark.parametrize("metadata, changed", [({"ha": True}, False), ({"ha": False}, True), ({}, False)])
def test_high_availability_is_read_from_the_metadata(metadata, changed):
    there = {"id": "w1", "name": "branch", "metadata": metadata}
    replies = {("GET", "/warp_connector"): [there], ("GET", "/warp_connector/w1"): there}
    connector, _sent = make(
        zero_trust.Tunnel, zero_trust_tunnel_warp_connector, replies, True, name="branch", ha=True, recreate=True
    )
    assert connector.present()[0] is changed


LIST = {"id": "l1", "name": "Partners", "type": "DOMAIN", "description": "", "count": 2}
ITEMS = [{"value": "a.example.com", "description": "One"}, {"value": "b.example.com"}]
LISTS = {
    ("GET", "/gateway/lists"): [LIST],
    ("GET", "/gateway/lists/l1"): LIST,
    ("GET", "/gateway/lists/l1/items"): ITEMS,
    ("PUT", "/gateway/lists/l1"): LIST,
}


def test_list_items_match_in_any_order_and_case():
    items = [{"value": "B.example.com"}, {"value": "a.example.com", "description": "One"}]
    made, sent = make(zero_trust.GatewayList, zero_trust_list, LISTS, name="Partners", type="DOMAIN", items=items)
    assert (made.present()[0], sent) == (False, [])


def test_changing_only_the_description_keeps_the_items():
    made, sent = make(zero_trust.GatewayList, zero_trust_list, LISTS, name="Partners", description="Ours")
    assert made.present()[0] is True
    assert sent[0][2]["items"] == ITEMS


OLD = {"id": "c1", "type": "gateway_managed", "binding_status": "available", "created_at": "2025-01-01T00:00:00Z"}
NEW = {"id": "c2", "type": "gateway_managed", "binding_status": "inactive", "created_at": "2026-01-01T00:00:00Z"}
GOING = dict(NEW, id="c3", binding_status="pending_deletion", created_at="2026-02-01T00:00:00Z")
OURS = dict(NEW, id="c4", type="custom", created_at="2026-03-01T00:00:00Z")


def certificate(there, check_mode=False, **params):
    replies = {("GET", "/gateway/certificates"): there, ("POST", "/gateway/certificates"): dict(NEW, id="c9")}
    for one in there + [dict(NEW, id="c9")]:
        replies[("GET", "/gateway/certificates/" + one["id"])] = one
    return make(zero_trust.GatewayCertificate, zero_trust_gateway_certificate, replies, check_mode, **params)


def test_the_newest_certificate_that_cloudflare_made_is_used():
    made, sent = certificate([OLD, NEW, GOING, OURS])
    changed, _before, after = made.present()
    assert (changed, after["id"], sent) == (False, "c2", [])


def test_a_certificate_is_turned_on_and_off():
    made, sent = certificate([OLD, NEW], activate=True)
    assert made.present()[0] is True
    assert sent == [("POST", "/gateway/certificates/c2/activate", {})]
    made, sent = certificate([OLD], activate=False)
    assert made.present()[0] is True
    assert sent == [("POST", "/gateway/certificates/c1/deactivate", {})]
    made, sent = certificate([OLD], activate=True)
    assert (made.present()[0], sent) == (False, [])


def test_a_certificate_is_created_when_there_is_none():
    made, sent = certificate([OURS], activate=True, validity_period_days=365)
    assert made.present()[0] is True
    assert sent == [
        ("POST", "/gateway/certificates", {"validity_period_days": 365}),
        ("POST", "/gateway/certificates/c9/activate", {}),
    ]


def test_check_mode_creates_and_activates_nothing():
    for there in ([], [NEW]):
        made, sent = certificate(there, True, activate=True)
        assert (made.present()[0], sent) == (True, [])


def test_deleting_a_certificate_needs_its_id():
    made, _sent = certificate([OLD], state="absent")
    with pytest.raises(ResourceError, match="Set id"):
        made.absent()


@pytest.mark.parametrize(
    "given, wanted", [("30m", "0h30m0s"), ("1h", "1h0m0s"), ("0h5m0s", "0h5m0s"), ("90m", "1h30m0s")]
)
def test_the_test_interval_is_written_out_in_full(given, wanted):
    made, sent = make(
        zero_trust.DexTest,
        zero_trust_dex_test,
        {("GET", "/dex/devices/dex_tests"): [], ("POST", "/dex/devices/dex_tests"): {"test_id": "d1"}},
        name="Intranet",
        enabled=True,
        interval=given,
        data={"host": "https://example.com", "kind": "http", "method": "GET"},
    )
    made.present()
    assert sent[0][2]["interval"] == wanted


def test_only_the_name_of_a_warp_check_is_compared():
    there = {"id": "r1", "name": "WARP", "type": "warp", "input": {}, "match": []}
    replies = {("GET", "/devices/posture"): [there], ("GET", "/devices/posture/r1"): there}
    made, sent = make(
        zero_trust.PostureRule,
        zero_trust_device_posture_rule,
        replies,
        name="WARP",
        type="warp",
        schedule="5m",
        match=[{"platform": "mac"}],
    )
    assert (made.present()[0], sent) == (False, [])


# Routes

ROUTES = "/accounts/%s/teamnet/routes" % ("a" * 32)
NETWORKS = "/accounts/%s/teamnet/virtual_networks" % ("a" * 32)
ROUTE = {
    "name": "zero_trust_tunnel_cloudflared_route",
    "fields": {"network": {}, "tunnel_id": {}, "virtual_network_id": {}, "comment": {}},
    "create": ["POST", "/accounts/{account_id}/teamnet/routes"],
    "read": ["GET", "/accounts/{account_id}/teamnet/routes/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/teamnet/routes/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/teamnet/routes/{id}"],
    "list": "/accounts/{account_id}/teamnet/routes",
    "match": ["network", "virtual_network_id"],
}


@pytest.fixture
def routes():
    fake = FakeApi(page_size=50)
    fake.add(NETWORKS, id="default-net", name="default", is_default_network=True)
    fake.add(NETWORKS, id="staging-net", name="staging", is_default_network=False)
    fake.add(ROUTES, id="theirs", network="10.0.0.0/24", tunnel_id="t1", virtual_network_id="staging-net")
    return fake


def route(fake, **params):
    client = CloudflareClient(api_token="test", base_url=BASE, opener=fake, sleep=lambda s: None)
    made = zero_trust.TunnelRoute(client, ROUTE, dict(params, account_id="a" * 32))
    made.prepare()
    return made


def test_a_route_in_another_virtual_network_is_not_ours_to_delete(routes):
    assert route(routes, network="10.0.0.0/24", state="absent").absent()[0] is False
    assert "theirs" in routes.store[ROUTES]


def test_a_route_in_another_virtual_network_is_not_ours_to_change(routes):
    changed, _before, after = route(routes, network="10.0.0.0/24", tunnel_id="t2").present()
    assert changed is True and after["virtual_network_id"] == "default-net"
    assert routes.store[ROUTES]["theirs"]["tunnel_id"] == "t1"
    assert len(routes.store[ROUTES]) == 2


def test_naming_the_virtual_network_finds_its_route(routes):
    made = route(routes, network="10.0.0.0/24", tunnel_id="t2", virtual_network_id="staging-net")
    assert made.present()[0] is True
    assert routes.store[ROUTES]["theirs"]["tunnel_id"] == "t2"


def test_no_default_virtual_network_stops_the_module(routes):
    del routes.store[NETWORKS]["default-net"]
    with pytest.raises(ResourceError, match="Set virtual_network_id"):
        route(routes, network="10.0.0.0/24")
