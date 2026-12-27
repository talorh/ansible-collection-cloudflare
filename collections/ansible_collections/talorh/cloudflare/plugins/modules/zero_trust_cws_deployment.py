#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_cws_deployment
short_description: Manage Cloudflare Cloud Workload Security deployments
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates the settings that a group of C(cws-proxy) servers loads, with the policies to apply.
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
      - The ID of an existing deployment.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  basic_auth_credential_ids:
    description:
      - The IDs or names of the credentials that can use the proxy.
      - Required when the object doesn't exist yet.
    type: list
    elements: str
  default_mode:
    description:
      - What to do with a request that no policy matches.
      - Required when the object doesn't exist yet.
    type: str
    choices:
      - ALLOW
      - BLOCK
  description:
    description:
      - Optional free-form description.
    type: str
  domain_acl_id:
    description:
      - The ID or name of the list of domains the proxy can reach.
    type: str
  name:
    description:
      - The name of the deployment.
      - Required when the object doesn't exist yet.
    type: str
  on_error_action:
    description:
      - What to do when a policy can't be checked.
      - Cloudflare uses V(BLOCK) if you never set it.
    type: str
    choices:
      - BLOCK
      - SKIP
  policy_set_ids:
    description:
      - The IDs or names of the policy sets to apply.
      - Required when the object doesn't exist yet.
    type: list
    elements: str
  rego_raise_error:
    description:
      - Whether OPA builtin failures are raised as runtime evaluation errors. Omit to use the default true
        value.
    type: bool
  tags:
    description:
      - Tags to attach. Keys are limited to 256 UTF-8 bytes and values to 1024 UTF-8 bytes.
    type: dict
  match_on:
    description:
      - The options that identify an existing deployment when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - default_mode
      - domain_acl_id
      - name
      - on_error_action
    default:
      - name
  state:
    description:
      - Whether the deployment should exist.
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
  - name: Cloudflare documentation for Cloud Workload Security deployments
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/cloud-workload-security/get-started/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Create a deployment for the build servers
  talorh.cloudflare.zero_trust_cws_deployment:
    account_id: Example Bank
    name: build-servers
    default_mode: ALLOW
    policy_set_ids:
      - '{{ private_buckets.id }}'
    basic_auth_credential_ids:
      - '{{ ci_runner.id }}'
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
    basic_auth_credential_ids:
      description:
        - The IDs of the credentials that can use the proxy.
      returned: when Cloudflare returns it
      type: list
      elements: str
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
    default_mode:
      description:
        - What to do with a request that no policy matches.
      returned: when Cloudflare returns it
      type: str
    description:
      description:
        - Optional free-form description.
      returned: when Cloudflare returns it
      type: str
    domain_acl_id:
      description:
        - The ID of the list of domains the proxy can reach.
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - Server-assigned UUID.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name of the deployment.
      returned: when Cloudflare returns it
      type: str
    on_error_action:
      description:
        - What to do when a policy can't be checked.
      returned: when Cloudflare returns it
      type: str
    policy_set_ids:
      description:
        - The IDs of the policy sets to apply.
      returned: when Cloudflare returns it
      type: list
      elements: str
    rego_raise_error:
      description:
        - Whether OPA builtin failures are raised as runtime evaluation errors. Omit to use the default true
          value.
      returned: when Cloudflare returns it
      type: bool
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
    "name": "zero_trust_cws_deployment",
    "fields": {
        "basic_auth_credential_ids": {"unordered": True, "ref": "cws_credential"},
        "default_mode": {"nocase": True},
        "description": {},
        "domain_acl_id": {"ref": "cws_domain_acl"},
        "name": {},
        "on_error_action": {"nocase": True},
        "policy_set_ids": {"unordered": True, "ref": "cws_policy_set"},
        "rego_raise_error": {},
        "tags": {"map": True},
    },
    "create": ["POST", "/accounts/{account_id}/cws/deployments"],
    "read": ["GET", "/accounts/{account_id}/cws/deployments/{id}"],
    "update": ["PUT", "/accounts/{account_id}/cws/deployments/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/cws/deployments/{id}"],
    "list": "/accounts/{account_id}/cws/deployments",
    "match": ["name"],
    "required": ["basic_auth_credential_ids", "default_mode", "name", "policy_set_ids"],
    "defaults": {"on_error_action": "BLOCK", "rego_raise_error": True},
    "targets": {
        "cws_credential": {
            "label": "credential",
            "list": "/accounts/{account_id}/cws/basic-auth-credentials",
            "name": "username",
            "id": "id",
        },
        "cws_domain_acl": {
            "label": "domain list",
            "list": "/accounts/{account_id}/cws/domain-acls",
            "name": "name",
            "id": "id",
        },
        "cws_policy_set": {
            "label": "policy set",
            "list": "/accounts/{account_id}/cws/policy-sets",
            "name": "name",
            "id": "id",
        },
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "basic_auth_credential_ids": dict(type="list", elements="str"),
    "default_mode": dict(type="str", choices=["ALLOW", "BLOCK"]),
    "description": dict(type="str"),
    "domain_acl_id": dict(type="str"),
    "name": dict(type="str"),
    "on_error_action": dict(type="str", choices=["BLOCK", "SKIP"]),
    "policy_set_ids": dict(type="list", elements="str"),
    "rego_raise_error": dict(type="bool"),
    "tags": dict(type="dict"),
    "match_on": dict(
        type="list",
        elements="str",
        choices=["default_mode", "domain_acl_id", "name", "on_error_action"],
        default=["name"],
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
