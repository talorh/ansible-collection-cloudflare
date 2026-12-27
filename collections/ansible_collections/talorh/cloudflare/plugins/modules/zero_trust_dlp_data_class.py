#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_dlp_data_class
short_description: Manage Cloudflare DLP data classes
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates rules that combine several detections, and give what they find a sensitivity level and tags.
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
      - The ID of an existing data class.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  data_tags:
    description:
      - The IDs of the data tags to give what is found.
      - Required when the object doesn't exist yet.
    type: list
    elements: str
  description:
    description:
      - The description.
    type: str
  expression:
    description:
      - The expression.
      - Required when the object doesn't exist yet.
    type: str
  name:
    description:
      - The name of the data class.
      - Required when the object doesn't exist yet.
    type: str
  sensitivity_levels:
    description:
      - The sensitivity levels to give what is found.
      - Required when the object doesn't exist yet.
    type: list
    elements: dict
    suboptions:
      group_id:
        description:
          - The group ID.
          - You can use a name in place of an ID.
        type: str
        required: true
      level_id:
        description:
          - The level ID.
          - You can use a name in place of an ID.
        type: str
        required: true
  match_on:
    description:
      - The options that identify an existing data class when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - expression
      - name
    default:
      - name
  state:
    description:
      - Whether the data class should exist.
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
  - name: Cloudflare documentation for DLP data classes
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/data-loss-prevention/data-classification/build-a-data-class/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Mark employee data as confidential
  talorh.cloudflare.zero_trust_dlp_data_class:
    account_id: Example Bank
    name: Employee data
    expression: entry("{{ employee_number.id }}")
    data_tags:
      - 182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e
    sensitivity_levels:
      - group_id: Example Bank data policy
        level_id: Confidential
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
        - The account ID.
      returned: when Cloudflare returns it
      type: str
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
    data_tags:
      description:
        - The IDs of the data tags to give what is found.
      returned: when Cloudflare returns it
      type: list
      elements: str
    description:
      description:
        - The description.
      returned: when Cloudflare returns it
      type: str
    expression:
      description:
        - The expression.
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - The ID.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name of the data class.
      returned: when Cloudflare returns it
      type: str
    sensitivity_levels:
      description:
        - The sensitivity levels to give what is found.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        group_id:
          description:
            - The group ID.
          returned: when Cloudflare returns it
          type: str
        level_id:
          description:
            - The level ID.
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
    "name": "zero_trust_dlp_data_class",
    "fields": {
        "data_tags": {"unordered": True},
        "description": {},
        "expression": {},
        "name": {},
        "sensitivity_levels": {
            "unordered": True,
            "fields": {"group_id": {"ref": "sensitivity_group"}, "level_id": {"ref": "sensitivity_level"}},
        },
    },
    "create": ["POST", "/accounts/{account_id}/dlp/data_classes"],
    "read": ["GET", "/accounts/{account_id}/dlp/data_classes/{id}"],
    "update": ["PUT", "/accounts/{account_id}/dlp/data_classes/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/dlp/data_classes/{id}"],
    "list": "/accounts/{account_id}/dlp/data_classes",
    "match": ["name"],
    "required": ["data_tags", "expression", "name", "sensitivity_levels"],
    "targets": {
        "sensitivity_group": {
            "label": "sensitivity schema",
            "list": "/accounts/{account_id}/dlp/sensitivity_groups",
            "name": "name",
            "id": "id",
        },
        "sensitivity_level": {
            "label": "sensitivity level",
            "list": "/accounts/{account_id}/dlp/sensitivity_groups/{group_id}/levels",
            "name": "name",
            "id": "id",
        },
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "data_tags": dict(type="list", elements="str"),
    "description": dict(type="str"),
    "expression": dict(type="str"),
    "name": dict(type="str"),
    "sensitivity_levels": dict(
        type="list",
        elements="dict",
        options={
            "group_id": dict(type="str", required=True),
            "level_id": dict(type="str", required=True),
        },
    ),
    "match_on": dict(type="list", elements="str", choices=["expression", "name"], default=["name"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
