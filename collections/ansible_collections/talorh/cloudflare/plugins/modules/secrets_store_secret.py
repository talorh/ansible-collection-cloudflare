#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: secrets_store_secret
short_description: Manage Cloudflare secrets store secrets
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Adds secrets to a secrets store.
  - Cloudflare never shows a secret's value again, so changing O(value) alone isn't noticed unless
    O(update_secrets=always).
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
      - The ID of an existing secret.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  store_id:
    description:
      - The ID or name of the secrets store.
    type: str
    required: true
  comment:
    description:
      - Freeform text describing the secret.
    type: str
  name:
    description:
      - The name of the secret.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  scopes:
    description:
      - The services that can read the secret.
    type: list
    elements: str
    choices:
      - workers
      - ai_gateway
      - dex
      - access
      - containers
      - websearch
      - agents
  value:
    description:
      - The value of the secret. Maximum 64 KiB (65,536 bytes). Note that this is 'write only' - no API
        response will provide this value, it is only used to create/modify secrets.
      - Needed to create or change this, because Cloudflare doesn't return it.
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing secret when O(id) isn't set.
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
      - Whether the secret should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Secrets Store Write) permission.
seealso:
  - name: Cloudflare documentation for secrets store secrets
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/secrets-store/manage-secrets/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Store a database password for Workers
  talorh.cloudflare.secrets_store_secret:
    account_id: Example Bank
    store_id: 0123456789abcdef0123456789abcdef
    name: payments_db_password
    value: '{{ vault_payments_db_password }}'
    scopes:
      - workers
    comment: Managed by Ansible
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
        - Account Identifier.
      returned: when Cloudflare returns it
      type: str
    comment:
      description:
        - Freeform text describing the secret.
      returned: when Cloudflare returns it
      type: str
    created:
      description:
        - When the secret was created.
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - Secret identifier tag.
      returned: when Cloudflare returns it
      type: str
    modified:
      description:
        - When the secret was modified.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name of the secret.
      returned: when Cloudflare returns it
      type: str
    scopes:
      description:
        - The services that can read the secret.
      returned: when Cloudflare returns it
      type: list
      elements: str
    status:
      description:
        - The status.
      returned: when Cloudflare returns it
      type: str
    value:
      description:
        - The value of the secret. Maximum 64 KiB (65,536 bytes). Note that this is 'write only' - no API
          response will provide this value, it is only used to create/modify secrets.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "secrets_store_secret",
    "fields": {
        "comment": {},
        "name": {},
        "scopes": {"unordered": True, "nocase": True},
        "value": {"secret": True, "needed": True},
    },
    "create": ["POST", "/accounts/{account_id}/secrets_store/stores/{store_id}/secrets"],
    "read": ["GET", "/accounts/{account_id}/secrets_store/stores/{store_id}/secrets/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/secrets_store/stores/{store_id}/secrets/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/secrets_store/stores/{store_id}/secrets/{id}"],
    "list": "/accounts/{account_id}/secrets_store/stores/{store_id}/secrets",
    "match": ["name"],
    "required": ["name", "value"],
    "immutable": ["name"],
    "body": "list",
    "path_refs": {"store_id": "secrets_store"},
    "targets": {
        "secrets_store": {
            "label": "secrets store",
            "list": "/accounts/{account_id}/secrets_store/stores",
            "name": "name",
            "id": "id",
        }
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "store_id": dict(type="str", required=True),
    "comment": dict(type="str"),
    "name": dict(type="str"),
    "scopes": dict(
        type="list",
        elements="str",
        choices=["workers", "ai_gateway", "dex", "access", "containers", "websearch", "agents"],
    ),
    "value": dict(type="str", no_log=True),
    "match_on": dict(type="list", elements="str", choices=["name"], default=["name"]),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
