#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_organization_trust_settings
short_description: Manage Cloudflare Access trust between accounts
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Chooses which other accounts of your organisation can use this account's Access policies.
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
  grant_trust_to_all_accounts_in_org:
    description:
      - Whether all accounts in the organization are trusted to use this account's cross-account Access
        resources.
      - Required when the object doesn't exist yet.
    type: bool
  trusting_accounts:
    description:
      - The IDs of the accounts to trust.
    type: list
    elements: str
  state:
    description:
      - Whether the trust setting should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - 'The API token needs the C(Access: Organizations, Identity Providers, and Groups Write) permission.'
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for Access trust between accounts
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/access-controls/access-settings/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Trust every account of the organisation
  talorh.cloudflare.zero_trust_organization_trust_settings:
    account_id: Example Bank
    grant_trust_to_all_accounts_in_org: true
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
    account_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
    grant_trust_to_all_accounts_in_org:
      description:
        - Whether all accounts in the organization are trusted to use this account's cross-account Access
          resources.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    trusting_accounts:
      description:
        - The IDs of the accounts to trust.
      returned: when Cloudflare returns it
      type: list
      elements: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_organization_trust_settings",
    "fields": {"grant_trust_to_all_accounts_in_org": {}, "trusting_accounts": {"unordered": True}},
    "create": ["PUT", "/accounts/{account_id}/access/organizations/trust_settings"],
    "read": ["GET", "/accounts/{account_id}/access/organizations/trust_settings"],
    "update": ["PUT", "/accounts/{account_id}/access/organizations/trust_settings"],
    "delete": ["DELETE", "/accounts/{account_id}/access/organizations/trust_settings"],
    "required": ["grant_trust_to_all_accounts_in_org"],
    "gone": {"grant_trust_to_all_accounts_in_org": [False]},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "grant_trust_to_all_accounts_in_org": dict(type="bool"),
    "trusting_accounts": dict(type="list", elements="str"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
