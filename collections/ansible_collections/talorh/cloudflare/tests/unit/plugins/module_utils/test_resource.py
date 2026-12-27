from __future__ import annotations

import copy

import pytest

from ansible_collections.talorh.cloudflare.plugins.module_utils.client import CloudflareClient, CloudflareError
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    Resource,
    ResourceError,
    masked_values,
    present_result,
    secret_free,
)
from ansible_collections.talorh.cloudflare.tests.unit.plugins.module_utils.fake_api import BASE, FakeApi, error

ACCOUNT = "a" * 32
LISTS = "/accounts/%s/gateway/lists" % ACCOUNT
LIST = {
    "name": "zero_trust_list",
    "fields": {
        "name": {},
        "type": {"nocase": True},
        "description": {},
        "items": {"unordered": True, "fields": {"value": {}, "description": {}}},
        "token": {"secret": True},
    },
    "create": ["POST", "/accounts/{account_id}/gateway/lists"],
    "read": ["GET", "/accounts/{account_id}/gateway/lists/{id}"],
    "update": ["PUT", "/accounts/{account_id}/gateway/lists/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/gateway/lists/{id}"],
    "list": "/accounts/{account_id}/gateway/lists",
    "match": ["name"],
    "required": ["name", "type"],
    "immutable": ["type"],
    "defaults": {"description": "Managed by Ansible"},
}
SETTING = {
    "name": "zero_trust_gateway_settings",
    "fields": {"tls": {"fields": {"enabled": {}, "fips": {}}}, "mode": {}},
    "create": ["PUT", "/accounts/{account_id}/gateway/configuration"],
    "read": ["GET", "/accounts/{account_id}/gateway/configuration"],
    "update": ["PUT", "/accounts/{account_id}/gateway/configuration"],
}


@pytest.fixture
def api():
    fake = FakeApi()
    fake.store[LISTS] = {}
    return fake


@pytest.fixture
def make(api):
    def build(definition, check_mode=False, **params):
        client = CloudflareClient(api_token="test", base_url=BASE, opener=api, sleep=lambda s: None)
        params.setdefault("account_id", ACCOUNT)
        return Resource(client, copy.deepcopy(definition), params, check_mode)

    return build


def test_a_missing_object_is_created_with_defaults(api, make):
    changed, before, after = make(LIST, name="blocked", type="IP").present()
    assert changed is True
    assert before is None
    assert after["description"] == "Managed by Ansible"
    assert [r[0] for r in api.writes()] == ["POST"]


def test_running_twice_changes_nothing_the_second_time(api, make):
    options = dict(name="blocked", type="IP", items=[{"value": "192.0.2.1"}, {"value": "192.0.2.2"}])
    assert make(LIST, **options).present()[0] is True
    options["items"].reverse()
    assert make(LIST, **options).present()[0] is False
    assert len(api.writes()) == 1


def test_an_update_keeps_the_options_left_out(api, make):
    api.add(LISTS, name="blocked", type="IP", description="Keep me", items=[{"value": "192.0.2.1"}])
    changed, before, after = make(LIST, name="blocked", items=[]).present()
    assert changed is True
    assert before["items"] == [{"value": "192.0.2.1"}]
    assert after["description"] == "Keep me"
    assert after["items"] == []


def test_a_patch_sends_only_what_changed(api, make):
    definition = dict(LIST, update=["PATCH", LIST["update"][1]])
    api.add(LISTS, name="blocked", type="IP", description="Old")
    make(definition, name="blocked", type="IP", description="New").present()
    assert api.writes()[0][3] == {"description": "New"}


@pytest.mark.parametrize("name", ["new", "blocked"])
def test_check_mode_writes_nothing_and_predicts_the_change(api, make, name):
    api.add(LISTS, name="blocked", type="IP", description="Old")
    changed, _before, after = make(LIST, True, name=name, type="IP", description="New").present()
    assert changed is True
    assert after["description"] == "New"
    assert api.writes() == []


def test_creating_without_required_options_names_them(make):
    with pytest.raises(ResourceError, match="creating it needs: type"):
        make(LIST, name="blocked").present()


