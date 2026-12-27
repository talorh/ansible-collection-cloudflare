# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Test the resource_id lookup."""

from __future__ import annotations

import pytest

from ansible_collections.talorh.cloudflare.plugins.lookup.resource_id import find_ids
from ansible_collections.talorh.cloudflare.plugins.module_utils.client import CloudflareClient
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import ResourceError
from ansible_collections.talorh.cloudflare.tests.unit.plugins.module_utils.fake_api import BASE, FakeApi

ACCOUNT, ZONE = "a" * 32, "b" * 32
LISTS = "/accounts/%s/gateway/lists" % ACCOUNT


@pytest.fixture(name="api")
def fixture_api():
    api = FakeApi()
    for name in ("Partners", "Risky domains", "Twice", "Twice"):
        api.add(LISTS, name=name)
    return api


def look_up(api, *names, **given):
    client = CloudflareClient(api_token="t", base_url=BASE, opener=api, sleep=lambda s: None)
    return find_ids(client, names, **dict(dict(resource="zero_trust_list", account_id=ACCOUNT), **given))


def test_ids_come_back_in_the_order_of_the_names(api):
    assert look_up(api, "Risky domains", "Partners") == ["%032x" % 2, "%032x" % 1]


@pytest.mark.parametrize("name, count", [("Nothing", 0), ("Twice", 2)])
def test_there_must_be_exactly_one(api, name, count):
    with pytest.raises(ResourceError, match="found %d with name=%s" % (count, name)):
        look_up(api, name)


def test_the_account_wins_when_both_are_set_as_variables(api):
    api.add("/accounts/%s/access/groups" % ACCOUNT, name="Operations", id="g")
    assert look_up(api, "Operations", resource="zero_trust_access_group", zone_id=ZONE) == ["g"]
