#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: api_shield_discovery_operation
short_description: Configure Cloudflare discovered API endpoints
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Marks an endpoint that API Discovery found as ignored, or puts it back up for review.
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
  discovery_id:
    description:
      - The ID of the discovered endpoint.
    type: str
    required: true
  review_state:
    description:
      - Whether to review or ignore the endpoint.
      - Required.
    type: str
    choices:
      - review
      - ignored
notes:
  - The API token needs at least one of these permissions, depending on what you manage - C(Account API
    Gateway), C(Domain API Gateway).
  - Available on these zone plans - Enterprise.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for discovered API endpoints
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/api-shield/security/api-discovery/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Ignore an endpoint that isn't part of the API
  talorh.cloudflare.api_shield_discovery_operation:
    zone_id: example.com
    discovery_id: f174e90a-fafe-4643-bbbc-4a0ed4fc8415
    review_state: ignored
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - The settings after the module ran.
  returned: success
  type: dict
  contains:
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
    review_state:
      description:
        - Whether to review or ignore the endpoint.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "api_shield_discovery_operation",
    "fields": {"review_state": {"wire": "state", "nocase": True}},
    "create": ["PATCH", "/zones/{zone_id}/api_gateway/discovery/operations/{discovery_id}"],
    "read": ["GET", "/zones/{zone_id}/api_gateway/discovery/operations/{discovery_id}"],
    "update": ["PATCH", "/zones/{zone_id}/api_gateway/discovery/operations/{discovery_id}"],
    "required": ["review_state"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "discovery_id": dict(type="str", required=True),
    "review_state": dict(type="str", choices=["review", "ignored"]),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