def test_an_immutable_change_is_refused_unless_recreate_is_set(api, make):
    old = api.add(LISTS, name="blocked", type="IP", description="Keep me")
    with pytest.raises(ResourceError, match="recreate=true"):
        make(LIST, name="blocked", type="URL").present()
    assert api.writes() == []
    changed, _before, after = make(LIST, name="blocked", type="URL", recreate=True).present()
    assert changed is True
    assert [r[0] for r in api.writes()] == ["DELETE", "POST"]
    assert after["id"] != old["id"]
    assert after["description"] == "Keep me"


def test_two_matches_are_refused_and_listed(api, make):
    first = api.add(LISTS, name="blocked", type="IP")
    second = api.add(LISTS, name="blocked", type="URL")
    with pytest.raises(ResourceError) as caught:
        make(LIST, name="blocked").present()
    assert first["id"] in str(caught.value)
    assert second["id"] in str(caught.value)
    assert make(LIST, name="blocked", type="URL", match_on=["name", "type"]).present()[0] is False


def test_an_id_allows_a_rename(api, make):
    old = api.add(LISTS, name="blocked", type="IP")
    changed, _before, after = make(LIST, id=old["id"], name="allowed").present()
    assert (changed, after["name"], after["id"]) == (True, "allowed", old["id"])


def test_nothing_to_match_on_is_explained(make):
    with pytest.raises(ResourceError, match="Set id or name so"):
        make(LIST, type="IP").present()


def test_absent_deletes_once(api, make):
    api.add(LISTS, name="blocked", type="IP")
    assert make(LIST, name="blocked").absent()[0] is True
    assert make(LIST, name="blocked").absent()[0] is False
    assert [r[0] for r in api.writes()] == ["DELETE"]


def test_absent_in_check_mode_deletes_nothing(api, make):
    api.add(LISTS, name="blocked", type="IP")
    assert make(LIST, True, name="blocked").absent()[0] is True
    assert api.writes() == []


def test_an_object_that_goes_while_it_is_deleted_is_not_an_error(api, make):
    # Some objects stay listed once they are gone, such as a revoked certificate, so this isn't reported as a change.
    api.add(LISTS, name="blocked", type="IP")
    api.failures = [None, None, error(404, 1000, "gone")]
    assert make(LIST, name="blocked").absent()[0] is False


def test_an_empty_name_identifies_nothing(api, make):
    api.add(LISTS, type="IP")  # one object without a name
    with pytest.raises(ResourceError, match="name is empty"):
        make(LIST, name="", state="absent").absent()
    assert len(api.store[LISTS]) == 1


def test_an_id_that_is_gone_does_not_create_a_new_object_each_run(api, make):
    with pytest.raises(ResourceError, match="There is no zero trust list with the id gone"):
        make(LIST, id="gone", name="blocked", type="IP").present()
    assert api.writes() == []


def test_recreating_checks_what_creating_needs_before_it_deletes(api, make):
    definition = dict(LIST, fields=dict(LIST["fields"], token={"secret": True, "needed": True}))
    api.hide = ("token",)
    api.add(LISTS, id="l1", name="blocked", type="IP")
    with pytest.raises(ResourceError, match="set token too"):
        make(definition, name="blocked", type="DOMAIN", recreate=True).present()
    assert "l1" in api.store[LISTS]


def test_two_objects_with_the_name_of_a_parent_stop_the_module(api, make):
    definition = dict(
        LIST,
        fields=dict(LIST["fields"], group_id={"ref": "group"}),
        targets={"group": {"list": "/accounts/{account_id}/groups", "id": "id", "name": "name", "label": "group"}},
    )
    api.add("/accounts/%s/groups" % ACCOUNT, name="Staff")
    api.add("/accounts/%s/groups" % ACCOUNT, name="Staff")
    for check_mode, state in ((True, "present"), (False, "absent")):
        resource = make(definition, check_mode=check_mode, name="blocked", type="IP", group_id="Staff", state=state)
        with pytest.raises(ResourceError, match="2 of your groups are called 'Staff'"):
            resource.resolve_references()


