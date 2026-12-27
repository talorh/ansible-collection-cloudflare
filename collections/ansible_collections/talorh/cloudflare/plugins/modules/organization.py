#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: organization
short_description: Manage Cloudflare organizations
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Groups Enterprise accounts under one organization so they can be managed together.
extends_documentation_fragment:
  - talorh.cloudflare.auth
  - talorh.cloudflare.attributes
options:
  id:
    description:
      - The ID of an existing organization.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  name:
    description:
      - The Organization name, limited to 65 UTF-8 bytes.
      - Required when the object doesn't exist yet.
    type: str
  parent:
    description:
      - The organization to create this one inside.
      - Can't be changed on an existing object. See O(recreate).
    type: dict
    suboptions:
      id:
        description:
          - The ID of the parent organization.
        type: str
        required: true
  profile:
    description:
      - Contact details for the business.
      - Can't be changed on an existing object. See O(recreate).
    type: dict
    suboptions:
      business_address:
        description:
          - The business address.
        type: str
      business_email:
        description:
          - The business email.
        type: str
      business_name:
        description:
          - The business name.
        type: str
      business_phone:
        description:
          - The business phone.
        type: str
      external_metadata:
        description:
          - The external metadata.
        type: str
  match_on:
    description:
      - The options that identify an existing organization when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
    default:
      - name
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
  state:
    description:
      - Whether the organization should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(User Details Write) permission.
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for organizations
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/fundamentals/organizations/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Create an organization for the group's accounts
  talorh.cloudflare.organization:
    name: Example Bank Group
    profile:
      business_name: Example Bank
      business_email: cloud@example.com
      business_phone: '+61255500100'
      business_address: 1 Example St Sydney
      external_metadata: ''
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
    create_time:
      description:
        - The create time.
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - The ID.
      returned: when Cloudflare returns it
      type: str
    meta:
      description:
        - The meta.
      returned: when Cloudflare returns it
      type: dict
      contains:
        are_child_accounts_accessible_by_org_members:
          description:
            - The are child accounts accessible by org members.
          returned: when Cloudflare returns it
          type: bool
        hierarchy_tags:
          description:
            - Ordered chain of organization tags from the root organization down to (and including) this
              organization itself. Root organizations return a single-element array containing their own tag;
              sub-organizations return V([rootTag, ...intermediateTags, parentTag, selfTag]). Useful for
              constructing authorization scopes that need to cover every ancestor in the hierarchy.
          returned: when Cloudflare returns it
          type: list
          elements: str
        managed_by:
          description:
            - The managed by.
          returned: when Cloudflare returns it
          type: str
        tenant_flags:
          description:
            - Enable features for Organizations.
          returned: when Cloudflare returns it
          type: dict
          contains:
            account_creation:
              description:
                - The account creation.
              returned: when Cloudflare returns it
              type: str
            account_creation_applies_tenant_defaults:
              description:
                - The account creation applies tenant defaults.
              returned: when Cloudflare returns it
              type: str
            account_deletion:
              description:
                - The account deletion.
              returned: when Cloudflare returns it
              type: str
            account_migration:
              description:
                - The account migration.
              returned: when Cloudflare returns it
              type: str
            account_mobility:
              description:
                - The account mobility.
              returned: when Cloudflare returns it
              type: str
            enterprise_capability:
              description:
                - The enterprise capability.
              returned: when Cloudflare returns it
              type: str
            member_management:
              description:
                - The member management.
              returned: when Cloudflare returns it
              type: str
            sub_org_creation:
              description:
                - The sub org creation.
              returned: when Cloudflare returns it
              type: str
        tenant_type:
          description:
            - The tenant type.
          returned: when Cloudflare returns it
          type: str
    name:
      description:
        - The Organization name, limited to 65 UTF-8 bytes.
      returned: when Cloudflare returns it
      type: str
    parent:
      description:
        - The organization to create this one inside.
      returned: when Cloudflare returns it
      type: dict
      contains:
        id:
          description:
            - The ID of the parent organization.
          returned: when Cloudflare returns it
          type: str
    profile:
      description:
        - Contact details for the business.
      returned: when Cloudflare returns it
      type: dict
      contains:
        business_address:
          description:
            - The business address.
          returned: when Cloudflare returns it
          type: str
        business_email:
          description:
            - The business email.
          returned: when Cloudflare returns it
          type: str
        business_name:
          description:
            - The business name.
          returned: when Cloudflare returns it
          type: str
        business_phone:
          description:
            - The business phone.
          returned: when Cloudflare returns it
          type: str
        external_metadata:
          description:
            - The external metadata.
          returned: when Cloudflare returns it
          type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module

DEFINITION = {
    "name": "organization",
    "fields": {
        "name": {},
        "parent": {"fields": {"id": {}}},
        "profile": {
            "fields": {
                "business_address": {},
                "business_email": {},
                "business_name": {},
                "business_phone": {},
                "external_metadata": {},
            }
        },
    },
    "create": ["POST", "/organizations"],
    "read": ["GET", "/organizations/{id}"],
    "update": ["PUT", "/organizations/{id}"],
    "delete": ["DELETE", "/organizations/{id}"],
    "list": "/organizations",
    "match": ["name"],
    "query": {"name": "name"},
    "required": ["name"],
    "immutable": ["parent", "profile"],
}

ARGUMENT_SPEC = {
    "id": dict(type="str"),
    "name": dict(type="str"),
    "parent": dict(
        type="dict",
        options={
            "id": dict(type="str", required=True),
        },
    ),
    "profile": dict(
        type="dict",
        options={
            "business_address": dict(type="str"),
            "business_email": dict(type="str"),
            "business_name": dict(type="str"),
            "business_phone": dict(type="str"),
            "external_metadata": dict(type="str"),
        },
    ),
    "match_on": dict(type="list", elements="str", choices=["name"], default=["name"]),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
