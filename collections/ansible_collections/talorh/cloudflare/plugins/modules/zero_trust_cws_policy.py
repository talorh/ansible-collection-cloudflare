#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_cws_policy
short_description: Manage Cloudflare Cloud Workload Security policies
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates checks for API requests, written in Rego.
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
      - The ID of an existing policy.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  description:
    description:
      - Optional free-form description.
    type: str
  entrypoint:
    description:
      - The Rego rule that says whether a request passes, which is V(valid).
      - Required when the object doesn't exist yet.
    type: str
  filter:
    description:
      - The expression that chooses the requests to check.
      - Required when the object doesn't exist yet.
    type: str
  name:
    description:
      - The name of the policy.
      - Required when the object doesn't exist yet.
    type: str
  rego_source:
    description:
      - The Rego source. Its package has to start with V(policy.).
      - Required when the object doesn't exist yet.
    type: str
  tags:
    description:
      - Tags to attach. Keys are limited to 256 UTF-8 bytes and values to 1024 UTF-8 bytes.
    type: dict
  match_on:
    description:
      - The options that identify an existing policy when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - entrypoint
      - filter
      - name
      - rego_source
    default:
      - name
  state:
    description:
      - Whether the policy should exist.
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
  - name: Cloudflare documentation for Cloud Workload Security policies
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/cloud-workload-security/guides/configure-policies/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Keep R2 buckets private
  talorh.cloudflare.zero_trust_cws_policy:
    account_id: Example Bank
    name: r2-no-public-access
    filter: application.name == "Cloudflare" and application.service == "r2" and application.operation ==
      "r2-put-bucket-public-policy"
    entrypoint: valid
    rego_source: |
      package policy.r2_no_public_access

      default valid := false

      valid if {
        input.http.request.body.enabled == false
      }
    state: present
  register: no_public_buckets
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
    entrypoint:
      description:
        - The Rego rule that says whether a request passes, which is V(valid).
      returned: when Cloudflare returns it
      type: str
    filter:
      description:
        - The expression that chooses the requests to check.
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - Server-assigned UUID.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name of the policy.
      returned: when Cloudflare returns it
      type: str
    package_path:
      description:
        - Dotted path derived from rego_source. Begins with policy. and is unique per account.
      returned: when Cloudflare returns it
      type: str
    rego_source:
      description:
        - The Rego source. Its package has to start with V(policy.).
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
    "name": "zero_trust_cws_policy",
    "fields": {"description": {}, "entrypoint": {}, "filter": {}, "name": {}, "rego_source": {}, "tags": {"map": True}},
    "create": ["POST", "/accounts/{account_id}/cws/policies"],
    "read": ["GET", "/accounts/{account_id}/cws/policies/{id}"],
    "update": ["PUT", "/accounts/{account_id}/cws/policies/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/cws/policies/{id}"],
    "list": "/accounts/{account_id}/cws/policies",
    "match": ["name"],
    "required": ["entrypoint", "filter", "name", "rego_source"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "description": dict(type="str"),
    "entrypoint": dict(type="str"),
    "filter": dict(type="str"),
    "name": dict(type="str"),
    "rego_source": dict(type="str"),
    "tags": dict(type="dict"),
    "match_on": dict(
        type="list", elements="str", choices=["entrypoint", "filter", "name", "rego_source"], default=["name"]
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
