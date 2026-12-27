#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: leaked_credential_check
short_description: Configure Cloudflare leaked credentials detection
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Checks sign-in requests for usernames and passwords that are known to have leaked.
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
      - Determines whether or not Leaked Credential Checks are enabled.
    type: bool
notes:
  - The API token needs the C(Zone WAF Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for leaked credentials detection
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/waf/detections/leaked-credentials/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Turn on leaked credentials detection
  talorh.cloudflare.leaked_credential_check:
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
        - Determines whether or not Leaked Credential Checks are enabled.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    zone_id:
      description:
        - Defines an identifier.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "leaked_credential_check",
    "fields": {"enabled": {}},
    "create": ["POST", "/zones/{zone_id}/leaked-credential-checks"],
    "read": ["GET", "/zones/{zone_id}/leaked-credential-checks"],
    "update": ["POST", "/zones/{zone_id}/leaked-credential-checks"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "enabled": dict(type="bool"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
