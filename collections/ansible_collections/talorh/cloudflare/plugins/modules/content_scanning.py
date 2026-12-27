#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: content_scanning
short_description: Configure Cloudflare malicious upload scanning
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Scans files that people upload to your site, so WAF rules can act on the malicious ones.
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
      - The status value for Content Scanning.
      - Required.
    type: str
    choices:
      - enabled
      - disabled
notes:
  - The API token needs the C(Zone WAF Write) permission.
  - Available on these zone plans - Enterprise.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for malicious upload scanning
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/waf/detections/malicious-uploads/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Scan uploaded files
  talorh.cloudflare.content_scanning:
    zone_id: example.com
    value: enabled
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - The settings after the module ran.
  returned: success
  type: dict
  contains:
    modified:
      description:
        - Defines the last modification date (ISO 8601) of the Content Scanning status.
      returned: when Cloudflare returns it
      type: str
      sample: '2024-12-02T09:57:23.150259Z'
    value:
      description:
        - The status value for Content Scanning.
      returned: when Cloudflare returns it
      type: str
      sample: enabled
    zone_id:
      description:
        - Defines an identifier.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "content_scanning",
    "fields": {"value": {"nocase": True}},
    "create": ["PUT", "/zones/{zone_id}/content-upload-scan/settings"],
    "read": ["GET", "/zones/{zone_id}/content-upload-scan/settings"],
    "update": ["PUT", "/zones/{zone_id}/content-upload-scan/settings"],
    "required": ["value"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "value": dict(type="str", choices=["enabled", "disabled"]),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
