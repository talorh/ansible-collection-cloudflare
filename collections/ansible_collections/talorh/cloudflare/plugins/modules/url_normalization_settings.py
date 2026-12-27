#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: url_normalization_settings
short_description: Manage Cloudflare URL normalization
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Sets how Cloudflare tidies up URLs before it checks them against your rules.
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
  scope:
    description:
      - The scope of the URL normalization.
      - Required when the object doesn't exist yet.
    type: str
    choices:
      - incoming
      - both
      - none
  type:
    description:
      - The type of URL normalization performed by Cloudflare.
      - Required when the object doesn't exist yet.
    type: str
    choices:
      - cloudflare
      - rfc3986
  state:
    description:
      - Whether the URL normalization setting should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - Deleting goes back to Cloudflare's defaults.
  - The API token needs at least one of these permissions, depending on what you manage - C(Transform Rules
    Write), C(Zone Settings Write).
seealso:
  - name: Cloudflare documentation for URL normalization
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/rules/normalization/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Normalize URLs for rules and for the origin
  talorh.cloudflare.url_normalization_settings:
    zone_id: example.com
    type: cloudflare
    scope: both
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
    scope:
      description:
        - The scope of the URL normalization.
      returned: when Cloudflare returns it
      type: str
      sample: incoming
    type:
      description:
        - The type of URL normalization performed by Cloudflare.
      returned: when Cloudflare returns it
      type: str
      sample: cloudflare
    zone_id:
      description:
        - The unique ID of the zone.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "url_normalization_settings",
    "fields": {"scope": {"nocase": True}, "type": {"nocase": True}},
    "create": ["PUT", "/zones/{zone_id}/url_normalization"],
    "read": ["GET", "/zones/{zone_id}/url_normalization"],
    "update": ["PUT", "/zones/{zone_id}/url_normalization"],
    "delete": ["DELETE", "/zones/{zone_id}/url_normalization"],
    "required": ["scope", "type"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "scope": dict(type="str", choices=["incoming", "both", "none"]),
    "type": dict(type="str", choices=["cloudflare", "rfc3986"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
