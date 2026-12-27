#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_dex_rule
short_description: Manage Cloudflare Digital Experience Monitoring rules
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Chooses which people and devices run a Digital Experience Monitoring test.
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
  id:
    description:
      - The ID of an existing DEX rule.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  description:
    description:
      - The description.
    type: str
  match:
    description:
      - An expression that chooses the people and devices.
      - Required when the object doesn't exist yet.
    type: str
  name:
    description:
      - The name of the rule.
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing DEX rule when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - match
      - name
    default:
      - name
  state:
    description:
      - Whether the DEX rule should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Cloudflare DEX Write) permission.
seealso:
  - name: Cloudflare documentation for Digital Experience Monitoring rules
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/insights/dex/rules/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Choose the devices of the operations team
  talorh.cloudflare.zero_trust_dex_rule:
    account_id: Example Bank
    name: Operations
    match: any(identity.groups.name[*] in {"Operations"})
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
        - Unique identifier linked to an account.
      returned: when Cloudflare returns it
      type: str
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
      sample: '2023-07-16 15:00:00+00'
    description:
      description:
        - The description.
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - API Resource UUID tag.
      returned: when Cloudflare returns it
      type: str
    match:
      description:
        - An expression that chooses the people and devices.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name of the rule.
      returned: when Cloudflare returns it
      type: str
    targeted_tests:
      description:
        - The targeted tests.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        data:
          description:
            - The configuration object which contains the details for the WARP client to conduct the test.
          returned: when Cloudflare returns it
          type: dict
          contains:
            host:
              description:
                - The desired endpoint to test.
              returned: when Cloudflare returns it
              type: str
            kind:
              description:
                - The type of test.
              returned: when Cloudflare returns it
              type: str
            method:
              description:
                - The HTTP request method type.
              returned: when Cloudflare returns it
              type: str
        enabled:
          description:
            - The enabled.
          returned: when Cloudflare returns it
          type: bool
        name:
          description:
            - The name.
          returned: when Cloudflare returns it
          type: str
        test_id:
          description:
            - The test ID.
          returned: when Cloudflare returns it
          type: str
    updated_at:
      description:
        - The updated at.
      returned: when Cloudflare returns it
      type: str
      sample: '2023-07-16 15:00:00+00'
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_dex_rule",
    "fields": {"description": {}, "match": {}, "name": {}},
    "create": ["POST", "/accounts/{account_id}/dex/rules"],
    "read": ["GET", "/accounts/{account_id}/dex/rules/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/dex/rules/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/dex/rules/{id}"],
    "list": "/accounts/{account_id}/dex/rules",
    "match": ["name"],
    "required": ["match", "name"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "description": dict(type="str"),
    "match": dict(type="str"),
    "name": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["match", "name"], default=["name"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
