#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_cws_rego_module
short_description: Manage Cloudflare Cloud Workload Security Rego modules
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Stores Rego rules that several policies can import.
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
      - The ID of an existing Rego module.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  name:
    description:
      - The name of the module.
      - Required when the object doesn't exist yet.
    type: str
  rego_source:
    description:
      - The Rego source. Its package has to start with V(lib.).
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing Rego module when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
      - rego_source
    default:
      - name
  state:
    description:
      - Whether the Rego module should exist.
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
  - name: Cloudflare documentation for Cloud Workload Security Rego modules
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/cloud-workload-security/guides/policy-reference/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Share a rule about buckets
  talorh.cloudflare.zero_trust_cws_rego_module:
    account_id: Example Bank
    name: bucket-rules
    rego_source: |
      package lib.bucket_rules

      private if {
        input.http.request.body.enabled == false
      }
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
        - The name of the module.
      returned: when Cloudflare returns it
      type: str
    package_path:
      description:
        - Dotted path derived from rego_source. Begins with lib. and is unique per account.
      returned: when Cloudflare returns it
      type: str
    rego_source:
      description:
        - The Rego source. Its package has to start with V(lib.).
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
    "name": "zero_trust_cws_rego_module",
    "fields": {"name": {}, "rego_source": {}},
    "create": ["POST", "/accounts/{account_id}/cws/rego-modules"],
    "read": ["GET", "/accounts/{account_id}/cws/rego-modules/{id}"],
    "update": ["PUT", "/accounts/{account_id}/cws/rego-modules/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/cws/rego-modules/{id}"],
    "list": "/accounts/{account_id}/cws/rego-modules",
    "match": ["name"],
    "required": ["name", "rego_source"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "name": dict(type="str"),
    "rego_source": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["name", "rego_source"], default=["name"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
