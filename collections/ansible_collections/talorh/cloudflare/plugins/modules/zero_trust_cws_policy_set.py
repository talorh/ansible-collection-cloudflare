#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_cws_policy_set
short_description: Manage Cloudflare Cloud Workload Security policy sets
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Groups policies, and chooses which workloads they apply to.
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
      - The ID of an existing policy set.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  description:
    description:
      - Optional free-form description.
    type: str
  exclude_workload_ids:
    description:
      - The IDs or names of the workloads to leave out.
    type: list
    elements: str
  include_workload_ids:
    description:
      - The IDs or names of the workloads to check. Leave it out to check them all.
    type: list
    elements: str
  name:
    description:
      - The name of the policy set.
      - Required when the object doesn't exist yet.
    type: str
  policies:
    description:
      - Every policy in the set.
      - Required when the object doesn't exist yet.
    type: list
    elements: dict
    suboptions:
      enforce:
        description:
          - Whether to block requests that fail the policy. With V(false), they are only logged. The default
            is V(true).
        type: bool
      policy_id:
        description:
          - ID of the member policy.
          - You can use a name in place of an ID.
        type: str
        required: true
  tags:
    description:
      - Tags to attach. Keys are limited to 256 UTF-8 bytes and values to 1024 UTF-8 bytes.
    type: dict
  match_on:
    description:
      - The options that identify an existing policy set when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
    default:
      - name
  state:
    description:
      - Whether the policy set should exist.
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
  - name: Cloudflare documentation for Cloud Workload Security policy sets
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/cloud-workload-security/guides/configure-policies/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Block public buckets everywhere
  talorh.cloudflare.zero_trust_cws_policy_set:
    account_id: Example Bank
    name: private-buckets
    policies:
      - policy_id: '{{ no_public_buckets.id }}'
        enforce: true
    state: present
  register: private_buckets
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
    description:
      description:
        - Optional free-form description.
      returned: when Cloudflare returns it
      type: str
    exclude_workload_ids:
      description:
        - The IDs of the workloads to leave out.
      returned: when Cloudflare returns it
      type: list
      elements: str
    id:
      description:
        - Server-assigned UUID.
      returned: when Cloudflare returns it
      type: str
    include_workload_ids:
      description:
        - The IDs of the workloads to check. Leave it out to check them all.
      returned: when Cloudflare returns it
      type: list
      elements: str
    name:
      description:
        - The name of the policy set.
      returned: when Cloudflare returns it
      type: str
    policies:
      description:
        - Every policy in the set.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        enforce:
          description:
            - Whether to block requests that fail the policy. With V(false), they are only logged. The default
              is V(true).
          returned: when Cloudflare returns it
          type: bool
        policy_id:
          description:
            - ID of the member policy.
          returned: when Cloudflare returns it
          type: str
    tags:
      description:
        - Tags to attach. Keys are limited to 256 UTF-8 bytes and values to 1024 UTF-8 bytes.
      returned: when Cloudflare returns it
      type: dict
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
    "name": "zero_trust_cws_policy_set",
    "fields": {
        "description": {},
        "exclude_workload_ids": {"unordered": True, "ref": "cws_workload"},
        "include_workload_ids": {"unordered": True, "ref": "cws_workload"},
        "name": {},
        "policies": {"unordered": True, "fields": {"enforce": {"kept": True}, "policy_id": {"ref": "cws_policy"}}},
        "tags": {"map": True},
    },
    "create": ["POST", "/accounts/{account_id}/cws/policy-sets"],
    "read": ["GET", "/accounts/{account_id}/cws/policy-sets/{id}"],
    "update": ["PUT", "/accounts/{account_id}/cws/policy-sets/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/cws/policy-sets/{id}"],
    "list": "/accounts/{account_id}/cws/policy-sets",
    "match": ["name"],
    "required": ["name", "policies"],
    "targets": {
        "cws_policy": {"label": "policy", "list": "/accounts/{account_id}/cws/policies", "name": "name", "id": "id"},
        "cws_workload": {
            "label": "workload",
            "list": "/accounts/{account_id}/cws/workloads",
            "name": "name",
            "id": "id",
        },
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "description": dict(type="str"),
    "exclude_workload_ids": dict(type="list", elements="str"),
    "include_workload_ids": dict(type="list", elements="str"),
    "name": dict(type="str"),
    "policies": dict(
        type="list",
        elements="dict",
        options={
            "enforce": dict(type="bool"),
            "policy_id": dict(type="str", required=True),
        },
    ),
    "tags": dict(type="dict"),
    "match_on": dict(type="list", elements="str", choices=["name"], default=["name"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
