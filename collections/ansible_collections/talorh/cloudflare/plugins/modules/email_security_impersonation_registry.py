#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: email_security_impersonation_registry
short_description: Manage Cloudflare the Email security impersonation registry
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Lists people that attackers are likely to pretend to be, so Email security looks at messages in their name
    more closely.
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
      - The ID of an existing registered person.
      - You only need it to change O(email), or when more than one object matches O(match_on).
    type: str
  comments:
    description:
      - Optional note describing the entry.
    type: str
  email:
    description:
      - The person's address.
      - Required when the object doesn't exist yet.
    type: str
  is_email_regex:
    description:
      - Whether O(email) is a regular expression instead of a literal address.
      - Required when the object doesn't exist yet.
    type: bool
  name:
    description:
      - The person's name.
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing registered person when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - comments
      - email
      - name
    default:
      - email
  state:
    description:
      - Whether the registered person should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - 'The API token needs the C(Cloud Email Security: Write) permission.'
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for the Email security impersonation registry
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/email-security/settings/detection-settings/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Watch for messages that pretend to be the chief executive
  talorh.cloudflare.email_security_impersonation_registry:
    account_id: Example Bank
    name: Alex Example
    email: alex@example.com
    is_email_regex: false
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
    comments:
      description:
        - Optional note describing the entry.
      returned: when Cloudflare returns it
      type: str
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
    email:
      description:
        - The person's address.
      returned: when Cloudflare returns it
      type: str
      sample: john.doe@example.com
    id:
      description:
        - Impersonation registry entry identifier.
      returned: when Cloudflare returns it
      type: str
    is_email_regex:
      description:
        - Whether V(email) is a regular expression instead of a literal address.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    last_modified:
      description:
        - 'Deprecated, use V(modified_at) instead. End of life: November 1, 2026.'
      returned: when Cloudflare returns it
      type: str
    modified_at:
      description:
        - The modified at.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The person's name.
      returned: when Cloudflare returns it
      type: str
      sample: John Doe
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "email_security_impersonation_registry",
    "fields": {"comments": {}, "email": {"nocase": True}, "is_email_regex": {}, "name": {}},
    "create": ["POST", "/accounts/{account_id}/email-security/settings/impersonation_registry"],
    "read": ["GET", "/accounts/{account_id}/email-security/settings/impersonation_registry/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/email-security/settings/impersonation_registry/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/email-security/settings/impersonation_registry/{id}"],
    "list": "/accounts/{account_id}/email-security/settings/impersonation_registry",
    "match": ["email"],
    "required": ["email", "is_email_regex", "name"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "comments": dict(type="str"),
    "email": dict(type="str"),
    "is_email_regex": dict(type="bool"),
    "name": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["comments", "email", "name"], default=["email"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
