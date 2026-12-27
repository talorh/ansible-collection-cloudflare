# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

from datetime import datetime, timezone

import pytest

from ansible_collections.talorh.cloudflare.plugins.module_utils.certificates import Certificate, UploadedCertificate
from ansible_collections.talorh.cloudflare.plugins.module_utils.client import CloudflareClient
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import ResourceError
from ansible_collections.talorh.cloudflare.tests.unit.plugins.module_utils.fake_api import BASE, FakeApi
from ansible_collections.talorh.cloudflare.tests.unit.plugins.module_utils.pem_samples import NAME_ONLY, OLD, RENEWED

ZONE = "b" * 32
PATH = "/zones/%s/custom_certificates" % ZONE
CUSTOM = {
    "name": "custom_ssl",
    "fields": {"certificate": {"hidden": True}, "private_key": {"secret": True}, "bundle_method": {}},
    "create": ["POST", "/zones/{zone_id}/custom_certificates"],
    "read": ["GET", "/zones/{zone_id}/custom_certificates/{id}"],
    "update": ["PATCH", "/zones/{zone_id}/custom_certificates/{id}"],
    "delete": ["DELETE", "/zones/{zone_id}/custom_certificates/{id}"],
    "list": "/zones/{zone_id}/custom_certificates",
    "match": ["certificate"],
    "immutable": ["type"],
}


@pytest.fixture
def api():
    fake = FakeApi()
    fake.store[PATH] = {}
    return fake


@pytest.fixture
def certificate(api):
    client = CloudflareClient(api_token="test", base_url=BASE, opener=api, sleep=lambda s: None)
    return lambda definition=CUSTOM, **params: UploadedCertificate(client, definition, dict(params, zone_id=ZONE))


def upload(api, **values):
    values = dict({"hosts": ["example.com", "www.example.com"], "expires_on": "2036-11-04T03:19:06Z"}, **values)
    return api.add(PATH, **values)


def test_names_and_dates_are_read_from_a_certificate():
    found = Certificate(OLD)
    assert found.names == ["example.com", "www.example.com"]
    assert found.not_after == datetime(2036, 11, 4, 3, 19, 6, tzinfo=timezone.utc)


def test_a_certificate_without_alternative_names_uses_its_common_name():
    found = Certificate(NAME_ONLY)
    assert found.names == ["old.example.com"]
    assert found.not_after == datetime(2126, 12, 3, 3, 19, 6, tzinfo=timezone.utc)


@pytest.mark.parametrize(
    "text",
    ["", "not a certificate", "-----BEGIN CERTIFICATE-----\nAAAA\n-----END CERTIFICATE-----", OLD[:200] + OLD[-30:]],
)
def test_a_bad_certificate_is_explained(text):
    with pytest.raises(ResourceError, match="certificate"):
        Certificate(text)


def test_the_same_certificate_is_not_uploaded_again(api, certificate):
    upload(api)
    assert certificate(certificate=OLD, private_key="k").present()[0] is False
    assert api.writes() == []


def test_a_renewed_certificate_replaces_the_one_with_the_same_names(api, certificate):
    upload(api)
    assert certificate(certificate=RENEWED, private_key="k").present()[0] is True
    method, _path, _query, body = api.writes()[0]
    assert method == "PATCH"
    assert body == {"certificate": RENEWED, "private_key": "k"}


def test_a_certificate_for_other_names_is_a_new_one(api, certificate):
    upload(api)
    certificate(certificate=NAME_ONLY, private_key="k").present()
    assert api.writes()[0][0] == "POST"


def test_a_renewal_that_cannot_be_done_in_place_needs_recreate(api, certificate):
    upload(api)
    fixed = dict((k, v) for k, v in CUSTOM.items() if k != "update")
    with pytest.raises(ResourceError, match="recreate=true"):
        certificate(fixed, certificate=RENEWED, private_key="k").present()
    assert certificate(fixed, certificate=RENEWED, private_key="k", recreate=True).present()[0] is True
    assert [w[0] for w in api.writes()] == ["DELETE", "POST"]
