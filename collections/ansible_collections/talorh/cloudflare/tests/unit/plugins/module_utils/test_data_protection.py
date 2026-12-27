# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import json

import pytest

from ansible_collections.talorh.cloudflare.plugins.module_utils import data_protection
from ansible_collections.talorh.cloudflare.plugins.module_utils.client import CloudflareClient
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import ResourceError, secret_free
from ansible_collections.talorh.cloudflare.plugins.modules import (
    zero_trust_casb_integration,
    zero_trust_dlp_predefined_entry,
    zero_trust_dlp_predefined_profile,
    zero_trust_risk_behavior,
)
from ansible_collections.talorh.cloudflare.tests.unit.plugins.module_utils.fake_api import BASE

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


CARD = {"id": "e1", "name": "Credit Card Number", "type": "predefined", "enabled": False}
ENTRIES = {
    ("GET", "/dlp/entries"): [CARD, {"id": "e2", "name": "Twice"}, {"id": "e3", "name": "Twice"}],
    ("GET", "/dlp/entries/e1"): CARD,
    ("PUT", "/dlp/entries/predefined/e1"): dict(CARD, enabled=True),
}


def test_a_detection_is_found_by_its_name():
    made, sent = make(
        data_protection.BuiltIn, zero_trust_dlp_predefined_entry, ENTRIES, name="Credit Card Number", enabled=True
    )
    assert made.present()[0] is True
    assert sent == [("PUT", "/dlp/entries/predefined/e1", {"enabled": True})]


def test_a_detection_that_is_already_right_is_left_alone():
    made, sent = make(data_protection.BuiltIn, zero_trust_dlp_predefined_entry, ENTRIES, entry_id="e1", enabled=False)
    assert (made.present()[0], sent) == (False, [])


@pytest.mark.parametrize(
    "name, message", [("Nothing", "There is no"), ("Twice", "2 of them"), (None, "Set name or entry_id")]
)
def test_a_detection_that_is_not_clear_is_an_error(name, message):
    with pytest.raises(ResourceError, match=message):
        make(data_protection.BuiltIn, zero_trust_dlp_predefined_entry, ENTRIES, name=name, enabled=True)


PROFILE = {
    "id": "p1",
    "name": "Financial Information",
    "enabled_entries": ["e1"],
    "entries": [CARD, {"id": "e4", "name": "IBAN"}],
    "confidence_threshold": None,
    "allowed_match_count": 0,
}
PROFILES = {
    ("GET", "/dlp/profiles"): [PROFILE],
    ("GET", "/dlp/profiles/predefined/p1/config"): PROFILE,
    ("PUT", "/dlp/profiles/predefined/p1/config"): PROFILE,
}


def profile(**params):
    return make(
        data_protection.PredefinedProfile,
        zero_trust_dlp_predefined_profile,
        PROFILES,
        name="Financial Information",
        **params,
    )


def test_detections_in_a_profile_can_be_names_or_ids():
    made, sent = profile(enabled_entries=["Credit Card Number"], confidence_threshold="low")
    assert (made.present()[0], sent) == (False, [])
    made, sent = profile(enabled_entries=["e1", "IBAN"])
    assert made.present()[0] is True
    assert sent[0][2]["enabled_entries"] == ["e1", "e4"]


def test_a_detection_the_profile_does_not_have_is_an_error():
    made, _sent = profile(enabled_entries=["Passport"])
    with pytest.raises(ResourceError, match="no detection called Passport.*Credit Card Number, IBAN"):
        made.present()


BEHAVIORS = {
    "behaviors": {
        "imp_travel": {"name": "Impossible travel", "enabled": False, "risk_level": "low", "points": 20},
        "high_dlp": {"name": "DLP", "enabled": True, "risk_level": "high", "points": 85},
    }
}


def risk(**behaviors):
    replies = {("GET", "/zt_risk_scoring/behaviors"): BEHAVIORS, ("PUT", "/zt_risk_scoring/behaviors"): BEHAVIORS}
    return make(data_protection.RiskBehaviors, zero_trust_risk_behavior, replies, behaviors=behaviors)


