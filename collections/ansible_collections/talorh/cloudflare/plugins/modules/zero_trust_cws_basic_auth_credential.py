#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_cws_basic_auth_credential
short_description: Manage Cloudflare Cloud Workload Security credentials
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates user names for the clients of the proxy.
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
      - The ID of an existing credential.
      - You only need it to change O(username), or when more than one object matches O(match_on).
    type: str
  username:
    description:
      - The user name, without spaces or colons.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  match_on:
    description:
      - The options that identify an existing credential when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - username
    default:
      - username
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
  state:
    description:
      - Whether the credential should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Cloud Workload Security Write) permission.
seealso:
  - name: Cloudflare documentation for Cloud Workload Security credentials
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/cloud-workload-security/guides/manage-traffic-scope/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Create a credential for the build servers
  talorh.cloudflare.zero_trust_cws_basic_auth_credential:
    account_id: Example Bank
    username: ci-runner
    state: present
  register: ci_runner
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
        - Cloudflare account ID (32-character hexadecimal string).
      returned: when Cloudflare returns it
      type: str
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - Server-assigned UUID.
      returned: when Cloudflare returns it
      type: str
    updated_at:
      description:
        - The updated at.
      returned: when Cloudflare returns it
      type: str
    username:
      description:
        - The user name, without spaces or colons.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_cws_basic_auth_credential",
    "fields": {"username": {}},
    "create": ["POST", "/accounts/{account_id}/cws/basic-auth-credentials"],
    "read": ["GET", "/accounts/{account_id}/cws/basic-auth-credentials/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/cws/basic-auth-credentials/{id}"],
    "list": "/accounts/{account_id}/cws/basic-auth-credentials",
    "match": ["username"],
    "required": ["username"],
    "immutable": ["username"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "username": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["username"], default=["username"]),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
