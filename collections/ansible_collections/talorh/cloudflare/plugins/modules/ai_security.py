#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: ai_security
short_description: Configure Cloudflare AI Security for Apps
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Turns on the detection of personal data, unsafe topics and prompt injection in requests to your AI
    applications.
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
      - Whether AI Security for Apps is enabled on the zone.
    type: bool
notes:
  - The API token needs the C(Zone WAF Write) permission.
  - Available on these zone plans - Enterprise.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for AI Security for Apps
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/waf/detections/ai-security-for-apps/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Turn on AI Security for Apps
  talorh.cloudflare.ai_security:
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
        - Whether AI Security for Apps is enabled on the zone.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    zone_id:
      description:
        - Defines the zone.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "ai_security",
    "fields": {"enabled": {}},
    "create": ["PUT", "/zones/{zone_id}/ai-security/settings"],
    "read": ["GET", "/zones/{zone_id}/ai-security/settings"],
    "update": ["PUT", "/zones/{zone_id}/ai-security/settings"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "enabled": dict(type="bool"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