def test_a_hidden_secret_is_only_resent_when_asked(api, make):
    api.hide = ("token",)
    options = dict(name="blocked", type="IP", token="hunter2")
    make(LIST, **options).present()
    assert make(LIST, **options).present()[0] is False
    changed, _before, _after = make(LIST, update_secrets="always", **options).present()
    assert changed is True
    assert api.writes()[-1][3]["token"] == "hunter2"


def test_secrets_never_reach_the_diff(make):
    resource = make(LIST, name="blocked", type="IP", token="hunter2")
    result = present_result(resource, *resource.present())
    assert "hunter2" not in str(result["diff"])
    assert result["diff"]["after"]["token"] == "VALUE_HIDDEN"


def test_a_setting_merges_nested_values(api, make):
    path = "/accounts/%s/gateway/configuration" % ACCOUNT
    api.singletons[path] = {"tls": {"enabled": True, "fips": True}, "mode": "a"}
    assert make(SETTING, tls={"enabled": True}).present()[0] is False
    changed, _before, after = make(SETTING, tls={"enabled": False}).present()
    assert changed is True
    assert after == {"tls": {"enabled": False, "fips": True}, "mode": "a"}


def test_an_account_name_is_turned_into_its_id(api, make):
    api.add("/accounts", id=ACCOUNT, name="Example Company")
    resource = make(LIST, account_id="Example Company", name="blocked", type="IP")
    resource.resolve_scopes()
    assert resource.present()[0] is True
    assert api.writes()[0][1] == LISTS


def test_an_unknown_account_name_stops_before_any_change(api, make):
    api.store["/accounts"] = {}
    with pytest.raises(ResourceError, match="no accounts named 'Example Company'"):
        make(LIST, account_id="Example Company", name="blocked").resolve_scopes()


def test_an_object_without_an_update_call_is_not_changed_silently(api, make):
    definition = dict((k, v) for k, v in LIST.items() if k != "update")
    api.add(LISTS, name="blocked", type="IP", description="Old")
    with pytest.raises(ResourceError, match="can't change a zero trust list once it exists"):
        make(definition, name="blocked", description="New").present()


DNSSEC = {
    "name": "zone_dnssec",
    "fields": {"status": {"accepts": {"active": ["pending"]}}},
    "create": ["PATCH", "/zones/{zone_id}/dnssec"],
    "read": ["GET", "/zones/{zone_id}/dnssec"],
    "update": ["PATCH", "/zones/{zone_id}/dnssec"],
    "delete": ["DELETE", "/zones/{zone_id}/dnssec"],
    "gone": {"status": ["disabled"]},
}
ZONE = "b" * 32


def test_turning_off_a_setting_that_is_already_off_changes_nothing(api, make):
    api.singletons["/zones/%s/dnssec" % ZONE] = {"status": "disabled"}
    assert make(DNSSEC, zone_id=ZONE).absent()[0] is False
    assert api.writes() == []


def test_a_setting_left_unchanged_by_a_delete_is_not_reported_as_changed(api, make):
    definition = dict((k, v) for k, v in DNSSEC.items() if k != "gone")
    api.singletons["/zones/%s/dnssec" % ZONE] = {"status": "disabled"}
    assert make(definition, zone_id=ZONE).absent()[0] is False


def test_a_module_for_accounts_and_zones_uses_whichever_is_set(api, make):
    definition = {
        "name": "access_rule",
        "fields": {"notes": {}},
        "create": ["POST", "/{scope}/firewall/access_rules/rules"],
        "read": ["GET", "/{scope}/firewall/access_rules/rules/{id}"],
        "list": "/{scope}/firewall/access_rules/rules",
        "match": ["notes"],
        "option_headers": {"jurisdiction": "cf-r2-jurisdiction"},
    }
    path = "/zones/%s/firewall/access_rules/rules" % ZONE
    api.store[path] = {}
    make(definition, account_id=None, zone_id=ZONE, notes="a").present()
    assert api.writes()[0][1] == path


def test_a_create_that_takes_a_list_is_wrapped(api, make):
    api.failures = [None, api.reply([{"id": "1", "expression": "true"}])]
    definition = {
        "name": "filter",
        "fields": {"expression": {}},
        "create": ["POST", "/accounts/{account_id}/gateway/lists"],
        "list": "/accounts/{account_id}/gateway/lists",
        "match": ["expression"],
        "body": "list",
    }
    _changed, _before, after = make(definition, expression="true").present()
    assert api.writes()[0][3] == [{"expression": "true"}]
    assert after["id"] == "1"


