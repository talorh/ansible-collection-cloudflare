#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_list
short_description: Manage Cloudflare Gateway lists
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates lists of domains, addresses, device serial numbers and more, to use in Gateway and Access
    policies.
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
      - The ID of an existing list.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  description:
    description:
      - Provide the list description.
    type: str
  items:
    description:
      - Every item. An item that isn't in the list is removed.
    type: list
    elements: dict
    suboptions:
      description:
        description:
          - Provide the list item description (optional).
        type: str
      value:
        description:
          - The value of the item.
        type: str
        required: true
  name:
    description:
      - The name of the list.
      - Required when the object doesn't exist yet.
    type: str
  type:
    description:
      - What the list holds.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - SERIAL
      - URL
      - DOMAIN
      - EMAIL
      - IP
      - CATEGORY
      - LOCATION
      - DEVICE
      - AAGUID
  match_on:
    description:
      - The options that identify an existing list when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
      - type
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
      - Whether the list should exist.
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
  - name: Cloudflare documentation for Gateway lists
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/reusable-components/lists/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: List the domains of our banks
  talorh.cloudflare.zero_trust_list:
    account_id: Example Bank
    name: Banking domains
    type: DOMAIN
    items:
      - value: bank.example.com
        description: Main bank
      - value: bank.example.net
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
        - Specify the Cloudflare account identifier.
      returned: when Cloudflare returns it
      type: str
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    description:
      description:
        - Provide the list description.
      returned: when Cloudflare returns it
      type: str
      sample: The serial numbers for administrators
    id:
      description:
        - Identify the API resource with a UUID.
      returned: when Cloudflare returns it
      type: str
      sample: f174e90a-fafe-4643-bbbc-4a0ed4fc8415
    items:
      description:
        - Every item. An item that isn't in the list is removed.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        description:
          description:
            - Provide the list item description (optional).
          returned: when Cloudflare returns it
          type: str
        value:
          description:
            - The value of the item.
          returned: when Cloudflare returns it
          type: str
    list_count:
      description:
        - Indicate the number of items in the list.
      returned: when Cloudflare returns it
      type: float
    name:
      description:
        - The name of the list.
      returned: when Cloudflare returns it
      type: str
      sample: Admin Serial Numbers
    type:
      description:
        - What the list holds.
      returned: when Cloudflare returns it
      type: str
      sample: SERIAL
    updated_at:
      description:
        - The updated at.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.zero_trust import GatewayList
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "zero_trust_list",
    "fields": {
        "description": {},
        "items": {"unordered": True, "fields": {"description": {}, "value": {"nocase": True}}},
        "name": {},
        "type": {"nocase": True},
    },
    "create": ["POST", "/accounts/{account_id}/gateway/lists"],
    "read": ["GET", "/accounts/{account_id}/gateway/lists/{id}"],
    "update": ["PUT", "/accounts/{account_id}/gateway/lists/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/gateway/lists/{id}"],
    "list": "/accounts/{account_id}/gateway/lists",
    "match": ["name"],
    "required": ["name", "type"],
    "immutable": ["type"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "description": dict(type="str"),
    "items": dict(
        type="list",
        elements="dict",
        options={
            "description": dict(type="str"),
            "value": dict(type="str", required=True),
        },
    ),
    "name": dict(type="str"),
    "type": dict(
        type="str", choices=["SERIAL", "URL", "DOMAIN", "EMAIL", "IP", "CATEGORY", "LOCATION", "DEVICE", "AAGUID"]
    ),
    "match_on": dict(type="list", elements="str", choices=["name", "type"], default=["name"]),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=GatewayList)


if __name__ == "__main__":
    main()