def test_only_the_given_risk_behaviors_are_sent():
    made, sent = risk(imp_travel={"enabled": True, "risk_level": "high"})
    assert made.present()[0] is True
    assert sent[0][2] == {"behaviors": {"imp_travel": {"enabled": True, "risk_level": "high"}}}


def test_a_risk_behavior_that_is_already_right_is_left_alone():
    made, sent = risk(high_dlp={"enabled": True})
    assert (made.present()[0], sent) == (False, [])


def test_an_unknown_risk_behavior_is_an_error():
    made, _sent = risk(imp_travle={"enabled": True})
    with pytest.raises(ResourceError, match="no risk behaviour called imp_travle"):
        made.present()


ROLE = {"aws_iam_role": {"role_arn": "arn:aws:iam::123456789012:role/CASB", "external_id": "x1"}}
OPENAI = {"chatgpt_standard_api_key": {"admin_api_key": "secret", "organization_id": "o1", "project_id": None}}
AWS = {"id": "i1", "name": "AWS", "is_paused": False, "dlp_profiles": [], "use_cases": [{"id": "casb"}]}


def integration(there=(), check_mode=False, made=None, **params):
    replies = {("GET", "/one/integrations"): list(there), ("POST", "/one/integrations"): made or AWS}
    for one in there:
        replies[("GET", "/one/integrations/" + one["id"])] = one
        replies[("PATCH", "/one/integrations/" + one["id"])] = one
    replies[("POST", "/one/integrations/i1/pause")] = dict(AWS, is_paused=True)
    return make(data_protection.CasbIntegration, zero_trust_casb_integration, replies, check_mode, **params)


def test_an_integration_is_sent_with_its_service_and_credentials():
    made, sent = integration(name="AWS", use_cases=["casb"], aws=ROLE, paused=False)
    assert made.present()[0] is True
    body = dict(name="AWS", use_cases=["casb"], application="AWS", auth_method="aws_iam_role")
    assert sent == [("POST", "/one/integrations", dict(body, credentials=ROLE["aws_iam_role"]))]


def test_an_integration_can_be_created_paused():
    made, sent = integration(name="AWS", use_cases=["casb"], aws=ROLE, paused=True)
    assert made.present()[2]["is_paused"] is True
    assert sent[1][:2] == ("POST", "/one/integrations/i1/pause")


def test_an_integration_that_is_already_right_is_left_alone():
    made, sent = integration([AWS], name="AWS", use_cases=["casb"], aws=ROLE, paused=False)
    assert (made.present()[0], sent) == (False, [])


def test_only_pausing_an_integration_sends_no_update():
    made, sent = integration([AWS], name="AWS", paused=True)
    assert made.present()[0] is True
    assert [call[:2] for call in sent] == [("POST", "/one/integrations/i1/pause")]


def test_new_credentials_are_sent_when_asked_for():
    made, sent = integration([AWS], name="AWS", openai=OPENAI, update_secrets="always")
    assert made.present()[0] is True
    credentials = {"admin_api_key": "secret", "organization_id": "o1"}
    assert sent == [("PATCH", "/one/integrations/i1", {"credentials": credentials})]


def test_a_preview_of_an_integration_hides_its_secrets():
    made, sent = integration(check_mode=True, name="OpenAI", use_cases=["casb"], openai=OPENAI)
    after = made.present()[2]
    assert sent == []
    assert "secret" not in json.dumps(secret_free(made.fields, after)).replace("VALUE_HIDDEN", "")


def test_an_integration_needs_exactly_one_service():
    with pytest.raises(ResourceError, match="not 2: aws.aws_iam_role, openai.chatgpt_standard_api_key"):
        integration(name="Both", aws=ROLE, openai=OPENAI)
    made, _sent = integration(name="None", use_cases=["casb"])
    with pytest.raises(ResourceError, match="doesn't exist yet. Set anthropic or aws"):
        made.present()
