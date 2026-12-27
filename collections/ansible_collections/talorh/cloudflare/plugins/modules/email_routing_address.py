#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: email_routing_address
short_description: Manage Cloudflare Email Routing destination addresses
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Adds an address that Email Routing can forward to.
  - Cloudflare sends it a message, and somebody has to select the link before it works.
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
      - The ID of an existing destination address.
      - You only need it to change O(email), or when more than one object matches O(match_on).
    type: str
  email:
    description:
      - The address to forward to.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  match_on:
    description:
      - The options that identify an existing destination address when O(id) isn't set.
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
  state:
    description:
      - Whether the destination address should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Email Routing Addresses Write) permission.
seealso:
  - name: Cloudflare documentation for Email Routing destination addresses
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/email-service/configuration/destination-addresses/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Add the service desk's address
  talorh.cloudflare.email_routing_address:
    account_id: Example Bank
    email: servicedesk@example.net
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
    created:
      description:
        - The date and time the destination address has been created.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-02T02:20:00Z'
    email:
      description:
        - The address to forward to.
      returned: when Cloudflare returns it
      type: str
      sample: user@example.com
    id:
      description:
        - Destination address identifier.
      returned: when Cloudflare returns it
      type: str
      sample: ea95132c15732412d22c1476fa83f27a
    modified:
      description:
        - The date and time the destination address was last modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-02T02:20:00Z'
    tag:
      description:
        - Destination address tag. (Deprecated, replaced by destination address identifier).
      returned: when Cloudflare returns it
      type: str
      sample: ea95132c15732412d22c1476fa83f27a
    verified:
      description:
        - The date and time the destination address has been verified. Null means not verified yet.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-02T02:20:00Z'
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "email_routing_address",
    "fields": {"email": {"nocase": True}},
    "create": ["POST", "/accounts/{account_id}/email/routing/addresses"],
    "read": ["GET", "/accounts/{account_id}/email/routing/addresses/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/email/routing/addresses/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/email/routing/addresses/{id}"],
    "list": "/accounts/{account_id}/email/routing/addresses",
    "match": ["email"],
    "required": ["email"],
    "immutable": ["email"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "email": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["email"], default=["email"]),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
