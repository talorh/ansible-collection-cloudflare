#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_cws_tenant_structure
short_description: Manage Cloudflare Cloud Workload Security tenant structures
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Describes how your cloud accounts are organised, so policies can use it.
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
      - The ID of an existing tenant structure.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  application:
    description:
      - The cloud provider.
      - Required when the object doesn't exist yet.
    type: str
    choices:
      - aws
      - cloudflare
  import_path:
    description:
      - Where policies find it, such as V(tenant.aws.production).
    type: str
  name:
    description:
      - The name of the structure.
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing tenant structure when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - application
      - import_path
      - name
    default:
      - name
  state:
    description:
      - Whether the tenant structure should exist.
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
  - name: Cloudflare documentation for Cloud Workload Security tenant structures
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/cloud-workload-security/guides/policy-reference/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Describe our production AWS organisation
  talorh.cloudflare.zero_trust_cws_tenant_structure:
    account_id: Example Bank
    name: production
    application: aws
    import_path: tenant.aws.production
    state: present
  register: aws_production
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
    application:
      description:
        - The cloud provider.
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
    import_path:
      description:
        - Where policies find it, such as V(tenant.aws.production).
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name of the structure.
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
    "name": "zero_trust_cws_tenant_structure",
    "fields": {"application": {"nocase": True}, "import_path": {}, "name": {}},
    "create": ["POST", "/accounts/{account_id}/cws/tenant-structures"],
    "read": ["GET", "/accounts/{account_id}/cws/tenant-structures/{id}"],
    "update": ["PUT", "/accounts/{account_id}/cws/tenant-structures/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/cws/tenant-structures/{id}"],
    "list": "/accounts/{account_id}/cws/tenant-structures",
    "match": ["name"],
    "required": ["application", "name"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "application": dict(type="str", choices=["aws", "cloudflare"]),
    "import_path": dict(type="str"),
    "name": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["application", "import_path", "name"], default=["name"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
