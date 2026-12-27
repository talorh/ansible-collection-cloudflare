# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import json

import pytest

from ansible_collections.talorh.cloudflare.plugins.module_utils import access
from ansible_collections.talorh.cloudflare.plugins.module_utils.client import CloudflareClient, CloudflareError
from ansible_collections.talorh.cloudflare.plugins.modules import (
    zero_trust_access_ai_controls_mcp_portal,
    zero_trust_access_application,
    zero_trust_access_mtls_certificate,
    zero_trust_access_mtls_hostname_settings,
    zero_trust_access_service_token,
)
from ansible_collections.talorh.cloudflare.tests.unit.plugins.module_utils.fake_api import BASE, error

ACCESS = "/accounts/" + "a" * 32 + "/access"


def make(kind, module, answer, check_mode=False, **params):
    """Return the resource and the list of (method, path, body) it sends. A dict of replies also works as the answer."""
    sent = []

    def opener(method, url, headers, body):
        path = url[len(BASE + ACCESS) :].split("?")[0]
        body = json.loads(body) if body else None
        if method != "GET":
            sent.append((method, path, body))
        reply = answer.get((method, path)) if isinstance(answer, dict) else answer(method, path, body)
        if isinstance(reply, tuple):
            return reply
        return 200, {}, json.dumps({"success": True, "result": reply}).encode()

    client = CloudflareClient(api_token="t", base_url=BASE, opener=opener, sleep=lambda s: None)
    made = kind(client, module.DEFINITION, dict(dict(account_id="a" * 32, state="present"), **params), check_mode)
    made.prepare()
    return made, sent


REUSABLE = {"id": "p1", "reusable": True, "precedence": 1, "name": "Staff", "decision": "allow", "include": []}
OWN = {"id": "p2", "precedence": 2, "name": "Own", "decision": "allow", "include": [{"everyone": {}}]}
APP = {
    "id": "app1",
    "name": "Intranet",
    "type": "self_hosted",
    "domain": "old.example.com",
    "self_hosted_domains": ["old.example.com"],
    "destinations": [{"type": "public", "uri": "old.example.com"}],
    "policies": [REUSABLE, OWN],
}


def application(check_mode=False, **params):
    replies = {("GET", "/apps"): [APP], ("GET", "/apps/app1"): APP, ("PUT", "/apps/app1"): APP}
    return make(
        access.Application,
        zero_trust_access_application,
        replies,
        check_mode,
        name="Intranet",
        type="self_hosted",
        **params,
    )


def test_a_reusable_policy_is_compared_by_its_id():
    own = {"name": "Own", "decision": "allow", "include": [{"everyone": {}}]}
    made, sent = application(policies=[{"id": "p1"}, own])
    assert made.present()[0] is False
    assert sent == []
    assert application(policies=[{"id": "p9"}, own])[0].present()[0] is True


def test_the_order_of_policies_counts():
    assert application(policies=[{"id": "p1"}])[0].present()[0] is True


def test_a_new_domain_does_not_send_the_old_address_back():
    made, sent = application(domain="new.example.com")
    assert made.present()[0] is True
    body = sent[0][2]
    assert body["domain"] == "new.example.com"
    assert "destinations" not in body
    assert "self_hosted_domains" not in body


def test_policies_that_are_left_out_are_sent_back_as_they_are():
    made, sent = application(session_duration="8h")
    made.present()
    body = sent[0][2]
    assert body["destinations"] == APP["destinations"]
    assert body["policies"][0] == {"id": "p1", "precedence": 1}
    assert (body["policies"][1]["id"], body["policies"][1]["name"]) == ("p2", "Own")


