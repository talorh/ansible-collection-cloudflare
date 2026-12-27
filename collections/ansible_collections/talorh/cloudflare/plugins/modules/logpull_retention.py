#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: logpull_retention
short_description: Configure Cloudflare log retention
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Keeps HTTP request logs so you can fetch them with the Logpull API.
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
  flag:
    description:
      - Whether to keep logs.
      - Required.
    type: bool
notes:
  - The API token needs the C(Logs Write) permission.
  - Available on these zone plans - Enterprise.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for log retention
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/logs/logpull/enabling-log-retention/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Keep request logs
  talorh.cloudflare.logpull_retention:
    zone_id: example.com
    flag: true
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - The settings after the module ran.
  returned: success
  type: dict
  contains:
    flag:
      description:
        - Whether to keep logs.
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
    "name": "logpull_retention",
    "fields": {"flag": {}},
    "create": ["POST", "/zones/{zone_id}/logs/control/retention/flag"],
    "read": ["GET", "/zones/{zone_id}/logs/control/retention/flag"],
    "update": ["POST", "/zones/{zone_id}/logs/control/retention/flag"],
    "required": ["flag"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "flag": dict(type="bool"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
