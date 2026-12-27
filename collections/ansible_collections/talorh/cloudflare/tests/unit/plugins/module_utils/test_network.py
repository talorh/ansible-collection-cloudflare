# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

from urllib.parse import unquote

import pytest

from ansible_collections.talorh.cloudflare.plugins.module_utils.client import CloudflareClient
from ansible_collections.talorh.cloudflare.plugins.module_utils.network import AddressMap, Appliance, MagicResource
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import ResourceError
from ansible_collections.talorh.cloudflare.tests.unit.plugins.module_utils.fake_api import BASE, FakeApi

ACCOUNT = "a" * 32
TUNNELS = "/accounts/%s/magic/gre_tunnels" % ACCOUNT
MAPS = "/accounts/%s/addressing/address_maps" % ACCOUNT
CONNECTORS = "/accounts/%s/magic/connectors" % ACCOUNT


def crud(name, path, update, fields, **extra):
    one = path.replace(ACCOUNT, "{account_id}") + "/{id}"
    many = path.replace(ACCOUNT, "{account_id}")
    return dict(
        {
            "name": name,
            "fields": fields,
            "create": ["POST", many],
            "read": ["GET", one],
            "update": [update, one],
            "delete": ["DELETE", one],
            "list": many,
        },
        **extra,
    )


TUNNEL = crud(
    "gre_tunnel", TUNNELS, "PUT", {"name": {}, "interface_address": {}, "mtu": {"type": "int"}}, match=["name"]
)
MAP = crud(
    "address_map",
    MAPS,
    "PATCH",
    {
        "description": {},
        "ips": {"unordered": True},
        "memberships": {"unordered": True, "fields": {"kind": {}, "identifier": {}}},
    },
    match=["description"],
)
APPLIANCE = crud(
    "appliance",
    CONNECTORS,
    "PATCH",
    {"device": {"fields": {"serial_number": {}, "id": {}, "provision_license": {"hidden": True}}}, "notes": {}},
)


class Network(FakeApi):
    """Wraps tunnels in a key, and lists address maps without their addresses, as Cloudflare does."""

    def answer(self, method, path, query, sent):
        if path.startswith(TUNNELS):
            status, headers, body = super().answer(method, path, query, sent)
            if path != TUNNELS and method in ("GET", "PUT") and status == 200:
                key = "gre_tunnel" if method == "GET" else "modified_gre_tunnel"
                return self.reply({key: self.store[TUNNELS][path.rsplit("/", 1)[1]]})
            return status, headers, body
        parts = path.replace(MAPS, "").strip("/").split("/")
        if path.startswith(MAPS) and len(parts) == 3:
            return self.change(method, self.store[MAPS][parts[0]], parts[1], parts[2])
        if path == MAPS and method == "GET":
            return self.reply(
                [
                    dict((k, v) for k, v in m.items() if k not in ("ips", "memberships"))
                    for m in self.store[MAPS].values()
                ]
            )
        return super().answer(method, path, query, sent)

    def change(self, method, found, kind, name):
        name = unquote(name)
        if kind == "ips":
            found["ips"] = [i for i in found["ips"] if i["ip"] != name] + ([{"ip": name}] if method == "PUT" else [])
            assert found["ips"] or not found["memberships"], "removed the last address of a map with members"
        else:
            member = {"kind": kind[:-1], "identifier": name}
            found["memberships"] = [m for m in found["memberships"] if m != member] + (
                [member] if method == "PUT" else []
            )
        return self.reply({})


@pytest.fixture
def api():
    fake = Network()
    fake.store = {TUNNELS: {}, MAPS: {}, CONNECTORS: {}}
    return fake


def make(api, kind, definition, **params):
    client = CloudflareClient(api_token="t", base_url=BASE, opener=api, sleep=lambda s: None)
    return kind(client, definition, dict(params, account_id=ACCOUNT))


def test_wrapped_tunnels_are_understood(api):
    options = dict(name="syd", interface_address="10.0.0.1/30", mtu=1476)
    assert make(api, MagicResource, TUNNEL, **options).present()[0] is True
    assert make(api, MagicResource, TUNNEL, **options).present()[0] is False
    changed, _before, after = make(
        api, MagicResource, TUNNEL, **dict(options, interface_address="10.0.0.2/30")
    ).present()
    assert (changed, after["interface_address"]) == (True, "10.0.0.2/30")


def test_an_address_map_changes_one_member_at_a_time(api):
    api.add(MAPS, description="web", ips=[{"ip": "192.0.2.1"}], memberships=[{"kind": "zone", "identifier": "old"}])
    options = dict(
        description="web",
        ips=["2001:DB8::1"],
        memberships=[{"kind": "account", "identifier": "new"}],
    )
    changed, _before, after = make(api, AddressMap, MAP, **options).present()
    assert changed is True
    assert after["ips"] == ["2001:DB8::1"]
    one = MAPS + "/" + after["id"]
    assert [(m, p.replace(one, "")) for m, p, _q, _b in api.writes()] == [
        ("PUT", "/ips/2001%3ADB8%3A%3A1"),
        ("PUT", "/accounts/new"),
        ("DELETE", "/zones/old"),
        ("DELETE", "/ips/192.0.2.1"),
    ]
    assert make(api, AddressMap, MAP, **options).present()[0] is False


def test_leaving_out_the_addresses_keeps_them(api):
    api.add(MAPS, description="web", ips=[{"ip": "192.0.2.1"}], memberships=[])
    assert make(api, AddressMap, MAP, description="web").present()[0] is False


def test_an_appliance_is_found_by_its_hardware_and_never_licensed_twice(api):
    api.add(CONNECTORS, device={"id": "1", "serial_number": "ABC"}, notes="old")
    options = dict(device={"serial_number": "ABC", "id": None, "provision_license": True}, notes="new")
    assert make(api, Appliance, APPLIANCE, **options).present()[0] is True
    assert [b for _m, _p, _q, b in api.writes()] == [{"notes": "new"}]
    assert make(api, Appliance, APPLIANCE, **options).present()[0] is False


def test_an_appliance_needs_something_to_match(api):
    with pytest.raises(ResourceError, match="serial_number"):
        make(api, Appliance, APPLIANCE, device={"provision_license": True}, notes=None).present()
