#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: certificate_pack
short_description: Manage Cloudflare advanced certificates
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Orders certificates that Cloudflare issues and renews.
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
      - The ID of an existing advanced certificate.
      - You only need it to change O(type) and O(hosts) and O(certificate_authority), or when more than one
        object matches O(match_on).
    type: str
  certificate_authority:
    description:
      - Certificate Authority selected for the order. For information on any certificate authority specific
        details or restrictions L(see this page for more details,
        https://developers.cloudflare.com/ssl/reference/certificate-authorities).
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - google
      - lets_encrypt
      - ssl_com
  cloudflare_branding:
    description:
      - Whether or not to add Cloudflare Branding for the order. This will add a subdomain of
        sni.cloudflaressl.com as the Common Name if set to true.
      - Can't be changed on an existing object. See O(recreate).
    type: bool
  hosts:
    description:
      - The hostnames to cover. Include the zone itself, such as V(example.com). A wildcard covers one level.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: list
    elements: str
  type:
    description:
      - Type of certificate pack.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - advanced
  validation_method:
    description:
      - Validation Method selected for the order.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - txt
      - http
      - email
  validity_days:
    description:
      - Validity Days selected for the order.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: int
    choices:
      - 14
      - 30
      - 90
      - 365
  match_on:
    description:
      - The options that identify an existing advanced certificate when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - certificate_authority
      - hosts
      - type
      - validation_method
      - validity_days
    default:
      - type
      - hosts
      - certificate_authority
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
      - Whether the advanced certificate should exist.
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
  - name: Cloudflare documentation for advanced certificates
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/ssl/edge-certificates/advanced-certificate-manager/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Order a certificate for a second level of subdomains
  talorh.cloudflare.certificate_pack:
    zone_id: example.com
    type: advanced
    hosts:
      - example.com
      - '*.example.com'
      - '*.api.example.com'
    certificate_authority: google
    validation_method: txt
    validity_days: 90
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
    certificate_authority:
      description:
        - Certificate Authority selected for the order. For information on any certificate authority specific
          details or restrictions L(see this page for more details,
          https://developers.cloudflare.com/ssl/reference/certificate-authorities).
      returned: when Cloudflare returns it
      type: str
      sample: lets_encrypt
    certificates:
      description:
        - Array of certificates in this pack.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        bundle_method:
          description:
            - Certificate bundle method.
          returned: when Cloudflare returns it
          type: str
        expires_on:
          description:
            - When the certificate from the authority expires.
          returned: when Cloudflare returns it
          type: str
        geo_restrictions:
          description:
            - Specify the region where your private key can be held locally.
          returned: when Cloudflare returns it
          type: dict
          contains:
            label:
              description:
                - The label.
              returned: when Cloudflare returns it
              type: str
        hosts:
          description:
            - Hostnames covered by this certificate.
          returned: when Cloudflare returns it
          type: list
          elements: str
        id:
          description:
            - Certificate identifier.
          returned: when Cloudflare returns it
          type: str
        issuer:
          description:
            - The certificate authority that issued the certificate.
          returned: when Cloudflare returns it
          type: str
        modified_on:
          description:
            - When the certificate was last modified.
          returned: when Cloudflare returns it
          type: str
        priority:
          description:
            - The order/priority in which the certificate will be used.
          returned: when Cloudflare returns it
          type: float
        signature:
          description:
            - The type of hash used for the certificate.
          returned: when Cloudflare returns it
          type: str
        status:
          description:
            - Certificate status.
          returned: when Cloudflare returns it
          type: str
        uploaded_on:
          description:
            - When the certificate was uploaded to Cloudflare.
          returned: when Cloudflare returns it
          type: str
        zone_id:
          description:
            - Identifier.
          returned: when Cloudflare returns it
          type: str
    cloudflare_branding:
      description:
        - Whether or not to add Cloudflare Branding for the order. This will add a subdomain of
          sni.cloudflaressl.com as the Common Name if set to true.
      returned: when Cloudflare returns it
      type: bool
    dcv_delegation_records:
      description:
        - DCV Delegation records for domain validation.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        cname:
          description:
            - The CNAME record hostname for DCV delegation.
          returned: when Cloudflare returns it
          type: str
        cname_target:
          description:
            - The CNAME record target value for DCV delegation.
          returned: when Cloudflare returns it
          type: str
        emails:
          description:
            - The set of email addresses that the certificate authority (CA) will use to complete domain
              validation.
          returned: when Cloudflare returns it
          type: list
          elements: str
        http_body:
          description:
            - The content that the certificate authority (CA) will expect to find at the http_url during the
              domain validation.
          returned: when Cloudflare returns it
          type: str
        http_url:
          description:
            - The url that will be checked during domain validation.
          returned: when Cloudflare returns it
          type: str
        status:
          description:
            - Status of the validation record.
          returned: when Cloudflare returns it
          type: str
        txt_name:
          description:
            - The hostname that the certificate authority (CA) will check for a TXT record during domain
              validation .
          returned: when Cloudflare returns it
          type: str
        txt_value:
          description:
            - The TXT record that the certificate authority (CA) will check during domain validation.
          returned: when Cloudflare returns it
          type: str
    hosts:
      description:
        - The hostnames to cover. Include the zone itself, such as V(example.com). A wildcard covers one
          level.
      returned: when Cloudflare returns it
      type: list
      elements: str
    id:
      description:
        - The unique identifier for a certificate_pack.
      returned: when Cloudflare returns it
      type: str
      sample: 3822ff90-ea29-44df-9e55-21300bb9419b
    primary_certificate:
      description:
        - Identifier of the primary certificate in a pack.
      returned: when Cloudflare returns it
      type: str
    status:
      description:
        - Status of certificate pack.
      returned: when Cloudflare returns it
      type: str
      sample: initializing
    type:
      description:
        - Type of certificate pack.
      returned: when Cloudflare returns it
      type: str
      sample: universal
    validation_errors:
      description:
        - Domain validation errors that have been received by the certificate authority (CA).
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        message:
          description:
            - A domain validation error.
          returned: when Cloudflare returns it
          type: str
    validation_method:
      description:
        - Validation Method selected for the order.
      returned: when Cloudflare returns it
      type: str
      sample: txt
    validation_records:
      description:
        - Certificates' validation records.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        cname:
          description:
            - The CNAME record hostname for DCV delegation.
          returned: when Cloudflare returns it
          type: str
        cname_target:
          description:
            - The CNAME record target value for DCV delegation.
          returned: when Cloudflare returns it
          type: str
        emails:
          description:
            - The set of email addresses that the certificate authority (CA) will use to complete domain
              validation.
          returned: when Cloudflare returns it
          type: list
          elements: str
        http_body:
          description:
            - The content that the certificate authority (CA) will expect to find at the http_url during the
              domain validation.
          returned: when Cloudflare returns it
          type: str
        http_url:
          description:
            - The url that will be checked during domain validation.
          returned: when Cloudflare returns it
          type: str
        status:
          description:
            - Status of the validation record.
          returned: when Cloudflare returns it
          type: str
        txt_name:
          description:
            - The hostname that the certificate authority (CA) will check for a TXT record during domain
              validation .
          returned: when Cloudflare returns it
          type: str
        txt_value:
          description:
            - The TXT record that the certificate authority (CA) will check during domain validation.
          returned: when Cloudflare returns it
          type: str
    validity_days:
      description:
        - Validity Days selected for the order.
      returned: when Cloudflare returns it
      type: int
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
    "name": "certificate_pack",
    "fields": {
        "certificate_authority": {"nocase": True},
        "cloudflare_branding": {"hidden": True},
        "hosts": {"unordered": True},
        "type": {"nocase": True},
        "validation_method": {"nocase": True},
        "validity_days": {},
    },
    "create": ["POST", "/zones/{zone_id}/ssl/certificate_packs/order"],
    "read": ["GET", "/zones/{zone_id}/ssl/certificate_packs/{id}"],
    "delete": ["DELETE", "/zones/{zone_id}/ssl/certificate_packs/{id}"],
    "list": "/zones/{zone_id}/ssl/certificate_packs",
    "match": ["type", "hosts", "certificate_authority"],
    "required": ["type", "hosts", "certificate_authority", "validation_method", "validity_days"],
    "immutable": [
        "certificate_authority",
        "cloudflare_branding",
        "hosts",
        "type",
        "validation_method",
        "validity_days",
    ],
    "dead": {"status": ["deleted", "pending_deletion", "deletion_timed_out"]},
    "list_query": {"status": "all"},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "id": dict(type="str"),
    "certificate_authority": dict(type="str", choices=["google", "lets_encrypt", "ssl_com"]),
    "cloudflare_branding": dict(type="bool"),
    "hosts": dict(type="list", elements="str"),
    "type": dict(type="str", choices=["advanced"]),
    "validation_method": dict(type="str", choices=["txt", "http", "email"]),
    "validity_days": dict(type="int", choices=[14, 30, 90, 365]),
    "match_on": dict(
        type="list",
        elements="str",
        choices=["certificate_authority", "hosts", "type", "validation_method", "validity_days"],
        default=["type", "hosts", "certificate_authority"],
    ),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
