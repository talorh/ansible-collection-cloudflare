from __future__ import annotations

import pytest

from ansible_collections.talorh.cloudflare.plugins.module_utils.fields import (
    differences,
    from_wire,
    merge,
    same,
    to_wire,
    unknown_secrets,
    writable,
)

TREE = {
    "name": {},
    "key_id": {"wire": "keyId"},
    "token": {"secret": True},
    "password": {"hidden": True},
    "settings": {"fields": {"min_tls": {"wire": "minTLS"}, "http2": {}, "secret_key": {"secret": True}}},
    "rules": {"fields": {"match_on": {"wire": "matchOn"}, "action": {}}},
    "tags": {"unordered": True},
    "envs": {"map": True, "fields": {"api_url": {"wire": "apiUrl"}}},
}


def test_options_and_api_names_convert_both_ways():
    options = {
        "key_id": "a",
        "settings": {"min_tls": "1.2"},
        "rules": [{"match_on": "x"}],
        "envs": {"my_env": {"api_url": "u"}},
    }
    wire = {
        "keyId": "a",
        "settings": {"minTLS": "1.2"},
        "rules": [{"matchOn": "x"}],
        "envs": {"my_env": {"apiUrl": "u"}},
    }
    assert to_wire(TREE, options) == wire
    assert from_wire(TREE, wire) == options


def test_whole_numbers_are_sent_without_a_decimal_point():
    assert repr(to_wire({"ttl": {}, "steering": {}}, {"ttl": 60.0, "steering": {"weight": 1.0, "rate": 0.5}})) == repr(
        {"ttl": 60, "steering": {"weight": 1, "rate": 0.5}}
    )


def test_options_left_out_are_not_sent():
    assert to_wire(TREE, {"name": "a", "tags": None, "settings": {"http2": None}, "state": "present"}) == {
        "name": "a",
        "settings": {},
    }


@pytest.mark.parametrize(
    "field, desired, current, expected",
    [
        ({}, "a", "a", True),
        ({}, "a", "b", False),
        ({}, 1, 1.0, True),
        ({}, 300, "300", True),
        ({}, 1, 2, False),
        ({}, True, "true", True),
        ({}, True, False, False),
        ({}, 1, True, False),
        ({}, "", None, True),
        ({}, False, None, True),
        ({}, [], None, True),
        ({}, 0, None, False),
        ({}, True, None, False),
        ({}, "x", None, False),
        ({}, "GET", "get", False),
        ({"nocase": True}, "GET", "get", True),
        ({"lower": True}, "oc", "OC", True),
        ({"lower": True}, "oc", "WNAM", False),
        ({}, "2026-01-01T00:00:00Z", "2026-01-01T00:00:00.000000Z", True),
        ({}, "2026-01-01T10:00:00+10:00", "2026-01-01T00:00:00Z", True),
        ({}, "2026-01-01T00:00:00Z", "2026-01-02T00:00:00Z", False),
        ({}, ["a", "b"], ["b", "a"], False),
        ({"unordered": True}, ["a", "b"], ["b", "a"], True),
        ({"unordered": True}, ["a", "a"], ["a", "b"], False),
        ({}, ["a"], ["a", "b"], False),
        ({}, {"a": 1}, {"a": 1, "b": 2}, True),
        ({"map": True}, {"a": 1}, {"a": 1, "b": 2}, False),
        ({}, {"a": 1}, "text", False),
        ({"secret": True}, "s", None, True),
        ({"secret": True}, "s", "********", True),
        ({"secret": True}, "s", "other", False),
        ({"txt": True}, "v=spf1 -all", '"v=spf1 -all"', True),
        ({"txt": True}, "abcdef", '"abc" "def"', True),
        ({"txt": True}, "v=spf1 -all", '"v=spf1 ~all"', False),
        ({}, "a", '"a"', False),
        ({"accepts": {"active": ["pending"]}}, "active", "pending", True),
        ({"accepts": {"active": ["pending"]}}, "disabled", "pending", False),
        ({}, "-----BEGIN X-----\nab\n-----END X-----", "-----BEGIN X-----\nab\n-----END X-----\n", True),
        ({}, "2001:db8::77", "2001:0db8:0000:0000:0000:0000:0000:0077", True),
        ({}, "192.0.2.1/32", "192.0.2.1", True),
        ({}, "192.0.2.1", "192.0.2.2", False),
        ({}, "192.0.2.1/30", "192.0.2.2/30", False),
        ({}, "1.2", "1.20", False),
        ({"duration": True}, "5m", "5m0s", True),
        ({"duration": True}, "24h", "24h0m0s", True),
        ({"duration": True}, "90m", "1h30m", True),
        ({"duration": True}, "5m", "50m", False),
        ({}, "60m", "1h", False),
        ({"pick": "id"}, ["a", "b"], [{"id": "a", "name": "A"}, {"id": "b"}], True),
        ({"pick": "id"}, ["a"], [{"id": "b"}], False),
        ({"pick": "id"}, "a", {"id": "a"}, True),
        ({"hidden": True}, "s", None, True),
        ({"hidden": True}, "s", "other", False),
    ],
)
def test_same(field, desired, current, expected):
    assert same(field, desired, current) is expected


def test_nested_lists_of_objects_ignore_fields_cloudflare_adds():
    desired = {"rules": [{"matchOn": "x", "action": "block"}]}
    current = {"rules": [{"id": "1", "matchOn": "x", "action": "block", "version": 3}]}
    assert differences(TREE, desired, current) == []
    current["rules"][0]["action"] = "log"
    assert differences(TREE, desired, current) == ["rules"]


