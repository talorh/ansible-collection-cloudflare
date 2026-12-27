#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: authenticated_origin_pulls_settings
short_description: Configure Cloudflare zone-level Authenticated Origin Pulls
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Makes Cloudflare present a client certificate to your origin for the whole zone, so the origin can refuse
    everyone else.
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
      - Indicates whether zone-level authenticated origin pulls is enabled.
      - Required.
    type: bool
notes:
  - The API token needs the C(SSL and Certificates Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for zone-level Authenticated Origin Pulls
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/ssl/origin-configuration/authenticated-origin-pull/set-up/zone-level/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Turn on Authenticated Origin Pulls
  talorh.cloudflare.authenticated_origin_pulls_settings:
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
        - Indicates whether zone-level authenticated origin pulls is enabled.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "authenticated_origin_pulls_settings",
    "fields": {"enabled": {}},
    "create": ["PUT", "/zones/{zone_id}/origin_tls_client_auth/settings"],
    "read": ["GET", "/zones/{zone_id}/origin_tls_client_auth/settings"],
    "update": ["PUT", "/zones/{zone_id}/origin_tls_client_auth/settings"],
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
