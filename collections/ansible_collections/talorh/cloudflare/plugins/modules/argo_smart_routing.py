#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: argo_smart_routing
short_description: Configure Cloudflare Argo Smart Routing
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Sends traffic over the fastest path through Cloudflare's network.
  - Argo is charged by usage.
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
      - Specifies the enablement value of Argo Smart Routing.
      - Required.
    type: str
    choices:
      - "on"
      - "off"
notes:
  - The API token needs the C(Zone Settings Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for Argo Smart Routing
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/argo-smart-routing/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Turn on Argo Smart Routing
  talorh.cloudflare.argo_smart_routing:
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
        - Specifies if the setting is editable.
      returned: when Cloudflare returns it
      type: bool
    modified_on:
      description:
        - Specifies the time when the setting was last modified.
      returned: when Cloudflare returns it
      type: str
    value:
      description:
        - Specifies the enablement value of Argo Smart Routing.
      returned: when Cloudflare returns it
      type: str
      sample: "on"
    zone_id:
      description:
        - Specifies the zone associated with the API call.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "argo_smart_routing",
    "fields": {"value": {"nocase": True}},
    "create": ["PATCH", "/zones/{zone_id}/argo/smart_routing"],
    "read": ["GET", "/zones/{zone_id}/argo/smart_routing"],
    "update": ["PATCH", "/zones/{zone_id}/argo/smart_routing"],
    "required": ["value"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "value": dict(type="str", choices=["on", "off"]),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
