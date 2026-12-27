# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import pytest

from ansible_collections.talorh.cloudflare.plugins.module_utils.accounts import Account, AccountToken, Member, Zone
from ansible_collections.talorh.cloudflare.plugins.module_utils.client import CloudflareClient
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import ResourceError
from ansible_collections.talorh.cloudflare.tests.unit.plugins.module_utils.fake_api import BASE, FakeApi

ACCOUNT = "a" * 32
ROLE, OTHER_ROLE = "1" * 32, "2" * 32
MEMBERS = "/accounts/%s/members" % ACCOUNT
TOKENS = "/accounts/%s/tokens" % ACCOUNT
MEMBER = {
    "name": "account_member",
    "fields": {"email": {"nocase": True}, "roles": {"pick": "id", "unordered": True}, "policies": {}},
    "create": ["POST", "/accounts/{account_id}/members"],
    "read": ["GET", "/accounts/{account_id}/members/{id}"],
    "update": ["PUT", "/accounts/{account_id}/members/{id}"],
    "list": "/accounts/{account_id}/members",
    "match": ["email"],
}
TOKEN = {
    "name": "account_token",
    "fields": {"name": {}, "policies": {"fields": {"effect": {}, "permission_groups": {"fields": {"id": {}}}}}},
    "create": ["POST", "/accounts/{account_id}/tokens"],
    "list": "/accounts/{account_id}/tokens",
    "match": ["name"],
}


@pytest.fixture
def api():
    fake = FakeApi()
    fake.store[MEMBERS], fake.store[TOKENS] = {}, {}
    fake.add("/accounts/%s/roles" % ACCOUNT, id=ROLE, name="DNS")
    fake.add("/accounts/%s/roles" % ACCOUNT, id=OTHER_ROLE, name="Firewall")
    fake.add(TOKENS + "/permission_groups", id="g1", name="DNS Write")
    return fake


@pytest.fixture
def make(api):
    client = CloudflareClient(api_token="test", base_url=BASE, opener=api, sleep=lambda s: None)

    def build(kind, definition, **params):
        made = kind(client, definition, dict(params, account_id=ACCOUNT))
        made.prepare()
        return made

    return build


def test_roles_can_be_names(api, make):
    make(Member, MEMBER, email="a@example.com", roles=["dns", OTHER_ROLE]).present()
    assert api.writes()[0][3]["roles"] == [ROLE, OTHER_ROLE]


def test_roles_returned_as_objects_match_and_are_sent_back_as_objects(api, make):
    api.add(MEMBERS, email="a@example.com", roles=[{"id": ROLE, "name": "DNS"}])
    assert make(Member, MEMBER, email="A@example.com", roles=["DNS"]).present()[0] is False
    assert make(Member, MEMBER, email="a@example.com", roles=["DNS", "Firewall"]).present()[0] is True
    assert api.writes()[0][3]["roles"] == [{"id": ROLE}, {"id": OTHER_ROLE}]


def test_an_unknown_role_is_explained(make):
    with pytest.raises(ResourceError, match="Found 0 roles named 'Admin'"):
        make(Member, MEMBER, email="a@example.com", roles=["Admin"])


def test_token_permissions_can_be_names(api, make):
    policies = [{"effect": "allow", "permission_groups": [{"id": None, "name": "DNS Write"}]}]
    make(AccountToken, TOKEN, name="ci", policies=policies).present()
    assert api.writes()[0][3]["policies"] == [{"effect": "allow", "permission_groups": [{"id": "g1"}]}]


def test_a_permission_group_needs_an_id_or_name(make):
    with pytest.raises(ResourceError, match="needs an id or a name"):
        make(AccountToken, TOKEN, name="ci", policies=[{"effect": "allow", "permission_groups": [{}]}])


def test_a_zone_is_created_in_its_account(api, make):
    api.store["/zones"] = {}
    zone = {"name": "zone", "fields": {"name": {}}, "create": ["POST", "/zones"], "list": "/zones", "match": ["name"]}
    make(Zone, zone, name="example.com").present()
    assert api.writes()[0][3] == {"name": "example.com", "account": {"id": ACCOUNT}}


def test_only_a_standalone_account_sends_an_idempotency_key(make):
    assert "Idempotency-Key" in make(Account, {"name": "account"}, standalone=True).headers()
    assert make(Account, {"name": "account"}).headers() == {}
