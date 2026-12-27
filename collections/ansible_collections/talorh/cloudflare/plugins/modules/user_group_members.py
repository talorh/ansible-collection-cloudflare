#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: user_group_members
short_description: Manage Cloudflare user group members
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Sets the complete list of members in a user group.
  - Anyone who isn't in the list is removed from the group.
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
  user_group_id:
    description:
      - The ID or name of the user group.
    type: str
    required: true
  members:
    description:
      - Every member the group should have.
      - Required when the object doesn't exist yet.
    type: list
    elements: dict
    suboptions:
      id:
        description:
          - The ID or name of the account member. This is the membership ID, not the user ID.
        type: str
        required: true
  state:
    description:
      - Whether the list of group members should exist.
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
  - name: Cloudflare documentation for user group members
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/fundamentals/manage-members/user-groups/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Set who is in the network team
  talorh.cloudflare.user_group_members:
    account_id: Example Bank
    user_group_id: 023e105f4ecef8ad9ca31a8372d0c353
    members:
      - id: 4536bcfad5faccb111b47003c79917fa
    state: present
- name: Empty the group
  talorh.cloudflare.user_group_members:
    account_id: Example Bank
    user_group_id: 023e105f4ecef8ad9ca31a8372d0c353
    state: absent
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
    members:
      description:
        - Every member the group should have.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        id:
          description:
            - The ID of the account member. This is the membership ID, not the user ID.
          returned: when Cloudflare returns it
          type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "user_group_members",
    "fields": {"members": {"unordered": True, "fields": {"id": {"ref": "member"}}}},
    "create": ["PUT", "/accounts/{account_id}/iam/user_groups/{user_group_id}/members"],
    "read": ["GET", "/accounts/{account_id}/iam/user_groups/{user_group_id}/members"],
    "update": ["PUT", "/accounts/{account_id}/iam/user_groups/{user_group_id}/members"],
    "delete": ["PUT", "/accounts/{account_id}/iam/user_groups/{user_group_id}/members", []],
    "required": ["members"],
    "gone": {"members": [[]]},
    "whole": "members",
    "path_refs": {"user_group_id": "user_group"},
    "targets": {
        "member": {
            "label": "account member",
            "list": "/accounts/{account_id}/members",
            "name": "user.email",
            "id": "id",
        },
        "user_group": {
            "label": "user group",
            "list": "/accounts/{account_id}/iam/user_groups",
            "name": "name",
            "id": "id",
        },
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "user_group_id": dict(type="str", required=True),
    "members": dict(
        type="list",
        elements="dict",
        options={
            "id": dict(type="str", required=True),
        },
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