def test_a_list_that_is_the_whole_body_is_compared_and_sent_as_one(api, make):
    path = "/accounts/%s/iam/user_groups/g/members" % ACCOUNT
    definition = {
        "name": "user_group_members",
        "fields": {"members": {"unordered": True, "fields": {"id": {}}}},
        "whole": "members",
        "create": ["PUT", "/accounts/{account_id}/iam/user_groups/{user_group_id}/members"],
        "read": ["GET", "/accounts/{account_id}/iam/user_groups/{user_group_id}/members"],
        "update": ["PUT", "/accounts/{account_id}/iam/user_groups/{user_group_id}/members"],
        "delete": ["PUT", "/accounts/{account_id}/iam/user_groups/{user_group_id}/members", []],
        "gone": {"members": [[]]},
    }
    api.singletons[path] = []
    two = [{"id": "a"}, {"id": "b"}]
    assert make(definition, user_group_id="g", members=two).present()[0] is True
    assert api.writes()[-1][3] == two
    api.singletons[path] = [{"id": "b", "email": "b@example.com"}, {"id": "a"}]
    assert make(definition, user_group_id="g", members=two).present()[0] is False
    assert make(definition, user_group_id="g").absent()[0] is True
    assert api.writes()[-1][3] == []
    api.singletons[path] = []
    assert make(definition, user_group_id="g").absent()[0] is False


def test_an_object_the_api_marks_as_deleted_does_not_exist(api, make):
    definition = dict(LIST, dead={"status": ["revoked"]})
    api.add("/accounts/%s/gateway/lists" % ACCOUNT, name="blocked", status="revoked")
    assert make(definition, name="blocked").absent()[0] is False


def test_an_object_with_a_deletion_date_does_not_exist(api, make):
    api.add(LISTS, name="blocked", type="IP", deleted_at="2026-12-01T00:00:00Z")
    kept = api.add(LISTS, name="blocked", type="IP", deleted_at=None)
    changed, _before, after = make(dict(LIST, dead={"deleted_at": ["*"]}), name="blocked", type="IP").present()
    assert (changed, after["id"]) == (False, kept["id"])


def test_a_setting_that_is_off_is_created_again(api, make):
    path = "/zones/%s/hold" % ZONE
    definition = {
        "name": "zone_hold",
        "fields": {"include_subdomains": {}},
        "create": ["POST", "/zones/{zone_id}/hold"],
        "read": ["GET", "/zones/{zone_id}/hold"],
        "update": ["PATCH", "/zones/{zone_id}/hold"],
        "gone": {"hold": [False]},
    }
    api.singletons[path] = {"hold": False, "include_subdomains": False}
    assert make(definition, zone_id=ZONE, include_subdomains=False).present()[0] is True
    assert api.writes()[0][0] == "POST"


def test_a_partial_put_only_sends_what_changed(api, make):
    path = "/zones/%s/bot_management" % ZONE
    call = "/zones/{zone_id}/bot_management"
    definition = {
        "name": "bot_management",
        "fields": {"fight_mode": {}, "ai_training": {}},
        "create": ["PUT", call],
        "read": ["GET", call],
        "update": ["PUT", call],
        "partial": True,
    }
    api.singletons[path] = {"fight_mode": False, "ai_training": "disabled"}
    make(definition, zone_id=ZONE, fight_mode=True).present()
    assert api.writes()[0][3] == {"fight_mode": True}


def test_the_id_is_returned_even_when_the_reply_to_an_update_leaves_it_out(api, make):
    made = api.add(LISTS, name="blocked", type="IP", description="old")
    api.hide = ()
    reply = api.reply

    def without_id(result, *args, **kwargs):
        last = api.requests[-1][0]
        if last in ("PUT", "PATCH"):
            result = dict((k, v) for k, v in result.items() if k != "id")
        return reply(result, *args, **kwargs)

    api.reply = without_id
    changed, _before, after = make(LIST, name="blocked", type="IP", description="new").present()
    assert (changed, after["id"], after["description"]) == (True, made["id"], "new")


