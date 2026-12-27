#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: client_certificate
short_description: Manage Cloudflare client certificates
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Issues client certificates from Cloudflare's certificate authority for a zone, for use with mutual TLS.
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
      - The ID of an existing client certificate.
      - You only need it to change O(csr), or when more than one object matches O(match_on).
    type: str
  csr:
    description:
      - The certificate signing request in PEM format.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  validity_days:
    description:
      - How many days the certificate is valid.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: int
  match_on:
    description:
      - The options that identify an existing client certificate when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - csr
      - validity_days
    default:
      - csr
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
  state:
    description:
      - Whether the client certificate should exist.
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
  - name: Cloudflare documentation for client certificates
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/ssl/client-certificates/create-a-client-certificate/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Issue a certificate for the mobile application
  talorh.cloudflare.client_certificate:
    zone_id: example.com
    csr: '{{ lookup(''ansible.builtin.file'', ''files/mobile-app.csr'') }}'
    validity_days: 3650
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
        - The Client Certificate PEM.
      returned: when Cloudflare returns it
      type: str
      sample: |-
        -----BEGIN CERTIFICATE-----
        MIIDmDCCAoC...dhDDE
        -----END CERTIFICATE-----
    certificate_authority:
      description:
        - Certificate Authority used to issue the Client Certificate.
      returned: when Cloudflare returns it
      type: dict
      contains:
        id:
          description:
            - The ID.
          returned: when Cloudflare returns it
          type: str
        name:
          description:
            - The name.
          returned: when Cloudflare returns it
          type: str
    common_name:
      description:
        - Common Name of the Client Certificate.
      returned: when Cloudflare returns it
      type: str
      sample: Cloudflare
    country:
      description:
        - Country, provided by the CSR.
      returned: when Cloudflare returns it
      type: str
      sample: US
    csr:
      description:
        - The certificate signing request in PEM format.
      returned: when Cloudflare returns it
      type: str
      sample: |-
        -----BEGIN CERTIFICATE REQUEST-----
        MIICY....
        -----END CERTIFICATE REQUEST-----
    expires_on:
      description:
        - Date that the Client Certificate expires.
      returned: when Cloudflare returns it
      type: str
      sample: '2033-02-20T23:18:00Z'
    fingerprint_sha256:
      description:
        - Unique identifier of the Client Certificate.
      returned: when Cloudflare returns it
      type: str
      sample: 256c24690243359fb8cf139a125bd05ebf1d968b71e4caf330718e9f5c8a89ea
    id:
      description:
        - Client Certificate Tag.
      returned: when Cloudflare returns it
      type: str
      sample: 0d89c70d-ad9f-4843-b99f-6cc0252067e9
    issued_on:
      description:
        - Date that the Client Certificate was issued by the Certificate Authority.
      returned: when Cloudflare returns it
      type: str
      sample: '2023-02-23T23:18:00Z'
    location:
      description:
        - Location, provided by the CSR.
      returned: when Cloudflare returns it
      type: str
      sample: Somewhere
    organization:
      description:
        - Organization, provided by the CSR.
      returned: when Cloudflare returns it
      type: str
      sample: Organization
    organizational_unit:
      description:
        - Organizational Unit, provided by the CSR.
      returned: when Cloudflare returns it
      type: str
      sample: Organizational Unit
    serial_number:
      description:
        - The serial number on the created Client Certificate.
      returned: when Cloudflare returns it
      type: str
      sample: 3bb94ff144ac567b9f75ad664b6c55f8d5e48182
    signature:
      description:
        - The type of hash used for the Client Certificate..
      returned: when Cloudflare returns it
      type: str
      sample: SHA256WithRSA
    ski:
      description:
        - Subject Key Identifier.
      returned: when Cloudflare returns it
      type: str
      sample: 8e375af1389a069a0f921f8cc8e1eb12d784b949
    state:
      description:
        - State, provided by the CSR.
      returned: when Cloudflare returns it
      type: str
      sample: CA
    status:
      description:
        - Client Certificates may be active or revoked, and the pending_reactivation or pending_revocation
          represent in-progress asynchronous transitions.
      returned: when Cloudflare returns it
      type: str
      sample: active
    validity_days:
      description:
        - How many days the certificate is valid.
      returned: when Cloudflare returns it
      type: int
      sample: 3650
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
    "name": "client_certificate",
    "fields": {"csr": {}, "validity_days": {}},
    "create": ["POST", "/zones/{zone_id}/client_certificates"],
    "read": ["GET", "/zones/{zone_id}/client_certificates/{id}"],
    "update": ["PATCH", "/zones/{zone_id}/client_certificates/{id}"],
    "delete": ["DELETE", "/zones/{zone_id}/client_certificates/{id}"],
    "list": "/zones/{zone_id}/client_certificates",
    "match": ["csr"],
    "required": ["csr", "validity_days"],
    "immutable": ["csr", "validity_days"],
    "dead": {"status": ["revoked", "pending_revocation"]},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "id": dict(type="str"),
    "csr": dict(type="str"),
    "validity_days": dict(type="int"),
    "match_on": dict(type="list", elements="str", choices=["csr", "validity_days"], default=["csr"]),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
