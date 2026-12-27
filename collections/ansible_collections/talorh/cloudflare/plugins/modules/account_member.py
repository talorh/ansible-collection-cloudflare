#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: account_member
short_description: Manage Cloudflare account members
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Invites people to an account and sets what they can do.
  - Give each person either O(roles) or O(policies).
  - Large companies usually manage members with SCIM instead, and use this module for service users.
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
      - The ID of an existing account member.
      - You only need it to change O(email), or when more than one object matches O(match_on).
    type: str
  email:
    description:
      - The person's email address.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  policies:
    description:
      - Access rules that are limited to part of the account.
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
              - The name of the permission group, such as V(Zone Versioning). Set this or
                O(policies.permission_groups.id).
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
  roles:
    description:
      - The roles to give the person, as names or IDs. For example V(DNS) or V(Administrator Read Only).
    type: list
    elements: str
  status:
    description:
      - Whether to add the person straight away with V(accepted), or send an invitation with V(pending). Only
        used when the member is created.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - accepted
      - pending
  match_on:
    description:
      - The options that identify an existing account member when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - email
    default:
      - email
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
  update_secrets:
    description:
      - When to send values that Cloudflare doesn't show again, such as passwords and keys.
      - With V(on_create) they are sent when the object is created, and may be sent along with other changes.
      - With V(always) they are sent on every run, which always reports a change.
    type: str
    choices:
      - on_create
      - always
    default: on_create
  state:
    description:
      - Whether the account member should exist.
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
  - name: Cloudflare documentation for account members
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/fundamentals/manage-members/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Give an auditor read-only access
  talorh.cloudflare.account_member:
    account_id: Example Bank
    email: auditor@example.com
    roles:
      - Administrator Read Only
    state: present
- name: Give the network team access to DNS and the firewall
  talorh.cloudflare.account_member:
    account_id: Example Bank
    email: netops@example.com
    roles:
      - DNS
      - Firewall
    state: present
- name: Remove someone who has left
  talorh.cloudflare.account_member:
    account_id: Example Bank
    email: former.employee@example.com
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
    email:
      description:
        - The person's email address.
      returned: when Cloudflare returns it
      type: str
      sample: user@example.com
    id:
      description:
        - Membership identifier tag.
      returned: when Cloudflare returns it
      type: str
      sample: 4536bcfad5faccb111b47003c79917fa
    policies:
      description:
        - Access rules that are limited to part of the account.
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
                - The name of the permission group, such as V(Zone Versioning). Set this or V(id).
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
    roles:
      description:
        - The roles to give the person, as names or IDs. For example V(DNS) or V(Administrator Read Only).
      returned: when Cloudflare returns it
      type: list
      elements: str
    status:
      description:
        - Whether to add the person straight away with V(accepted), or send an invitation with V(pending).
          Only used when the member is created.
      returned: when Cloudflare returns it
      type: str
      sample: accepted
    user:
      description:
        - Details of the user associated to the membership.
      returned: when Cloudflare returns it
      type: dict
      contains:
        email:
          description:
            - The contact email address of the user.
          returned: when Cloudflare returns it
          type: str
        first_name:
          description:
            - User's first name.
          returned: when Cloudflare returns it
          type: str
        id:
          description:
            - Identifier.
          returned: when Cloudflare returns it
          type: str
        last_name:
          description:
            - User's last name.
          returned: when Cloudflare returns it
          type: str
        two_factor_authentication_enabled:
          description:
            - Indicates whether two-factor authentication is enabled for the user account. Does not apply to
              API authentication.
          returned: when Cloudflare returns it
          type: bool
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.accounts import Member
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "account_member",
    "fields": {
        "email": {"nocase": True},
        "policies": {
            "unordered": True,
            "fields": {
                "access": {"nocase": True},
                "permission_groups": {"unordered": True, "fields": {"id": {"ref": "permission_group"}}},
                "resource_groups": {"unordered": True, "fields": {"id": {"ref": "resource_group"}}},
            },
        },
        "roles": {"unordered": True, "hidden": True, "pick": "id"},
        "status": {"hidden": True, "nocase": True},
    },
    "create": ["POST", "/accounts/{account_id}/members"],
    "read": ["GET", "/accounts/{account_id}/members/{id}"],
    "update": ["PUT", "/accounts/{account_id}/members/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/members/{id}"],
    "list": "/accounts/{account_id}/members",
    "match": ["email"],
    "required": ["email"],
    "immutable": ["email", "status"],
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
    "email": dict(type="str"),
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
    "roles": dict(type="list", elements="str"),
    "status": dict(type="str", choices=["accepted", "pending"]),
    "match_on": dict(type="list", elements="str", choices=["email"], default=["email"]),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=Member)


if __name__ == "__main__":
    main()