def slow(api, answers):
    """Make the list show these objects, one answer for each request, and then the last one for good."""
    page = api.page

    def late(items, query):
        return page(answers.pop(0) if len(answers) > 1 else answers[0], query)

    api.page = late


def test_a_deleted_object_that_is_still_listed_does_not_exist(api, make):
    ghost = {"id": "f" * 32, "name": "blocked", "type": "IP"}
    slow(api, [[ghost]])
    assert make(LIST, name="blocked", type="IP").absent() == (False, None, None)
    assert make(LIST, name="blocked", type="IP").present()[0] is True


def test_a_new_object_is_waited_for_when_the_list_is_slow(api, make):
    slow(api, [[], [], [{"id": "%032x" % 1, "name": "blocked"}]])
    made = make(dict(LIST, slow_list=True), name="blocked", type="IP")
    assert made.present()[0] is True
    assert made.warnings == []


def test_giving_up_on_a_slow_list_warns(api, make):
    slow(api, [[]])
    made = make(dict(LIST, slow_list=True), name="blocked", type="IP")
    assert made.present()[0] is True
    assert "Wait a minute" in made.warnings[0]


DATABASE = {
    "name": "database",
    "fields": {
        "name": {},
        "origin": {"fields": {"host": {}, "password": {"secret": True, "needed": True}}},
    },
    "create": ["POST", "/accounts/{account_id}/databases"],
    "read": ["GET", "/accounts/{account_id}/databases/{id}"],
    "update": ["PUT", "/accounts/{account_id}/databases/{id}"],
    "list": "/accounts/{account_id}/databases",
    "match": ["name"],
}


def test_a_needed_secret_is_only_asked_for_when_something_is_sent(api, make):
    path = "/accounts/%s/databases" % ACCOUNT
    api.hide = ()
    api.store[path] = {}
    with pytest.raises(ResourceError, match="To create this database, set origin.password too"):
        make(DATABASE, name="orders", origin={"host": "one"}).present()
    api.add(path, name="orders", origin={"host": "one"})
    assert make(DATABASE, name="orders", origin={"host": "one"}).present()[0] is False
    with pytest.raises(ResourceError, match="To change this database, set origin.password too"):
        make(DATABASE, name="orders", origin={"host": "two"}).present()
    assert make(DATABASE, name="orders", origin={"host": "two", "password": "p"}).present()[0] is True
    assert [r[0] for r in api.writes()] == ["PUT"]


# Secrets that Cloudflare makes, and secrets under names the user chooses


def test_a_secret_that_cloudflare_makes_never_reaches_the_diff(api, make):
    api.computed = {"client_secret": "made-by-cloudflare", "rtmps": {"streamKey": "live-key", "url": "rtmps://x"}}
    definition = dict(LIST, sensitive=["client_secret", "rtmps.stream_key"])
    resource = make(definition, name="blocked", type="IP")
    changed, before, after = resource.present()
    result = present_result(resource, changed, before, after)
    assert "made-by-cloudflare" not in str(result["diff"]) and "live-key" not in str(result["diff"])
    assert result["diff"]["after"]["rtmps"] == {"streamKey": "VALUE_HIDDEN", "url": "rtmps://x"}
    assert result["resource"]["client_secret"] == "made-by-cloudflare"  # a caller needs it once


def test_sensitive_paths_reach_into_lists_and_wrappers():
    body = {"tunnel": {"bgp": {"md5_key": "k"}}, "keys": [{"pem": "p", "id": 1}], "pem": ""}
    hidden = secret_free({}, body, ["tunnel.bgp.md5_key", "keys.pem", "pem"])
    assert hidden == {
        "tunnel": {"bgp": {"md5_key": "VALUE_HIDDEN"}},
        "keys": [{"pem": "VALUE_HIDDEN", "id": 1}],
        "pem": "",
    }


def test_a_private_option_is_hidden_in_the_diff():
    tree = {"url": {"private": True}, "headers": {"private": True}, "name": {}}
    shown = secret_free(tree, {"url": "https://hooks.example.com/T0/B0/x", "headers": {"a": "b"}, "name": "n"})
    assert shown == {"url": "VALUE_HIDDEN", "headers": "VALUE_HIDDEN", "name": "n"}


