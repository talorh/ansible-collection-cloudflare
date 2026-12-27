#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: certificate_authorities_hostname_associations
short_description: Configure Cloudflare hostnames that ask for client certificates
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Sets which hostnames ask visitors for a client certificate.
  - Leave O(mtls_certificate_id) out to use Cloudflare's own certificate authority.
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
  hostnames:
    description:
      - Every hostname that should ask for a certificate from this authority.
      - Required.
    type: list
    elements: str
  mtls_certificate_id:
    description:
      - The ID or name of a certificate authority you uploaded.
    type: str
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
notes:
  - The API token needs the C(SSL and Certificates Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for hostnames that ask for client certificates
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/ssl/client-certificates/enable-mtls/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Ask for a client certificate on the API
  talorh.cloudflare.certificate_authorities_hostname_associations:
    zone_id: example.com
    hostnames:
      - api.example.com
    mtls_certificate_id: b2134436-2555-4acf-be5b-26c48136575e
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - The settings after the module ran.
  returned: success
  type: dict
  contains:
    hostnames:
      description:
        - Every hostname that should ask for a certificate from this authority.
      returned: when Cloudflare returns it
      type: list
      elements: str
    mtls_certificate_id:
      description:
        - The ID of a certificate authority you uploaded.
      returned: when Cloudflare returns it
      type: str
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "certificate_authorities_hostname_associations",
    "fields": {"hostnames": {"unordered": True}, "mtls_certificate_id": {"hidden": True, "ref": "mtls_certificate"}},
    "create": ["PUT", "/zones/{zone_id}/certificate_authorities/hostname_associations"],
    "read": ["GET", "/zones/{zone_id}/certificate_authorities/hostname_associations"],
    "update": ["PUT", "/zones/{zone_id}/certificate_authorities/hostname_associations"],
    "required": ["hostnames"],
    "read_query": {"mtls_certificate_id": "mtls_certificate_id"},
    "targets": {
        "mtls_certificate": {
            "label": "mTLS certificate",
            "list": "/accounts/{account_id}/mtls_certificates",
            "name": "name",
            "id": "id",
        }
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "hostnames": dict(type="list", elements="str"),
    "mtls_certificate_id": dict(type="str"),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
