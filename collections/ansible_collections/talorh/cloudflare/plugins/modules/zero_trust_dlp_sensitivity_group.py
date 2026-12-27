#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_dlp_sensitivity_group
short_description: Manage Cloudflare DLP sensitivity schemas
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates schemas that hold your sensitivity levels, such as public, internal and confidential.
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
      - The ID of an existing sensitivity schema.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  description:
    description:
      - The description.
    type: str
  name:
    description:
      - The name of the schema.
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing sensitivity schema when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
    default:
      - name
  state:
    description:
      - Whether the sensitivity schema should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Zero Trust Write) permission.
seealso:
  - name: Cloudflare documentation for DLP sensitivity schemas
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/data-loss-prevention/data-classification/configure-labels-and-templates/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Create our sensitivity schema
  talorh.cloudflare.zero_trust_dlp_sensitivity_group:
    account_id: Example Bank
    name: Example Bank data policy
    state: present
  register: sensitivity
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
        - The account ID.
      returned: when Cloudflare returns it
      type: str
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
    description:
      description:
        - The description.
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - The ID.
      returned: when Cloudflare returns it
      type: str
    levels:
      description:
        - The levels.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        created_at:
          description:
            - The created at.
          returned: when Cloudflare returns it
          type: str
        description:
          description:
            - The description.
          returned: when Cloudflare returns it
          type: str
        id:
          description:
            - The ID.
          returned: when Cloudflare returns it
          type: str
        name:
          description:
            - The name.
          returned: when Cloudflare returns it
          type: str
        updated_at:
          description:
            - The updated at.
          returned: when Cloudflare returns it
          type: str
    name:
      description:
        - The name of the schema.
      returned: when Cloudflare returns it
      type: str
    template_id:
      description:
        - The template ID.
      returned: when Cloudflare returns it
      type: str
    updated_at:
      description:
        - The updated at.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_dlp_sensitivity_group",
    "fields": {"description": {}, "name": {}},
    "create": ["POST", "/accounts/{account_id}/dlp/sensitivity_groups"],
    "read": ["GET", "/accounts/{account_id}/dlp/sensitivity_groups/{id}"],
    "update": ["PUT", "/accounts/{account_id}/dlp/sensitivity_groups/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/dlp/sensitivity_groups/{id}"],
    "list": "/accounts/{account_id}/dlp/sensitivity_groups",
    "match": ["name"],
    "required": ["name"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "description": dict(type="str"),
    "name": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["name"], default=["name"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
