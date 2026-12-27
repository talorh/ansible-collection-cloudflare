#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_cws_tenant_structure_node
short_description: Manage Cloudflare Cloud Workload Security tenant structure nodes
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Adds an account, folder or zone to a tenant structure.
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
      - The ID of an existing node.
      - You only need it to change O(native_id), or when more than one object matches O(match_on).
    type: str
  structure_id:
    description:
      - The ID or name of the tenant structure.
    type: str
    required: true
  name:
    description:
      - A name for the node.
    type: str
  native_id:
    description:
      - The ID the cloud provider uses, such as an AWS account number.
      - Required when the object doesn't exist yet.
    type: str
  node_kind:
    description:
      - The kind of node. AWS has V(root), V(ou) and V(account). Cloudflare has V(org), V(account) and
        V(zone).
      - Required when the object doesn't exist yet.
    type: str
  parent:
    description:
      - The O(native_id) of the node above it.
    type: str
  match_on:
    description:
      - The options that identify an existing node when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
      - native_id
      - node_kind
      - parent
    default:
      - native_id
  state:
    description:
      - Whether the node should exist.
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
  - name: Cloudflare documentation for Cloud Workload Security tenant structure nodes
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/cloud-workload-security/guides/policy-reference/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Add the root of the organisation
  talorh.cloudflare.zero_trust_cws_tenant_structure_node:
    account_id: Example Bank
    structure_id: '{{ aws_production.id }}'
    native_id: r-exmp
    node_kind: root
    name: Example Bank
    state: present
- name: Add the payments account
  talorh.cloudflare.zero_trust_cws_tenant_structure_node:
    account_id: Example Bank
    structure_id: '{{ aws_production.id }}'
    native_id: '123456789012'
    node_kind: account
    name: Payments
    parent: r-exmp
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
    id:
      description:
        - Server-assigned UUID.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - A name for the node.
      returned: when Cloudflare returns it
      type: str
    native_id:
      description:
        - The ID the cloud provider uses, such as an AWS account number.
      returned: when Cloudflare returns it
      type: str
    node_kind:
      description:
        - The kind of node. AWS has V(root), V(ou) and V(account). Cloudflare has V(org), V(account) and
          V(zone).
      returned: when Cloudflare returns it
      type: str
    parent:
      description:
        - The V(native_id) of the node above it.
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
    "name": "zero_trust_cws_tenant_structure_node",
    "fields": {"name": {}, "native_id": {}, "node_kind": {}, "parent": {}},
    "create": ["POST", "/accounts/{account_id}/cws/tenant-structures/{structure_id}/nodes"],
    "read": ["GET", "/accounts/{account_id}/cws/tenant-structures/{structure_id}/nodes/{id}"],
    "update": ["PUT", "/accounts/{account_id}/cws/tenant-structures/{structure_id}/nodes/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/cws/tenant-structures/{structure_id}/nodes/{id}"],
    "list": "/accounts/{account_id}/cws/tenant-structures/{structure_id}/nodes",
    "match": ["native_id"],
    "required": ["native_id", "node_kind"],
    "path_refs": {"structure_id": "cws_structure"},
    "targets": {
        "cws_structure": {
            "label": "tenant structure",
            "list": "/accounts/{account_id}/cws/tenant-structures",
            "name": "name",
            "id": "id",
        }
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "structure_id": dict(type="str", required=True),
    "name": dict(type="str"),
    "native_id": dict(type="str"),
    "node_kind": dict(type="str"),
    "parent": dict(type="str"),
    "match_on": dict(
        type="list", elements="str", choices=["name", "native_id", "node_kind", "parent"], default=["native_id"]
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
