"""Test the api and resource_info modules."""

from __future__ import annotations

import pytest

from ansible_collections.talorh.cloudflare.plugins.module_utils.client import CloudflareClient, CloudflareError
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import ResourceError
from ansible_collections.talorh.cloudflare.plugins.modules import api as api_module, resource_info
from ansible_collections.talorh.cloudflare.tests.unit.plugins.module_utils.fake_api import BASE, FakeApi

ACCOUNT, ZONE = "a" * 32, "b" * 32
DEFAULTS = dict(method="GET", query={}, body=None, all_pages=False, account_id=None, zone_id=None)


@pytest.fixture(name="api")
def fixture_api():
    return FakeApi()


def send(api, check_mode=False, **given):
    client = CloudflareClient(api_token="t", base_url=BASE, opener=api, sleep=lambda s: None)
    return api_module.send(dict(DEFAULTS, **given), check_mode, client)


def test_a_get_returns_the_result_and_changes_nothing(api):
    for name in ("one", "two", "three"):
        api.add("/zones", name=name)
    first = send(api, path="zones")
    assert first["changed"] is False
    assert [z["name"] for z in first["result"]] == ["one", "two"]
    assert first["result_info"]["total_count"] == 3
    assert [z["name"] for z in send(api, path="/zones", all_pages=True)["result"]] == ["one", "two", "three"]


def test_a_zone_name_works_in_the_path(api):
    zone = api.add("/zones", name="example.com")["id"]
    api.add("/zones/%s/things" % zone, name="x")
    assert send(api, path="/zones/{zone_id}/things", zone_id="example.com")["result"][0]["name"] == "x"


def test_a_write_is_a_change_and_check_mode_skips_it(api):
    given = dict(path="/zones/{zone_id}/purge_cache", zone_id=ZONE, method="POST", body={"purge_everything": True})
    assert send(api, True, **given) == {"changed": True}
    assert api.requests == []
    assert send(api, **given)["changed"] is True
    assert api.writes()[0][3] == {"purge_everything": True}


@pytest.mark.parametrize(
    "given, message",
    [
        (dict(path="/x/{ruleset_id}"), "path can only contain"),
        (dict(path="/zones", method="POST", all_pages=True), "only works with method=GET"),
        (dict(path="/zones/{zone_id}"), "zone_id is needed"),
    ],
)
def test_mistakes(api, given, message):
    with pytest.raises(ResourceError, match=message):
        send(api, **given)


def test_an_error_from_cloudflare(api):
    with pytest.raises(CloudflareError, match="404"):
        send(api, path="/nothing/here")


def test_the_environment_only_counts_when_neither_scope_is_set(monkeypatch):
    monkeypatch.setenv("CLOUDFLARE_ACCOUNT_ID", ACCOUNT)
    monkeypatch.setenv("CLOUDFLARE_ZONE_ID", ZONE)
    assert resource_info.scopes(dict(account_id=None, zone_id="z")) == {"zone_id": "z"}
    assert resource_info.scopes(dict(account_id=None, zone_id=None)) == {"account_id": ACCOUNT, "zone_id": ZONE}
    monkeypatch.delenv("CLOUDFLARE_ACCOUNT_ID")
    assert resource_info.scopes(dict(account_id=None, zone_id=None)) == {"zone_id": ZONE}


@pytest.mark.parametrize(
    "path", ["/zones/../user/tokens", "/zones/./x", "/zones?per_page=1", "/zones#x", "/zones/a b", "/zones\n"]
)
def test_a_path_that_could_reach_another_endpoint_is_refused(api, path):
    with pytest.raises(ResourceError, match="path can't contain"):
        send(api, path=path)
    assert api.requests == []
