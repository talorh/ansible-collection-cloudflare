#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: custom_hostname_fallback_origin
short_description: Manage Cloudflare fallback origins for custom hostnames
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Sets the origin that receives traffic for every custom hostname without its own origin.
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
  origin:
    description:
      - A proxied hostname in this zone.
      - Required when the object doesn't exist yet.
    type: str
  state:
    description:
      - Whether the fallback origin should exist.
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
  - name: Cloudflare documentation for fallback origins for custom hostnames
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-for-platforms/cloudflare-for-saas/start/getting-started/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Send customer traffic to the application
  talorh.cloudflare.custom_hostname_fallback_origin:
    zone_id: example.com
    origin: proxy-fallback.example.com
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
    created_at:
      description:
        - This is the time the fallback origin was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2019-10-28T18:11:23.37411Z'
    errors:
      description:
        - These are errors that were encountered while trying to activate a fallback origin.
      returned: when Cloudflare returns it
      type: list
      elements: str
    origin:
      description:
        - A proxied hostname in this zone.
      returned: when Cloudflare returns it
      type: str
      sample: fallback.example.com
    status:
      description:
        - Status of the fallback origin's activation.
      returned: when Cloudflare returns it
      type: str
      sample: pending_deployment
    updated_at:
      description:
        - This is the time the fallback origin was updated.
      returned: when Cloudflare returns it
      type: str
      sample: '2020-03-16T18:11:23.531995Z'
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "custom_hostname_fallback_origin",
    "fields": {"origin": {"nocase": True}},
    "create": ["PUT", "/zones/{zone_id}/custom_hostnames/fallback_origin"],
    "read": ["GET", "/zones/{zone_id}/custom_hostnames/fallback_origin"],
    "update": ["PUT", "/zones/{zone_id}/custom_hostnames/fallback_origin"],
    "delete": ["DELETE", "/zones/{zone_id}/custom_hostnames/fallback_origin"],
    "required": ["origin"],
    "dead": {"status": ["deleted", "pending_deletion"]},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "origin": dict(type="str"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