def test_secrets_under_names_the_user_chooses_are_found():
    params = {
        "deployment_configs": {
            "production": {
                "env_vars": {"API_KEY": {"type": "secret_text", "secret": "s3cret"}, "MODE": {"value": "x"}}
            },
            "preview": None,
        }
    }
    paths = ["deployment_configs.production.env_vars.*.secret", "deployment_configs.preview.env_vars.*.secret"]
    assert masked_values(paths, params) == {"s3cret"}
    assert masked_values(None, params) == set()


def test_a_value_that_cloudflare_leaves_out_identifies_nothing(api, make):
    # The list doesn't return the name, so the only object there must not be taken for ours.
    definition = dict(LIST, fields=dict(LIST["fields"], name={"hidden": True}))
    api.add(LISTS, id="theirs", type="IP")
    assert make(definition, name="mine", type="IP", state="absent").absent()[0] is False
    assert "theirs" in api.store[LISTS]


def test_recreating_finds_a_missing_option_before_it_deletes(api, make):
    # The object is found by its ID, and nothing says what a required option should be.
    definition = dict(LIST, required=["name", "type", "purpose"], fields=dict(LIST["fields"], purpose={}))
    api.add(LISTS, id="l1", name="blocked", type="IP")
    with pytest.raises(ResourceError, match="creating it needs: purpose"):
        make(definition, id="l1", type="DOMAIN", recreate=True).present()
    assert "l1" in api.store[LISTS] and api.writes() == []


def test_recreating_keeps_what_the_user_left_out(api, make):
    api.add(LISTS, id="l1", name="blocked", type="IP", description="Ours")
    assert make(LIST, id="l1", type="DOMAIN", recreate=True).present()[0] is True
    (new,) = api.store[LISTS].values()
    assert (new["name"], new["type"], new["description"]) == ("blocked", "DOMAIN", "Ours")


def test_a_failure_after_the_delete_says_that_the_old_object_is_gone(api, make):
    api.add(LISTS, id="l1", name="blocked", type="IP")
    api.failures = [None, None, None, error(400, 2009, "invalid type")]
    with pytest.raises(CloudflareError) as caught:
        make(LIST, name="blocked", type="DOMAIN", recreate=True).present()
    assert "The old zero trust list has already been deleted" in caught.value.message
    assert "invalid type" in caught.value.message


def test_a_list_that_repeats_an_object_shows_it_once(api, make):
    api.add(LISTS, id="l1", name="blocked", type="IP")
    api.store[LISTS]["again"] = dict(api.store[LISTS]["l1"])
    assert [item["id"] for item in make(LIST).all()] == ["l1"]


def test_matching_on_something_that_cannot_be_compared_matches_nothing(api, make):
    api.add(LISTS, id="theirs", name="blocked", type="IP")
    with pytest.raises(ResourceError, match="can't find a zero trust list by colour"):
        make(dict(LIST, match=["colour"]), colour="red", state="absent").absent()
    assert "theirs" in api.store[LISTS]


def test_a_patch_asks_for_a_secret_inside_the_part_it_sends(api, make):
    tree = {"name": {}, "login": {"fields": {"user": {}, "password": {"secret": True, "needed": True}}}, "note": {}}
    definition = dict(LIST, fields=tree, required=["name"], immutable=[], update=["PATCH", LIST["update"][1]])
    api.add(LISTS, id="l1", name="db", login={"user": "a"}, note="x")
    with pytest.raises(ResourceError, match="set login.password too"):
        make(definition, name="db", login={"user": "b"}).present()
    assert make(definition, name="db", note="y").present()[0] is True  # login isn't sent, so nothing is needed
    assert make(definition, name="db", login={"user": "b", "password": "p"}).present()[0] is True


def test_a_zone_name_in_capitals_is_the_same_zone(api, make):
    api.add("/zones", id="b" * 32, name="example.com")
    resource = make(LIST, zone_id="Example.COM")
    resource.resolve_scopes()
    assert resource.params["zone_id"] == "b" * 32
