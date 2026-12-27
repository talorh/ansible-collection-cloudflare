#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: workers_kv
short_description: Manage Cloudflare Workers KV values
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Sets one key in a Workers KV namespace.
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
  key_name:
    description:
      - The name of the key.
    type: str
    required: true
  namespace_id:
    description:
      - The ID or name of the namespace.
    type: str
    required: true
  metadata:
    description:
      - Extra information to store with the key.
    type: dict
  value:
    description:
      - The value to store.
      - Required when the object doesn't exist yet.
    type: str
  expiration:
    description:
      - When to delete the key, in seconds since 1970. It is only sent when the value changes.
    type: int
  expiration_ttl:
    description:
      - How many seconds to keep the key, at least 60. It is only sent when the value changes.
    type: int
  state:
    description:
      - Whether the KV value should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - Cloudflare can take a minute to show a new value everywhere.
  - The value appears in the task's result. Set C(no_log=true) on the task when it is a secret, or use
    M(talorh.cloudflare.secrets_store_secret) instead.
  - The API token needs the C(Workers KV Storage Write) permission.
seealso:
  - name: Cloudflare documentation for Workers KV values
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/kv/api/write-key-value-pairs/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Turn on maintenance mode
  talorh.cloudflare.workers_kv:
    account_id: Example Bank
    namespace_id: '{{ settings_namespace.id }}'
    key_name: maintenance
    value: "on"
    metadata:
      changed_by: ansible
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
        - ID of the Cloudflare account that owns the Workers KV namespaces.
      returned: when Cloudflare returns it
      type: str
    metadata:
      description:
        - Extra information to store with the key.
      returned: when Cloudflare returns it
      type: dict
    value:
      description:
        - The value to store.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.storage import KvValue
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "workers_kv",
    "fields": {"metadata": {"map": True}, "value": {}},
    "create": ["PUT", "/accounts/{account_id}/storage/kv/namespaces/{namespace_id}/values/{key_name}"],
    "read": ["GET", "/accounts/{account_id}/storage/kv/namespaces/{namespace_id}/values/{key_name}"],
    "update": ["PUT", "/accounts/{account_id}/storage/kv/namespaces/{namespace_id}/values/{key_name}"],
    "delete": ["DELETE", "/accounts/{account_id}/storage/kv/namespaces/{namespace_id}/values/{key_name}"],
    "required": ["value"],
    "path_query": {"expiration": "expiration", "expiration_ttl": "expiration_ttl"},
    "path_refs": {"namespace_id": "kv_namespace"},
    "targets": {
        "kv_namespace": {
            "label": "KV namespace",
            "list": "/accounts/{account_id}/storage/kv/namespaces",
            "name": "title",
            "id": "id",
        }
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "key_name": dict(type="str", required=True, no_log=False),
    "namespace_id": dict(type="str", required=True),
    "metadata": dict(type="dict"),
    "value": dict(type="str"),
    "expiration": dict(type="int"),
    "expiration_ttl": dict(type="int"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=KvValue)


if __name__ == "__main__":
    main()
