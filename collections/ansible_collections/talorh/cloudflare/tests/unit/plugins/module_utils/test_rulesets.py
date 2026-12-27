# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import pytest

from ansible_collections.talorh.cloudflare.plugins.module_utils.client import CloudflareClient
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import ResourceError
from ansible_collections.talorh.cloudflare.plugins.module_utils.rulesets import Ruleset
from ansible_collections.talorh.cloudflare.tests.unit.plugins.module_utils.fake_api import BASE, FakeApi

ZONE = "b" * 32
PATH = "/zones/%s/rulesets" % ZONE
DEFINITION = {
    "name": "ruleset",
    "fields": {
        "name": {},
        "kind": {},
        "phase": {},
        "rules": {
            "fields": {
                "action": {},
                "expression": {},
                "description": {},
                "enabled": {"default": True},
                "ref": {"kept": True},
                "action_parameters": {},
            }
        },
    },
    "create": ["POST", "/{scope}/rulesets"],
    "read": ["GET", "/{scope}/rulesets/{id}"],
    "update": ["PUT", "/{scope}/rulesets/{id}"],
    "delete": ["DELETE", "/{scope}/rulesets/{id}"],
    "list": "/{scope}/rulesets",
    "match": ["name"],
    "immutable": ["name", "kind", "phase"],
}
PHASE = "http_request_firewall_custom"


@pytest.fixture
def api():
    fake = FakeApi()
    fake.store[PATH] = {}
    return fake


@pytest.fixture
def make(api):
    client = CloudflareClient(api_token="test", base_url=BASE, opener=api, sleep=lambda s: None)

    def build(check_mode=False, **params):
        made = Ruleset(client, DEFINITION, dict(dict(phase=PHASE, zone_id=ZONE), **params), check_mode)
        made.prepare()
        return made

    return build


def rule(expression="true", **values):
    return dict({"action": "block", "expression": expression}, **values)


def existing(api, *rules):
    rules = [dict({"enabled": True, "ref": r["id"], "version": "1"}, **r) for r in rules]
    return api.add(PATH, name="zone default", kind="zone", phase=PHASE, rules=rules)


def test_a_zone_ruleset_needs_only_its_phase_and_rules(api, make):
    make(rules=[rule()]).present()
    body = api.writes()[0][3]
    assert (body["name"], body["kind"], body["phase"]) == ("default", "zone", PHASE)
    assert body["rules"] == [rule(enabled=True)]


def test_a_zone_ruleset_is_found_by_phase_whatever_it_is_called(api, make):
    existing(api, rule(id="r1"))
    assert make(name="my rules", rules=[rule()]).present()[0] is False


def test_changed_rules_keep_their_ids(api, make):
    existing(api, rule("a", id="r1", description="A"), rule("b", id="r2"), rule("c", id="r3", ref="see"))
    make(rules=[rule("c2", ref="see"), rule("b"), rule("a2", description="A"), rule("new")]).present()
    assert [r.get("id") for r in api.writes()[0][3]["rules"]] == ["r3", "r2", "r1", None]


def test_reordering_rules_is_a_change(api, make):
    existing(api, rule("a", id="r1"), rule("b", id="r2"))
    assert make(rules=[rule("b"), rule("a")]).present()[0] is True


def test_rules_are_kept_when_only_other_options_are_given(api, make):
    existing(api, rule("a", id="r1"))
    assert make().present()[0] is False


def test_other_rules_can_be_kept(api, make):
    existing(api, rule("a", id="r1", ref="one"), rule("b", id="r2", ref="two"))
    make(rules=[rule("b2", ref="two"), rule("c", ref="three")], keep_other_rules=True).present()
    sent = api.writes()[0][3]["rules"]
    assert [(r.get("id"), r["ref"], r["expression"]) for r in sent] == [
        ("r1", "one", "a"),
        ("r2", "two", "b2"),
        (None, "three", "c"),
    ]


def test_only_the_named_rules_are_removed_when_others_are_kept(api, make):
    existing(api, rule("a", id="r1", ref="one"), rule("b", id="r2", ref="two"))
    options = dict(rules=[rule("b", ref="two")], keep_other_rules=True)
    assert make(**options).absent()[0] is True
    assert [r["ref"] for r in api.writes()[0][3]["rules"]] == ["one"]
    assert make(rules=[rule("z", ref="gone")], keep_other_rules=True).absent()[0] is False


def test_keeping_other_rules_needs_refs(make):
    with pytest.raises(ResourceError, match="every rule needs a ref"):
        make(rules=[rule()], keep_other_rules=True)


def test_check_mode_sends_nothing_unless_asked_to_validate(api, make):
    assert make(check_mode=True, rules=[rule()]).present()[0] is True
    assert api.writes() == []
    make(check_mode=True, rules=[rule()], validate_rules=True).present()
    assert [w[2] for w in api.writes()] == [{"dry_run": "true"}]


def test_a_custom_ruleset_is_found_by_name(api, make):
    api.add(PATH, name="other", kind="custom", phase=PHASE)
    assert make(kind="custom", name="mine", rules=[]).present()[0] is True
    with pytest.raises(ResourceError, match="name"):
        make(kind="custom").present()


def test_query_strings_in_cache_keys_are_returned_the_way_they_are_sent(make):
    def body(include):
        key = {"custom_key": {"query_string": {"include": include}}}
        return {"rules": [{"action_parameters": {"cache_key": key}}]}

    assert make().tidy(body(["a", "b"])) == body({"list": ["a", "b"]})
    assert make().tidy(body("*")) == body({"all": True})
