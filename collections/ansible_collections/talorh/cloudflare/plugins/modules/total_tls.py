#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: total_tls
short_description: Configure Cloudflare Total TLS
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Orders a certificate for every proxied hostname in a zone.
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
  certificate_authority:
    description:
      - The Certificate Authority that Total TLS certificates will be issued through. Not returned in
        responses when Total TLS is disabled.
    type: str
    choices:
      - google
      - lets_encrypt
      - ssl_com
  enabled:
    description:
      - If enabled, Total TLS will order a hostname specific TLS certificate for any proxied A, AAAA, or CNAME
        record in your zone.
      - Required.
    type: bool
notes:
  - The API token needs the C(SSL and Certificates Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for Total TLS
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/ssl/edge-certificates/additional-options/total-tls/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Cover every proxied hostname
  talorh.cloudflare.total_tls:
    zone_id: example.com
    enabled: true
    certificate_authority: google
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - The settings after the module ran.
  returned: success
  type: dict
  contains:
    certificate_authority:
      description:
        - The Certificate Authority that Total TLS certificates will be issued through. Not returned in
          responses when Total TLS is disabled.
      returned: when Cloudflare returns it
      type: str
      sample: google
    enabled:
      description:
        - If enabled, Total TLS will order a hostname specific TLS certificate for any proxied A, AAAA, or
          CNAME record in your zone.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    validity_period:
      description:
        - The validity period in days for the certificates ordered via Total TLS. Not returned when Total TLS
          is disabled.
      returned: when Cloudflare returns it
      type: int
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "total_tls",
    "fields": {"certificate_authority": {"nocase": True}, "enabled": {}},
    "create": ["POST", "/zones/{zone_id}/acm/total_tls"],
    "read": ["GET", "/zones/{zone_id}/acm/total_tls"],
    "update": ["POST", "/zones/{zone_id}/acm/total_tls"],
    "required": ["enabled"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "certificate_authority": dict(type="str", choices=["google", "lets_encrypt", "ssl_com"]),
    "enabled": dict(type="bool"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
