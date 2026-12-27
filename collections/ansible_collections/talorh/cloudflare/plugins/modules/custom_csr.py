#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: custom_csr
short_description: Manage Cloudflare certificate signing requests
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates a private key on Cloudflare and a signing request for your certificate authority, so the key never
    leaves Cloudflare.
extends_documentation_fragment:
  - talorh.cloudflare.auth
  - talorh.cloudflare.attributes
options:
  account_id:
    description:
      - The ID or name of the account.
      - Set this for an account, or O(zone_id) instead. Exactly one is required.
    type: str
  zone_id:
    description:
      - The ID or name of the zone.
      - Set this for a zone, or O(account_id) instead. Exactly one is required.
    type: str
  id:
    description:
      - The ID of an existing certificate signing request.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  common_name:
    description:
      - The common name (domain) for the CSR. Must be at most 64 characters.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  country:
    description:
      - Two-letter ISO 3166-1 alpha-2 country code.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  description:
    description:
      - Optional description for the CSR.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  key_type:
    description:
      - Key algorithm to use for the CSR. Defaults to rsa2048 if not specified.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - rsa2048
      - p256v1
  locality:
    description:
      - City or locality name.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  name:
    description:
      - Human-readable name for the CSR.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  organization:
    description:
      - Organization name.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  organizational_unit:
    description:
      - Organizational unit name.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  sans:
    description:
      - Subject Alternative Names for the CSR. At least one SAN is required.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: list
    elements: str
  province:
    description:
      - The state or province of the organization.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  match_on:
    description:
      - The options that identify an existing certificate signing request when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - common_name
      - country
      - key_type
      - locality
      - name
      - organization
      - organizational_unit
      - province
    default:
      - name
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
      - Whether the certificate signing request should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - 'The API token needs the C(Account: SSL and Certificates Write) permission.'
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for certificate signing requests
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/ssl/edge-certificates/additional-options/certificate-signing-requests/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Create a signing request for the public website
  talorh.cloudflare.custom_csr:
    zone_id: example.com
    name: www-2027
    common_name: www.example.com
    sans:
      - www.example.com
      - example.com
    organization: Example Bank
    locality: Sydney
    province: New South Wales
    country: AU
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
    account_id:
      description:
        - The Account ID to use for this endpoint. Mutually exclusive with the Zone ID.
      returned: when Cloudflare returns it
      type: str
    account_tag:
      description:
        - Account identifier associated with this CSR.
      returned: when Cloudflare returns it
      type: str
      sample: 23e087bd19bc1d40ae95b6f297263ceb
    common_name:
      description:
        - The common name (domain) for the CSR. Must be at most 64 characters.
      returned: when Cloudflare returns it
      type: str
      sample: example.com
    country:
      description:
        - Two-letter ISO 3166-1 alpha-2 country code.
      returned: when Cloudflare returns it
      type: str
      sample: US
    created_at:
      description:
        - When the CSR was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2024-01-15T10:30:00Z'
    csr:
      description:
        - The PEM-encoded Certificate Signing Request.
      returned: when Cloudflare returns it
      type: str
      sample: |-
        -----BEGIN CERTIFICATE REQUEST-----
        MIICYzCCAUsCAQAwHj...
    description:
      description:
        - Optional description for the CSR.
      returned: when Cloudflare returns it
      type: str
      sample: CSR for example.com wildcard
    id:
      description:
        - Custom CSR identifier tag.
      returned: when Cloudflare returns it
      type: str
      sample: 7b163417-1d2b-4c84-a38a-2fb7a0cd7752
    key_type:
      description:
        - Key algorithm to use for the CSR. Defaults to rsa2048 if not specified.
      returned: when Cloudflare returns it
      type: str
      sample: rsa2048
    locality:
      description:
        - City or locality name.
      returned: when Cloudflare returns it
      type: str
      sample: San Francisco
    name:
      description:
        - Human-readable name for the CSR.
      returned: when Cloudflare returns it
      type: str
      sample: My Custom CSR
    organization:
      description:
        - Organization name.
      returned: when Cloudflare returns it
      type: str
      sample: Cloudflare, Inc.
    organizational_unit:
      description:
        - Organizational unit name.
      returned: when Cloudflare returns it
      type: str
      sample: Engineering
    sans:
      description:
        - Subject Alternative Names for the CSR. At least one SAN is required.
      returned: when Cloudflare returns it
      type: list
      elements: str
    zone_id:
      description:
        - The Zone ID to use for this endpoint. Mutually exclusive with the Account ID.
      returned: when Cloudflare returns it
      type: str
    province:
      description:
        - The state or province of the organization.
      returned: when Cloudflare returns it
      type: str
      sample: California
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module

DEFINITION = {
    "name": "custom_csr",
    "fields": {
        "common_name": {},
        "country": {},
        "description": {"hidden": True},
        "key_type": {"nocase": True},
        "locality": {},
        "name": {},
        "organization": {},
        "organizational_unit": {},
        "sans": {"unordered": True},
        "province": {"wire": "state"},
    },
    "create": ["POST", "/{scope}/custom_csrs"],
    "read": ["GET", "/{scope}/custom_csrs/{id}"],
    "delete": ["DELETE", "/{scope}/custom_csrs/{id}"],
    "list": "/{scope}/custom_csrs",
    "match": ["name"],
    "required": ["common_name", "country", "locality", "organization", "sans", "province"],
    "immutable": [
        "common_name",
        "country",
        "description",
        "key_type",
        "locality",
        "name",
        "organization",
        "organizational_unit",
        "sans",
        "province",
    ],
    "defaults": {"key_type": "rsa2048"},
}

ARGUMENT_SPEC = {
    "account_id": dict(type="str"),
    "zone_id": dict(type="str"),
    "id": dict(type="str"),
    "common_name": dict(type="str"),
    "country": dict(type="str"),
    "description": dict(type="str"),
    "key_type": dict(type="str", choices=["rsa2048", "p256v1"]),
    "locality": dict(type="str"),
    "name": dict(type="str"),
    "organization": dict(type="str"),
    "organizational_unit": dict(type="str"),
    "sans": dict(type="list", elements="str"),
    "province": dict(type="str"),
    "match_on": dict(
        type="list",
        elements="str",
        choices=[
            "common_name",
            "country",
            "key_type",
            "locality",
            "name",
            "organization",
            "organizational_unit",
            "province",
        ],
        default=["name"],
    ),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(
        DEFINITION,
        ARGUMENT_SPEC,
        mutually_exclusive=[("account_id", "zone_id")],
        required_one_of=[("account_id", "zone_id")],
    )


if __name__ == "__main__":
    main()
