#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_cws_basic_auth_secret
short_description: Manage Cloudflare Cloud Workload Security passwords
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Adds a password to a credential.
  - A credential can have several, so you can change one without an outage.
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
      - The ID of an existing password.
      - You only need it to change O(expires_at), or when more than one object matches O(match_on).
    type: str
  credential_id:
    description:
      - The ID or name of the credential.
    type: str
    required: true
  expires_at:
    description:
      - When the password stops working, such as V(2027-07-01T00:00:00Z).
      - Can't be changed on an existing object. See O(recreate).
    type: str
  password:
    description:
      - The password, up to 72 bytes.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  match_on:
    description:
      - The options that identify an existing password when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - expires_at
    default:
      - expires_at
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
      - Whether the password should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - Cloudflare never shows a password, so the module recognises it by O(expires_at). To change a password, add
    one with a new date, move your clients to it, then remove the old one.
  - The API token needs the C(Cloud Workload Security Write) permission.
seealso:
  - name: Cloudflare documentation for Cloud Workload Security passwords
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/cloud-workload-security/guides/manage-traffic-scope/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Add the password for the first half of the year
  talorh.cloudflare.zero_trust_cws_basic_auth_secret:
    account_id: Example Bank
    credential_id: '{{ ci_runner.id }}'
    password: '{{ vault_ci_runner_password }}'
    expires_at: '2027-07-01T00:00:00Z'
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
        - Cloudflare account ID (32-character hexadecimal string).
      returned: when Cloudflare returns it
      type: str
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
    expires_at:
      description:
        - When the password stops working, such as V(2027-07-01T00:00:00Z).
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - Server-assigned UUID.
      returned: when Cloudflare returns it
      type: str
    password:
      description:
        - The password, up to 72 bytes.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_cws_basic_auth_secret",
    "fields": {"expires_at": {}, "password": {"secret": True}},
    "create": ["POST", "/accounts/{account_id}/cws/basic-auth-credentials/{credential_id}/secrets"],
    "read": ["GET", "/accounts/{account_id}/cws/basic-auth-credentials/{credential_id}/secrets/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/cws/basic-auth-credentials/{credential_id}/secrets/{id}"],
    "list": "/accounts/{account_id}/cws/basic-auth-credentials/{credential_id}/secrets",
    "match": ["expires_at"],
    "required": ["password"],
    "immutable": ["expires_at", "password"],
    "path_refs": {"credential_id": "cws_credential"},
    "targets": {
        "cws_credential": {
            "label": "credential",
            "list": "/accounts/{account_id}/cws/basic-auth-credentials",
            "name": "username",
            "id": "id",
        }
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "credential_id": dict(type="str", required=True),
    "expires_at": dict(type="str"),
    "password": dict(type="str", no_log=True),
    "match_on": dict(type="list", elements="str", choices=["expires_at"], default=["expires_at"]),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