def test_secrets_the_api_hides_are_listed():
    desired = {"name": "a", "token": "t", "password": "p", "settings": {"secret_key": "k"}}
    current = {"name": "a", "token": "****", "settings": {"minTLS": "1.2"}}
    assert unknown_secrets(TREE, desired, current) == ["token", "password", "settings"]
    assert differences(TREE, desired, current) == []


def test_secrets_inside_lists_and_maps_are_found_but_quiet_ones_are_not():
    tree = {
        "bindings": {"unordered": True, "fields": {"name": {}, "text": {"hidden": True}}},
        "variables": {"map": True, "fields": {"value": {"secret": True}}},
        "ssl": {"quiet": True, "fields": {"key": {"secret": True}}},
    }
    desired = {
        "bindings": [{"name": "A", "text": "x"}],
        "variables": {"B": {"value": "y"}},
        "ssl": {"key": "z"},
    }
    hidden = {"bindings": [{"name": "A"}], "variables": {"B": {"value": ""}}, "ssl": {}}
    assert unknown_secrets(tree, desired, hidden) == ["bindings", "variables"]
    shown = {"bindings": [{"name": "A", "text": "x"}], "variables": {"B": {"value": "y"}}}
    assert unknown_secrets(tree, desired, shown) == []


def test_an_empty_value_the_api_returns_is_a_real_value():
    assert same({"hidden": True}, "x", "") is False
    assert same({"hidden": True}, "x", None) is True
    assert same({"secret": True}, "x", "") is True


def test_only_fields_that_can_be_sent_back_are_kept():
    current = {"id": "1", "created_on": "x", "name": "a", "token": "****", "settings": {"minTLS": "1.2", "x": 1}}
    assert writable(TREE, current) == {"name": "a", "settings": {"minTLS": "1.2"}}


def test_merging_keeps_nested_settings_the_user_left_out():
    current = {"settings": {"minTLS": "1.2", "http2": True}, "tags": ["a", "b"]}
    assert merge(TREE, current, {"settings": {"http2": False}, "tags": ["c"]}) == {
        "settings": {"minTLS": "1.2", "http2": False},
        "tags": ["c"],
    }


def test_merging_replaces_a_map_whole_so_keys_can_be_removed():
    assert merge(TREE, {"envs": {"a": {}, "b": {}}}, {"envs": {"a": {}}}) == {"envs": {"a": {}}}


RULE = {
    "fields": {
        "action": {},
        "enabled": {"default": True},
        "ref": {"kept": True},
        "ratelimit": {"fields": {"period": {}}},
    }
}


@pytest.mark.parametrize(
    "current, expected",
    [
        ({"action": "block", "enabled": True, "ref": "abc", "version": "3"}, True),
        ({"action": "block", "enabled": True, "ratelimit": {}}, True),
        ({"action": "block", "enabled": True, "ratelimit": {"period": 60}}, False),
        ({"action": "block", "enabled": False}, False),
    ],
)
def test_an_option_removed_from_a_list_item_is_a_change(current, expected):
    desired = to_wire({"rules": RULE}, {"rules": [{"action": "block"}]})
    assert desired == {"rules": [{"action": "block", "enabled": True}]}
    assert (differences({"rules": RULE}, desired, {"rules": [current]}) == []) is expected


def test_an_option_left_out_of_a_dictionary_is_left_alone():
    assert (
        differences({"rule": RULE}, {"rule": {"action": "block"}}, {"rule": {"action": "block", "enabled": False}})
        == []
    )


TRANSFORMS = {"headers": {"by": "id", "fields": {"id": {}, "enabled": {}}}}


def test_items_with_a_key_are_compared_one_by_one_and_others_are_left_alone():
    current = {"headers": [{"id": "a", "enabled": False}, {"id": "b", "enabled": True, "has_conflict": False}]}
    assert differences(TRANSFORMS, {"headers": [{"id": "b", "enabled": True}]}, current) == []
    desired = {"headers": [{"id": "a", "enabled": True}, {"id": "c", "enabled": True}]}
    assert differences(TRANSFORMS, desired, current) == ["headers"]
    assert [i["id"] for i in merge(TRANSFORMS, current, desired)["headers"]] == ["a", "b", "c"]
    assert merge(TRANSFORMS, current, desired)["headers"][0]["enabled"] is True


def test_a_key_removed_from_free_form_json_counts_only_where_the_value_is_replaced():
    tree = {"plain": {}, "whole": {"replace": True}, "own": {"map": True}, "items": {}}
    current = {n: {"a": {"b": 1, "c": 2}} for n in ("plain", "whole", "own")}
    current["items"] = [{"a": {"b": 1, "c": 2}}]
    desired = {n: {"a": {"b": 1}} for n in ("plain", "whole", "own")}
    desired["items"] = [{"a": {"b": 1}}]
    assert differences(tree, desired, current) == ["whole", "own", "items"]


def test_a_value_the_api_returns_in_upper_case_becomes_the_option_the_module_takes():
    assert from_wire({"location": {"lower": True}}, {"location": "OC"}) == {"location": "oc"}
    assert from_wire({"location": {"lower": True}}, {"location": None}) == {"location": None}


@pytest.mark.parametrize(
    "given, returned, equal",
    [
        ('v=x; n="hi"', '"v=x; n=\\"hi\\""', True),
        ("v=spf1 -all", '"v=spf1 -all"', True),
        ('"part one" "part two"', '"part one part two"', False),
        ('"part one " "part two"', "part one part two", True),
        ('v=x; n="hi"', '"v=x; n=\\"ho\\""', False),
    ],
)
def test_text_records_are_compared_without_their_quotes(given, returned, equal):
    assert same({"txt": True}, given, returned) is equal
