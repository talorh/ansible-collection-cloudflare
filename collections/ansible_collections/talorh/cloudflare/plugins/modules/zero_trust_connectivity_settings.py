#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_connectivity_settings
short_description: Configure Cloudflare private network settings
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Lets devices reach each other, and lets ping work through tunnels.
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
  icmp_proxy_enabled:
    description:
      - Whether ping and other ICMP traffic works through tunnels.
    type: bool
  offramp_warp_enabled:
    description:
      - Whether devices with the Cloudflare One Client can reach each other.
    type: bool
notes:
  - The API token needs the C(Zero Trust Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for private network settings
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/networks/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Let ping work through tunnels
  talorh.cloudflare.zero_trust_connectivity_settings:
    account_id: Example Bank
    icmp_proxy_enabled: true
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
        - Cloudflare account ID.
      returned: when Cloudflare returns it
      type: str
    icmp_proxy_enabled:
      description:
        - Whether ping and other ICMP traffic works through tunnels.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    offramp_warp_enabled:
      description:
        - Whether devices with the Cloudflare One Client can reach each other.
      returned: when Cloudflare returns it
      type: bool
      sample: true
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_connectivity_settings",
    "fields": {"icmp_proxy_enabled": {}, "offramp_warp_enabled": {}},
    "create": ["PATCH", "/accounts/{account_id}/zerotrust/connectivity_settings"],
    "read": ["GET", "/accounts/{account_id}/zerotrust/connectivity_settings"],
    "update": ["PATCH", "/accounts/{account_id}/zerotrust/connectivity_settings"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "icmp_proxy_enabled": dict(type="bool"),
    "offramp_warp_enabled": dict(type="bool"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
