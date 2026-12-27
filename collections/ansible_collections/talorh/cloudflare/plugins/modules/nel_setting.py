#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: nel_setting
short_description: Configure Cloudflare Network Error Logging
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Asks browsers to report when they can't reach your site.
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
      - The NEL configuration value.
      - Required.
    type: dict
    suboptions:
      enabled:
        description:
          - Whether Network Error Logging is enabled for the zone. When enabled, browsers report network
            errors to Cloudflare's NEL endpoint.
        type: bool
        required: true
notes:
  - The API token needs the C(Zone Settings Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for Network Error Logging
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/network-error-logging/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Turn on Network Error Logging
  talorh.cloudflare.nel_setting:
    zone_id: example.com
    value:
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
    editable:
      description:
        - Whether the setting is editable. This is false when the zone's plan does not include NEL or the NEL
          product feature is not enabled.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    id:
      description:
        - Zone setting identifier.
      returned: when Cloudflare returns it
      type: str
      sample: nel
    modified_on:
      description:
        - When the setting was last modified. A zero value (0001-01-01T00:00:00Z) indicates the setting has
          never been explicitly set and is using the default value.
      returned: when Cloudflare returns it
      type: str
      sample: '2024-01-15T10:30:00Z'
    value:
      description:
        - The NEL configuration value.
      returned: when Cloudflare returns it
      type: dict
      contains:
        enabled:
          description:
            - Whether Network Error Logging is enabled for the zone. When enabled, browsers report network
              errors to Cloudflare's NEL endpoint.
          returned: when Cloudflare returns it
          type: bool
    zone_id:
      description:
        - Identifier of the zone.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "nel_setting",
    "fields": {"value": {"fields": {"enabled": {}}}},
    "create": ["PATCH", "/zones/{zone_id}/settings/nel"],
    "read": ["GET", "/zones/{zone_id}/settings/nel"],
    "update": ["PATCH", "/zones/{zone_id}/settings/nel"],
    "required": ["value"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "value": dict(
        type="dict",
        options={
            "enabled": dict(type="bool", required=True),
        },
    ),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
