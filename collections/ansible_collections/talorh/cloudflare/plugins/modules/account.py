#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: account
short_description: Manage Cloudflare accounts
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates and changes Cloudflare accounts.
  - Only partners and Enterprise customers with the Tenant API can create or delete accounts.
  - Everyone else can use it to change the settings of an account they already have.
extends_documentation_fragment:
  - talorh.cloudflare.auth
  - talorh.cloudflare.attributes
options:
  id:
    description:
      - The ID of an existing account.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  name:
    description:
      - The name of the account.
      - Required when the object doesn't exist yet.
    type: str
  settings:
    description:
      - Account settings.
    type: dict
    suboptions:
      abuse_contact_email:
        description:
          - Sets an abuse contact email to notify for abuse reports.
        type: str
      enforce_twofactor:
        description:
          - Whether every member must use two-factor authentication.
          - Cloudflare uses V(false) if you never set it.
        type: bool
  standalone:
    description:
      - Set to V(true) to create an account that isn't part of an organization or tenant.
    type: bool
  type:
    description:
      - The type of account being created. For self-serve customers, use standard. for enterprise customers,
        use enterprise.
      - Deprecated by Cloudflare. The 'type' field should no longer be set through the API.
    type: str
    choices:
      - standard
      - enterprise
  unit:
    description:
      - The tenant unit to create the account in.
      - Can't be changed on an existing object. See O(recreate).
    type: dict
    suboptions:
      id:
        description:
          - The ID of the tenant unit.
        type: str
  match_on:
    description:
      - The options that identify an existing account when O(id) isn't set.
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
      - Whether the account should exist.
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
  - name: Cloudflare documentation for accounts
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/fundamentals/concepts/accounts-and-zones/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Require two-factor authentication for every member
  talorh.cloudflare.account:
    name: Example Bank
    settings:
      enforce_twofactor: true
      abuse_contact_email: abuse@example.com
    state: present
- name: Create an account for a new business unit
  talorh.cloudflare.account:
    name: Example Bank - Payments
    type: enterprise
    unit:
      id: 1f8ab4c2d3e5f60718293a4b5c6d7e8f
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
    created_on:
      description:
        - Timestamp for the creation of the account.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-03-01T12:21:02.0000Z'
    id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
      sample: 023e105f4ecef8ad9ca31a8372d0c353
    legacy_flags:
      description:
        - Legacy account flags.
      returned: when Cloudflare returns it
      type: dict
      contains:
        enterprise_zone_quota:
          description:
            - Enterprise zone quota for standard and enterprise accounts. Accounts without a quota have a
              maximum of 0.
          returned: when Cloudflare returns it
          type: dict
          contains:
            available:
              description:
                - Number of additional Enterprise zones available. Returns 0 if the quota is not allocated or
                  is exhausted.
              returned: when Cloudflare returns it
              type: int
            current:
              description:
                - Current number of Enterprise zones.
              returned: when Cloudflare returns it
              type: int
            maximum:
              description:
                - Maximum number of Enterprise zones allowed.
              returned: when Cloudflare returns it
              type: int
    name:
      description:
        - The name of the account.
      returned: when Cloudflare returns it
      type: str
      sample: Demo Account
    settings:
      description:
        - Account settings.
      returned: when Cloudflare returns it
      type: dict
      contains:
        abuse_contact_email:
          description:
            - Sets an abuse contact email to notify for abuse reports.
          returned: when Cloudflare returns it
          type: str
        enforce_twofactor:
          description:
            - Whether every member must use two-factor authentication.
          returned: when Cloudflare returns it
          type: bool
    standalone:
      description:
        - Set to V(true) to create an account that isn't part of an organization or tenant.
      returned: when Cloudflare returns it
      type: bool
    type:
      description:
        - The type of account being created. For self-serve customers, use standard. for enterprise customers,
          use enterprise.
      returned: when Cloudflare returns it
      type: str
    unit:
      description:
        - The tenant unit to create the account in.
      returned: when Cloudflare returns it
      type: dict
      contains:
        id:
          description:
            - The ID of the tenant unit.
          returned: when Cloudflare returns it
          type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.accounts import Account
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
)

DEFINITION = {
    "name": "account",
    "fields": {
        "name": {},
        "settings": {"fields": {"abuse_contact_email": {}, "enforce_twofactor": {}}},
        "standalone": {"hidden": True},
        "type": {"nocase": True},
        "unit": {"hidden": True, "fields": {"id": {}}},
    },
    "create": ["POST", "/accounts"],
    "read": ["GET", "/accounts/{id}"],
    "update": ["PUT", "/accounts/{id}"],
    "delete": ["DELETE", "/accounts/{id}"],
    "list": "/accounts",
    "match": ["name"],
    "query": {"name": "name"},
    "required": ["name"],
    "immutable": ["unit"],
}

ARGUMENT_SPEC = {
    "id": dict(type="str"),
    "name": dict(type="str"),
    "settings": dict(
        type="dict",
        options={
            "abuse_contact_email": dict(type="str"),
            "enforce_twofactor": dict(type="bool"),
        },
    ),
    "standalone": dict(type="bool"),
    "type": dict(type="str", choices=["standard", "enterprise"]),
    "unit": dict(
        type="dict",
        options={
            "id": dict(type="str"),
        },
    ),
    "match_on": dict(type="list", elements="str", choices=["name", "type"], default=["name"]),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=Account)


if __name__ == "__main__":
    main()
