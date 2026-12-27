#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: custom_origin_trust_store
short_description: Manage Cloudflare custom origin trust stores
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Adds a private certificate authority that Cloudflare trusts when it connects to your origin.
  - Needs Advanced Certificate Manager.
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
      - The ID of an existing origin trust store certificate.
      - You only need it to change O(certificate), or when more than one object matches O(match_on).
    type: str
  certificate:
    description:
      - The certificate authority in PEM format.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  match_on:
    description:
      - The options that identify an existing origin trust store certificate when O(id) isn't set.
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
  state:
    description:
      - Whether the origin trust store certificate should exist.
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
  - name: Cloudflare documentation for custom origin trust stores
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/ssl/origin-configuration/custom-origin-trust-store/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Trust the internal certificate authority
  talorh.cloudflare.custom_origin_trust_store:
    zone_id: example.com
    certificate: '{{ lookup(''ansible.builtin.file'', ''files/internal-ca.pem'') }}'
    state: present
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
        - The certificate authority in PEM format.
      returned: when Cloudflare returns it
      type: str
      sample: |
        -----BEGIN CERTIFICATE-----
        MIIDdjCCAl6gAwIBAgIJAPnMg0Fs+/B0MA0GCSqGSIb3DQEBCwUAMFsx...
        -----END CERTIFICATE-----
    expires_on:
      description:
        - When the certificate expires.
      returned: when Cloudflare returns it
      type: str
      sample: '2122-10-29T16:59:47Z'
    id:
      description:
        - Certificate identifier tag.
      returned: when Cloudflare returns it
      type: str
      sample: 2458ce5a-0c35-4c7f-82c7-8e9487d3ff60
    issuer:
      description:
        - The certificate authority that issued the certificate.
      returned: when Cloudflare returns it
      type: str
      sample: GlobalSign
    signature:
      description:
        - The type of hash used for the certificate.
      returned: when Cloudflare returns it
      type: str
      sample: SHA256WithRSA
    status:
      description:
        - Status of the zone's custom SSL.
      returned: when Cloudflare returns it
      type: str
      sample: active
    updated_at:
      description:
        - When the certificate was last modified. Only returned when uploading a certificate.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00Z'
    uploaded_on:
      description:
        - When the certificate was uploaded to Cloudflare.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00Z'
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
    "name": "custom_origin_trust_store",
    "fields": {"certificate": {}},
    "create": ["POST", "/zones/{zone_id}/acm/custom_trust_store"],
    "read": ["GET", "/zones/{zone_id}/acm/custom_trust_store/{id}"],
    "delete": ["DELETE", "/zones/{zone_id}/acm/custom_trust_store/{id}"],
    "list": "/zones/{zone_id}/acm/custom_trust_store",
    "match": ["certificate"],
    "required": ["certificate"],
    "immutable": ["certificate"],
    "dead": {"status": ["deleted", "pending_deletion"]},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "id": dict(type="str"),
    "certificate": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["certificate"], default=["certificate"]),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
