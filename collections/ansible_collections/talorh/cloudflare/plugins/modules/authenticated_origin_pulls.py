#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: authenticated_origin_pulls
short_description: Manage Cloudflare hostname-level Authenticated Origin Pulls
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Chooses which client certificate Cloudflare presents to the origin of one hostname.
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
  hostname:
    description:
      - The hostname to protect.
    type: str
    required: true
  cert_id:
    description:
      - The ID of a certificate from V(authenticated_origin_pulls_hostname_certificate).
      - Required when the object doesn't exist yet.
    type: str
  enabled:
    description:
      - Whether Cloudflare presents the certificate.
      - Required when the object doesn't exist yet.
    type: bool
  state:
    description:
      - Whether the hostname-level setting should exist.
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
  - name: Cloudflare documentation for hostname-level Authenticated Origin Pulls
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/ssl/origin-configuration/authenticated-origin-pull/set-up/per-hostname/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Present the API certificate to the API's origin
  talorh.cloudflare.authenticated_origin_pulls:
    zone_id: example.com
    hostname: api.example.com
    cert_id: '{{ api_pull_certificate.id }}'
    enabled: true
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
    cert_id:
      description:
        - The ID of a certificate from V(authenticated_origin_pulls_hostname_certificate).
      returned: when Cloudflare returns it
      type: str
    cert_status:
      description:
        - Status of the certificate or the association.
      returned: when Cloudflare returns it
      type: str
    cert_updated_at:
      description:
        - The time when the certificate was updated.
      returned: when Cloudflare returns it
      type: str
    cert_uploaded_on:
      description:
        - The time when the certificate was uploaded.
      returned: when Cloudflare returns it
      type: str
    certificate:
      description:
        - The hostname certificate.
      returned: when Cloudflare returns it
      type: str
    created_at:
      description:
        - The time when the certificate was created.
      returned: when Cloudflare returns it
      type: str
    enabled:
      description:
        - Whether Cloudflare presents the certificate.
      returned: when Cloudflare returns it
      type: bool
    expires_on:
      description:
        - The date when the certificate expires.
      returned: when Cloudflare returns it
      type: str
    hostname:
      description:
        - The hostname to protect.
      returned: when Cloudflare returns it
      type: str
    issuer:
      description:
        - The certificate authority that issued the certificate.
      returned: when Cloudflare returns it
      type: str
    private_key:
      description:
        - The hostname certificate's private key.
      returned: when Cloudflare returns it
      type: str
    serial_number:
      description:
        - The serial number on the uploaded certificate.
      returned: when Cloudflare returns it
      type: str
    signature:
      description:
        - The type of hash used for the certificate.
      returned: when Cloudflare returns it
      type: str
    status:
      description:
        - Status of the certificate or the association.
      returned: when Cloudflare returns it
      type: str
    updated_at:
      description:
        - The time when the certificate was updated.
      returned: when Cloudflare returns it
      type: str
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.certificates import OriginPullHostname
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "authenticated_origin_pulls",
    "fields": {"cert_id": {}, "enabled": {}, "hostname": {}},
    "create": ["PUT", "/zones/{zone_id}/origin_tls_client_auth/hostnames"],
    "read": ["GET", "/zones/{zone_id}/origin_tls_client_auth/hostnames/{hostname}"],
    "update": ["PUT", "/zones/{zone_id}/origin_tls_client_auth/hostnames"],
    "delete": ["PUT", "/zones/{zone_id}/origin_tls_client_auth/hostnames"],
    "list": "/zones/{zone_id}/origin_tls_client_auth/hostnames",
    "id": "hostname",
    "required": ["cert_id", "enabled"],
    "gone": {"enabled": [None]},
    "dead": {"status": ["deleted", "pending_deletion"]},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "hostname": dict(type="str", required=True),
    "cert_id": dict(type="str"),
    "enabled": dict(type="bool"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=OriginPullHostname)


if __name__ == "__main__":
    main()
