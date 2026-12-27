#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: security_insights_configuration
short_description: Configure Cloudflare Security Insights scans
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Turns on scans that look for misconfiguration and risks across the account's zones.
extends_documentation_fragment:
  - talorh.cloudflare.auth
  - talorh.cloudflare.attributes
options:
  account_id:
    description:
      - The ID or name of the account.
      - If you leave it out, the module uses the E(CLOUDFLARE_ACCOUNT_ID) environment variable.
    type: str
    required: true
  scans_enabled:
    description:
      - Enable or disable scans for the account.
      - Required.
    type: bool
notes:
  - The API token needs the C(Account Security Center Insights Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for Security Insights scans
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/security/security-insights/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Turn on Security Insights scans
  talorh.cloudflare.security_insights_configuration:
    account_id: Example Bank
    scans_enabled: true
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - The settings after the module ran.
  returned: success
  type: dict
  contains:
    account_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
    scans_enabled:
      description:
        - Enable or disable scans for the account.
      returned: when Cloudflare returns it
      type: bool
      sample: true
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "security_insights_configuration",
    "fields": {"scans_enabled": {}},
    "create": ["PUT", "/accounts/{account_id}/security-center/state"],
    "read": ["GET", "/accounts/{account_id}/security-center/state"],
    "update": ["PUT", "/accounts/{account_id}/security-center/state"],
    "required": ["scans_enabled"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "scans_enabled": dict(type="bool"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
