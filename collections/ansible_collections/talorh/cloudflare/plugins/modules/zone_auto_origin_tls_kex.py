#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zone_auto_origin_tls_kex
short_description: Configure Cloudflare automatic origin key exchange
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Lets Cloudflare pick the best key exchange for your origin, including post-quantum ones.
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
  enabled:
    description:
      - Controls enablement of Auto-Origin TLS KEX selection for the zone.
      - Required.
    type: bool
notes:
  - The API token needs the C(Zone Settings Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for automatic origin key exchange
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-to-origin/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Let Cloudflare choose the key exchange
  talorh.cloudflare.zone_auto_origin_tls_kex:
    zone_id: example.com
    enabled: true
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - The settings after the module ran.
  returned: success
  type: dict
  contains:
    enabled:
      description:
        - Controls enablement of Auto-Origin TLS KEX selection for the zone.
      returned: when Cloudflare returns it
      type: bool
    modified_on:
      description:
        - Last time this setting was modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    zone_id:
      description:
        - The zone ID.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zone_auto_origin_tls_kex",
    "fields": {"enabled": {}},
    "create": ["PATCH", "/zones/{zone_id}/settings/auto_origin_tls_kex"],
    "read": ["GET", "/zones/{zone_id}/settings/auto_origin_tls_kex"],
    "update": ["PATCH", "/zones/{zone_id}/settings/auto_origin_tls_kex"],
    "required": ["enabled"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "enabled": dict(type="bool"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
