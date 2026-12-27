#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: regional_tiered_cache
short_description: Configure Cloudflare Regional Tiered Cache
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Adds a regional layer of caching between the lower and upper tiers.
  - It helps sites with visitors all over the world.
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
  value:
    description:
      - Value of the Regional Tiered Cache zone setting.
      - Cloudflare uses V(off) if you never set it.
      - Required.
    type: str
    choices:
      - "on"
      - "off"
notes:
  - The API token needs the C(Zone Settings Write) permission.
  - Available on these zone plans - Enterprise.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for Regional Tiered Cache
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cache/how-to/tiered-cache/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Turn on Regional Tiered Cache
  talorh.cloudflare.regional_tiered_cache:
    zone_id: example.com
    value: "on"
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - The settings after the module ran.
  returned: success
  type: dict
  contains:
    editable:
      description:
        - Whether the setting is editable.
      returned: when Cloudflare returns it
      type: bool
    modified_on:
      description:
        - Last time this setting was modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    value:
      description:
        - Value of the Regional Tiered Cache zone setting.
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
    "name": "regional_tiered_cache",
    "fields": {"value": {"nocase": True}},
    "create": ["PATCH", "/zones/{zone_id}/cache/regional_tiered_cache"],
    "read": ["GET", "/zones/{zone_id}/cache/regional_tiered_cache"],
    "update": ["PATCH", "/zones/{zone_id}/cache/regional_tiered_cache"],
    "required": ["value"],
    "defaults": {"value": "off"},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "value": dict(type="str", choices=["on", "off"]),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
