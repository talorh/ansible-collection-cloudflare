#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: user_group
short_description: Manage Cloudflare user groups
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates groups of account members that share the same access.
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
      - The ID of an existing user group.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  name:
    description:
      - Name of the User group.
      - Required when the object doesn't exist yet.
    type: str
  policies:
    description:
      - What members of the group can do.
    type: list
    elements: dict
    suboptions:
      access:
        description:
          - Whether the policy allows or denies access.
        type: str
        choices:
          - allow
          - deny
        required: true
      permission_groups:
        description:
          - What the policy covers.
        type: list
        elements: dict
        required: true
        suboptions:
          id:
            description:
              - The ID or name of the permission group. Set this or O(policies.permission_groups.name).
            type: str
          name:
            description:
              - The name of the permission group. Set this or O(policies.permission_groups.id).
            type: str
      resource_groups:
        description:
          - Which accounts and zones the policy applies to.
        type: list
        elements: dict
        required: true
        suboptions:
          id:
            description:
              - The ID or name of the resource group. Set this or O(policies.resource_groups.name).
            type: str
          name:
            description:
              - The name of the resource group. Set this or O(policies.resource_groups.id).
            type: str
  match_on:
    description:
      - The options that identify an existing user group when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
    default:
      - name
  state:
    description:
      - Whether the user group should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Account Settings Write) permission.
seealso:
  - name: Cloudflare documentation for user groups
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/fundamentals/manage-members/user-groups/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Create a group for the network team
  talorh.cloudflare.user_group:
    account_id: Example Bank
    name: Network team
    policies:
      - access: allow
        permission_groups:
          - id: c8fed203ed3043cba015a93ad1616f1f
        resource_groups:
          - id: 6d7f2f5f5b1d4a0e9081fdc98d432fd1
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
        - Account identifier tag.
      returned: when Cloudflare returns it
      type: str
    created_on:
      description:
        - Timestamp for the creation of the user group.
      returned: when Cloudflare returns it
      type: str
      sample: '2024-03-01T12:21:02.0000Z'
    id:
      description:
        - Identifier of the user group.
      returned: when Cloudflare returns it
      type: str
    modified_on:
      description:
        - Last time the user group was modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2024-03-01T12:21:02.0000Z'
    name:
      description:
        - Name of the User group.
      returned: when Cloudflare returns it
      type: str
      sample: My New User Group
    policies:
      description:
        - What members of the group can do.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        access:
          description:
            - Whether the policy allows or denies access.
          returned: when Cloudflare returns it
          type: str
        permission_groups:
          description:
            - What the policy covers.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            id:
              description:
                - The ID of the permission group. Set this or V(name).
              returned: when Cloudflare returns it
              type: str
            name:
              description:
                - The name of the permission group. Set this or V(id).
              returned: when Cloudflare returns it
              type: str
        resource_groups:
          description:
            - Which accounts and zones the policy applies to.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            id:
              description:
                - The ID of the resource group. Set this or V(name).
              returned: when Cloudflare returns it
              type: str
            name:
              description:
                - The name of the resource group. Set this or V(id).
              returned: when Cloudflare returns it
              type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.accounts import UserGroup
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "user_group",
    "fields": {
        "name": {},
        "policies": {
            "unordered": True,
            "fields": {
                "access": {"nocase": True},
                "permission_groups": {"unordered": True, "fields": {"id": {"ref": "permission_group"}}},
                "resource_groups": {"unordered": True, "fields": {"id": {"ref": "resource_group"}}},
            },
        },
    },
    "create": ["POST", "/accounts/{account_id}/iam/user_groups"],
    "read": ["GET", "/accounts/{account_id}/iam/user_groups/{id}"],
    "update": ["PUT", "/accounts/{account_id}/iam/user_groups/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/iam/user_groups/{id}"],
    "list": "/accounts/{account_id}/iam/user_groups",
    "match": ["name"],
    "query": {"name": "name"},
    "required": ["name"],
    "targets": {
        "permission_group": {
            "label": "permission group",
            "list": "/accounts/{account_id}/iam/permission_groups",
            "name": "name",
            "id": "id",
        },
        "resource_group": {
            "label": "resource group",
            "list": "/accounts/{account_id}/iam/resource_groups",
            "name": "name",
            "id": "id",
        },
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "name": dict(type="str"),
    "policies": dict(
        type="list",
        elements="dict",
        options={
            "access": dict(type="str", choices=["allow", "deny"], required=True),
            "permission_groups": dict(
                type="list",
                elements="dict",
                required=True,
                options={
                    "id": dict(type="str"),
                    "name": dict(type="str"),
                },
            ),
            "resource_groups": dict(
                type="list",
                elements="dict",
                required=True,
                options={
                    "id": dict(type="str"),
                    "name": dict(type="str"),
                },
            ),
        },
    ),
    "match_on": dict(type="list", elements="str", choices=["name"], default=["name"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=UserGroup)


if __name__ == "__main__":
    main()