def test_a_certificate_lets_go_of_its_hostnames_before_it_is_deleted():
    certificate = {"id": "c1", "name": "CA", "associated_hostnames": ["a.example.com"]}
    refusals = [error(409, 12132, "certificate is in use"), error(409, 12132, "certificate is in use")]

    def answer(method, path, body):
        if method == "DELETE":
            return refusals.pop() if refusals else {"id": "c1"}
        return [certificate] if path == "/certificates" else certificate

    made, sent = make(access.MtlsCertificate, zero_trust_access_mtls_certificate, answer, name="CA", state="absent")
    assert made.absent()[0] is True
    assert sent[0] == ("PUT", "/certificates/c1", {"name": "CA", "associated_hostnames": []})
    assert [s[0] for s in sent] == ["PUT", "DELETE", "DELETE", "DELETE"]


def test_a_certificate_that_stays_in_use_is_reported():
    def answer(method, path, body):
        if method == "DELETE":
            return error(409, 12132, "certificate is in use")
        return [{"id": "c1", "name": "CA"}] if path == "/certificates" else {"id": "c1", "name": "CA"}

    made, sent = make(access.MtlsCertificate, zero_trust_access_mtls_certificate, answer, name="CA", state="absent")
    with pytest.raises(CloudflareError, match="in use"):
        made.absent()
    assert len(sent) == access.DELETE_TRIES


def test_hostname_settings_come_back_as_a_bare_list():
    now = [{"hostname": "a.example.com", "china_network": False, "client_certificate_forwarding": True}]
    replies = {("GET", "/certificates/settings"): now, ("PUT", "/certificates/settings"): now}
    options = dict(settings=[{"hostname": "a.example.com", "client_certificate_forwarding": True}])
    made, sent = make(access.HostnameSettings, zero_trust_access_mtls_hostname_settings, replies, **options)
    assert made.present()[0] is False
    replies["GET", "/certificates/settings"] = []
    made, sent = make(access.HostnameSettings, zero_trust_access_mtls_hostname_settings, replies, **options)
    assert made.present()[0] is True
    assert sent[0][2] == {"settings": now}


TOKEN = {"id": "t1", "name": "monitoring", "client_id": "x.access", "duration": "8760h"}


@pytest.mark.parametrize("check_mode", [False, True])
def test_a_token_is_rotated_when_asked(check_mode):
    replies = {
        ("GET", "/service_tokens"): [TOKEN],
        ("GET", "/service_tokens/t1"): TOKEN,
        ("POST", "/service_tokens/t1/rotate"): dict(TOKEN, client_secret="new"),
    }
    options = dict(name="monitoring", rotate=True, previous_client_secret_expires_at="2027-01-08T00:00:00Z")
    made, sent = make(access.ServiceToken, zero_trust_access_service_token, replies, check_mode, **options)
    changed, _before, after = made.present()
    assert changed is True
    if check_mode:
        assert sent == []
    else:
        assert after["client_secret"] == "new"
        assert sent[0][2] == {"previous_client_secret_expires_at": "2027-01-08T00:00:00Z"}


def test_a_new_token_is_not_rotated_as_well():
    replies = {("GET", "/service_tokens"): [], ("POST", "/service_tokens"): dict(TOKEN, client_secret="first")}
    made, sent = make(access.ServiceToken, zero_trust_access_service_token, replies, name="monitoring", rotate=True)
    assert made.present()[2]["client_secret"] == "first"
    assert len(sent) == 1


def test_a_portal_only_counts_its_own_changes_to_tools():
    portal = {
        "id": "staff",
        "name": "Staff",
        "hostname": "mcp.example.com",
        "servers": [
            {
                "id": "tickets",
                "on_behalf": True,
                "default_disabled": False,
                "updated_tools": [
                    {"name": "delete", "enabled": False, "portal_enabled": False},
                    {"name": "search", "enabled": True, "server_enabled": True, "server_alias": "find"},
                ],
            }
        ],
    }
    options = dict(id="staff", name="Staff", hostname="mcp.example.com")
    servers = [{"server_id": "tickets", "updated_tools": [{"name": "delete", "enabled": False}]}]
    replies = {("GET", "/ai-controls/mcp/portals/staff"): portal}
    module = zero_trust_access_ai_controls_mcp_portal
    assert make(access.McpPortal, module, replies, servers=servers, **options)[0].present()[0] is False
