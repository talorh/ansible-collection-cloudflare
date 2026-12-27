#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: waiting_room_settings
short_description: Configure Cloudflare waiting room settings
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Changes the settings that all waiting rooms in a zone share.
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
  search_engine_crawler_bypass:
    description:
      - Whether search engine crawlers skip the queue.
      - Cloudflare uses V(false) if you never set it.
      - Required.
    type: bool
notes:
  - The API token needs the C(Waiting Rooms Write) permission.
  - Available on these zone plans - Business, Enterprise.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for waiting room settings
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/waiting-room/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Let search engines in
  talorh.cloudflare.waiting_room_settings:
    zone_id: example.com
    search_engine_crawler_bypass: true
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - The settings after the module ran.
  returned: success
  type: dict
  contains:
    search_engine_crawler_bypass:
      description:
        - Whether search engine crawlers skip the queue.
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
    "name": "waiting_room_settings",
    "fields": {"search_engine_crawler_bypass": {}},
    "create": ["PUT", "/zones/{zone_id}/waiting_rooms/settings"],
    "read": ["GET", "/zones/{zone_id}/waiting_rooms/settings"],
    "update": ["PUT", "/zones/{zone_id}/waiting_rooms/settings"],
    "required": ["search_engine_crawler_bypass"],
    "defaults": {"search_engine_crawler_bypass": False},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "search_engine_crawler_bypass": dict(type="bool"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
