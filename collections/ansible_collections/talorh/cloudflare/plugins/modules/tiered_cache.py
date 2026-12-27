#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: tiered_cache
short_description: Manage Cloudflare Smart Tiered Cache
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Picks the best single upper-tier data centre for your origin.
  - Turn on Tiered Cache with M(talorh.cloudflare.argo_tiered_caching) as well.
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
      - Enable or disable the Smart Tiered Cache.
      - Required when the object doesn't exist yet.
    type: str
    choices:
      - "on"
      - "off"
  state:
    description:
      - Whether the Smart Tiered Cache setting should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Zone Settings Write) permission.
seealso:
  - name: Cloudflare documentation for Smart Tiered Cache
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cache/how-to/tiered-cache/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Turn on Smart Tiered Cache
  talorh.cloudflare.tiered_cache:
    zone_id: example.com
    value: "on"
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
        - Enable or disable the Smart Tiered Cache.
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
    "name": "tiered_cache",
    "fields": {"value": {"nocase": True}},
    "create": ["PATCH", "/zones/{zone_id}/cache/tiered_cache_smart_topology_enable"],
    "read": ["GET", "/zones/{zone_id}/cache/tiered_cache_smart_topology_enable"],
    "update": ["PATCH", "/zones/{zone_id}/cache/tiered_cache_smart_topology_enable"],
    "delete": ["DELETE", "/zones/{zone_id}/cache/tiered_cache_smart_topology_enable"],
    "required": ["value"],
    "gone": {"value": ["off"]},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "value": dict(type="str", choices=["on", "off"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
