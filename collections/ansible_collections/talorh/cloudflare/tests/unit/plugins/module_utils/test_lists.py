# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import pytest

from ansible_collections.talorh.cloudflare.plugins.module_utils.client import CloudflareClient
from ansible_collections.talorh.cloudflare.plugins.module_utils.lists import List, ListItem, network
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import ResourceError
from ansible_collections.talorh.cloudflare.tests.unit.plugins.module_utils.fake_api import BASE, FakeApi, error

ACCOUNT = "a" * 32
LISTS = "/accounts/%s/rules/lists" % ACCOUNT
FIELDS = {"ip": {}, "comment": {}, "redirect": {"fields": {"source_url": {}, "target_url": {}, "status_code": {}}}}
LIST = {
    "name": "list",
    "fields": {"name": {}, "kind": {}, "description": {}, "items": {"unordered": True, "fields": FIELDS}},
    "create": ["POST", "/accounts/{account_id}/rules/lists"],
    "read": ["GET", "/accounts/{account_id}/rules/lists/{id}"],
    "update": ["PUT", "/accounts/{account_id}/rules/lists/{id}"],
    "list": "/accounts/{account_id}/rules/lists",
    "match": ["name"],
    "immutable": ["name", "kind"],
}


class ListApi(FakeApi):
    """A fake that changes list items in the background, one operation at a time."""

    def __init__(self):
        super().__init__()
        self.lists = {}
        self.outcome = "completed"

    def answer(self, method, path, query, sent):
        if "/bulk_operations/" in path:
            return self.reply({"status": self.outcome, "error": "bad item"})
        if not path.endswith("/items"):
            return super().answer(method, path, query, sent)
        there = self.lists.setdefault(path, [])
        if method == "GET":
            return self.reply([i for i in there if query.get("search", "") in str(i)])
        if method == "DELETE":
            gone = [i["id"] for i in sent["items"]]
            self.lists[path] = [i for i in there if i["id"] not in gone]
        else:
            kept = [] if method == "PUT" else [i for i in there if i.get("ip") not in [s.get("ip") for s in sent]]
            self.lists[path] = kept + [dict(i, id="i-%s" % i.get("ip"), hostname={}) for i in sent]
        return self.reply({"operation_id": "op"})


@pytest.fixture
def api():
    fake = ListApi()
    fake.store[LISTS] = {}
    return fake


@pytest.fixture
def make(api):
    client = CloudflareClient(api_token="test", base_url=BASE, opener=api, sleep=lambda s: None)

    def build(handler=List, definition=None, **params):
        made = handler(client, definition or LIST, dict(params, account_id=ACCOUNT))
        made.prepare()
        return made

    return build


def item_module(make, **params):
    return make(ListItem, {"name": "list_item", "fields": FIELDS}, list_id="l1", **params)


def test_a_list_and_its_items_are_only_written_once(api, make):
    options = dict(
        name="offices", kind="ip", items=[{"ip": "192.0.2.0/24", "comment": "Sydney"}, {"ip": "198.51.100.7"}]
    )
    assert make(**options).present()[0] is True
    assert make(**options).present()[0] is False
    assert make(**dict(options, items=list(reversed(options["items"])))).present()[0] is False


def test_changed_items_replace_the_whole_list(api, make):
    make(name="offices", kind="ip", items=[{"ip": "192.0.2.1"}]).present()
    assert make(name="offices", kind="ip", items=[{"ip": "192.0.2.2"}]).present()[0] is True
    assert [i["ip"] for i in next(iter(api.lists.values()))] == ["192.0.2.2"]


def test_items_are_left_alone_when_not_given(api, make):
    make(name="offices", kind="ip", items=[{"ip": "192.0.2.1"}]).present()
    assert make(name="offices", kind="ip", description="All offices").present()[0] is True
    assert len(next(iter(api.lists.values()))) == 1


def test_a_failed_change_is_reported(api, make):
    api.outcome = "failed"
    with pytest.raises(ResourceError, match="bad item"):
        make(name="offices", kind="ip", items=[{"ip": "192.0.2.1"}]).present()


def test_a_change_waits_for_the_one_before_it(api, make):
    api.failures = [None, error(400, 10025, "there is a pending bulk operation on this account"), None]
    assert item_module(make, ip="192.0.2.1").present()[0] is True


def test_one_item_can_be_added_changed_and_removed(api, make):
    assert item_module(make, ip="192.0.2.1/32", comment="VPN").present()[0] is True
    assert item_module(make, ip="192.0.2.1", comment="VPN").present()[0] is False
    assert item_module(make, ip="192.0.2.1").present()[0] is False
    assert item_module(make, ip="192.0.2.1", comment="Old VPN").present()[0] is True
    assert item_module(make, ip="192.0.2.1").absent()[0] is True
    assert item_module(make, ip="192.0.2.1").absent()[0] is False


def test_an_item_needs_a_value(make):
    with pytest.raises(ResourceError, match="one of ip, asn, hostname or redirect"):
        item_module(make, comment="nothing").present()


@pytest.mark.parametrize(
    "given, stored",
    [
        ("192.0.2.1/32", "192.0.2.1"),
        ("192.0.2.9/24", "192.0.2.0/24"),
        ("2001:DB8:0:0::/32", "2001:db8::/32"),
        ("not an address", "not an address"),
    ],
)
def test_addresses_are_compared_the_way_cloudflare_stores_them(given, stored):
    assert network(given) == stored
