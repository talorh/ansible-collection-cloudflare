#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: authenticated_origin_pulls_hostname_certificate
short_description: Manage Cloudflare hostname certificates for Authenticated Origin Pulls
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Uploads a client certificate that you can then assign to single hostnames.
extends_documentation_fragment:
  - talorh.cloudflare.auth
  - talorh.cloudflare.attributes
options:
  zone_id:
    description:
      - The ID or name of the zone.
      - If you leave it out, the module uses the E(CLOUDFLARE_ZONE_ID) environment variable.
    type: str
    required: true
  id:
    description:
      - The ID of an existing hostname-level client certificate.
      - You only need it to change O(certificate), or when more than one object matches O(match_on).
    type: str
  certificate:
    description:
      - The certificate in PEM format.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  private_key:
    description:
      - The private key in PEM format.
      - Needed to create or change this, because Cloudflare doesn't return it.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  match_on:
    description:
      - The options that identify an existing hostname-level client certificate when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - certificate
    default:
      - certificate
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
  update_secrets:
    description:
      - When to send values that Cloudflare doesn't show again, such as passwords and keys.
      - With V(on_create) they are sent when the object is created, and may be sent along with other changes.
      - With V(always) they are sent on every run, which always reports a change.
    type: str
    choices:
      - on_create
      - always
    default: on_create
  state:
    description:
      - Whether the hostname-level client certificate should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(SSL and Certificates Write) permission.
seealso:
  - name: Cloudflare documentation for hostname certificates for Authenticated Origin Pulls
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/ssl/origin-configuration/authenticated-origin-pull/set-up/per-hostname/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Upload a client certificate for the API
  talorh.cloudflare.authenticated_origin_pulls_hostname_certificate:
    zone_id: example.com
    certificate: '{{ lookup(''ansible.builtin.file'', ''files/api-pull.pem'') }}'
    private_key: '{{ vault_api_pull_key }}'
    state: present
  register: api_pull_certificate
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - Empty when O(state=absent).
  returned: success
  type: dict
  contains:
    certificate:
      description:
        - The certificate in PEM format.
      returned: when Cloudflare returns it
      type: str
      sample: |
        -----BEGIN CERTIFICATE-----
        MIIDtTCCAp2gAwIBAgIJAMHAwfXZ5/PWMA0GCSqGSIb3DQEBCwUAMEUxCzAJBgNV
        BAYTAkFVMRMwEQYDVQQIEwpTb21lLVN0YXRlMSEwHwYDVQQKExhJbnRlcm5ldCBX
        aWRnaXRzIFB0eSBMdGQwHhcNMTYwODI0MTY0MzAxWhcNMTYxMTIyMTY0MzAxWjBF
        MQswCQYDVQQGEwJBVTETMBEGA1UECBMKU29tZS1TdGF0ZTEhMB8GA1UEChMYSW50
        ZXJuZXQgV2lkZ2l0cyBQdHkgTHRkMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIB
        CgKCAQEAwQHoetcl9+5ikGzV6cMzWtWPJHqXT3wpbEkRU9Yz7lgvddmGdtcGbg/1
        CGZu0jJGkMoppoUo4c3dts3iwqRYmBikUP77wwY2QGmDZw2FvkJCJlKnabIRuGvB
        KwzESIXgKk2016aTP6/dAjEHyo6SeoK8lkIySUvK0fyOVlsiEsCmOpidtnKX/a+5
        0GjB79CJH4ER2lLVZnhePFR/zUOyPxZQQ4naHf7yu/b5jhO0f8fwt+pyFxIXjbEI
        dZliWRkRMtzrHOJIhrmJ2A1J7iOrirbbwillwjjNVUWPf3IJ3M12S9pEewooaeO2
        izNTERcG9HzAacbVRn2Y2SWIyT/18QIDAQABo4GnMIGkMB0GA1UdDgQWBBT/LbE4
        9rWf288N6sJA5BRb6FJIGDB1BgNVHSMEbjBsgBT/LbE49rWf288N6sJA5BRb6FJI
        GKFJpEcwRTELMAkGA1UEBhMCQVUxEzARBgNVBAgTClNvbWUtU3RhdGUxITAfBgNV
        BAoTGEludGVybmV0IFdpZGdpdHMgUHR5IEx0ZIIJAMHAwfXZ5/PWMAwGA1UdEwQF
        MAMBAf8wDQYJKoZIhvcNAQELBQADggEBAHHFwl0tH0quUYZYO0dZYt4R7SJ0pCm2
        2satiyzHl4OnXcHDpekAo7/a09c6Lz6AU83cKy/+x3/djYHXWba7HpEu0dR3ugQP
        Mlr4zrhd9xKZ0KZKiYmtJH+ak4OM4L3FbT0owUZPyjLSlhMtJVcoRp5CJsjAMBUG
        SvD8RX+T01wzox/Qb+lnnNnOlaWpqu8eoOenybxKp1a9ULzIVvN/LAcc+14vioFq
        2swRWtmocBAs8QR9n4uvbpiYvS8eYueDCWMM4fvFfBhaDZ3N9IbtySh3SpFdQDhw
        YbjM2rxXiyLGxB4Bol7QTv4zHif7Zt89FReT/NBy4rzaskDJY5L6xmY=
        -----END CERTIFICATE-----
    expires_on:
      description:
        - The date when the certificate expires.
      returned: when Cloudflare returns it
      type: str
      sample: '2100-01-01T05:20:00Z'
    id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
      sample: 2458ce5a-0c35-4c7f-82c7-8e9487d3ff60
    issuer:
      description:
        - The certificate authority that issued the certificate.
      returned: when Cloudflare returns it
      type: str
      sample: GlobalSign
    private_key:
      description:
        - The private key in PEM format.
      returned: when Cloudflare returns it
      type: str
    serial_number:
      description:
        - The serial number on the uploaded certificate.
      returned: when Cloudflare returns it
      type: str
      sample: '6743787633689793699141714808227354901'
    signature:
      description:
        - The type of hash used for the certificate.
      returned: when Cloudflare returns it
      type: str
      sample: SHA256WithRSA
    status:
      description:
        - Status of the certificate or the association.
      returned: when Cloudflare returns it
      type: str
      sample: active
    uploaded_on:
      description:
        - The time when the certificate was uploaded.
      returned: when Cloudflare returns it
      type: str
      sample: '2019-10-28T18:11:23.37411Z'
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "authenticated_origin_pulls_hostname_certificate",
    "fields": {"certificate": {}, "private_key": {"secret": True, "needed": True}},
    "create": ["POST", "/zones/{zone_id}/origin_tls_client_auth/hostnames/certificates"],
    "read": ["GET", "/zones/{zone_id}/origin_tls_client_auth/hostnames/certificates/{id}"],
    "delete": ["DELETE", "/zones/{zone_id}/origin_tls_client_auth/hostnames/certificates/{id}"],
    "list": "/zones/{zone_id}/origin_tls_client_auth/hostnames/certificates",
    "match": ["certificate"],
    "required": ["certificate", "private_key"],
    "immutable": ["certificate", "private_key"],
    "dead": {"status": ["deleted", "pending_deletion"]},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "id": dict(type="str"),
    "certificate": dict(type="str"),
    "private_key": dict(type="str", no_log=True),
    "match_on": dict(type="list", elements="str", choices=["certificate"], default=["certificate"]),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
