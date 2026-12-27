#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_cws_domain_acl
short_description: Manage Cloudflare Cloud Workload Security domain lists
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Chooses which domains your workloads can reach.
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
      - The ID of an existing domain list.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  default_action:
    description:
      - What to do with a domain that isn't in the list.
      - Required when the object doesn't exist yet.
    type: str
    choices:
      - ALLOW
      - BLOCK
  entries:
    description:
      - Every domain in the list.
      - Required when the object doesn't exist yet.
    type: list
    elements: dict
    suboptions:
      action:
        description:
          - Per-domain decision overriding the parent ACL's default_action.
        type: str
        choices:
          - ALLOW
          - BLOCK
        required: true
      domain:
        description:
          - The domain. Start it with a dot, as in V(.example.com), to include its subdomains.
        type: str
        required: true
  name:
    description:
      - The name of the list.
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing domain list when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - default_action
      - name
    default:
      - name
  state:
    description:
      - Whether the domain list should exist.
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
  - name: Cloudflare documentation for Cloud Workload Security domain lists
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/cloud-workload-security/guides/manage-traffic-scope/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Only allow the cloud APIs we use
  talorh.cloudflare.zero_trust_cws_domain_acl:
    account_id: Example Bank
    name: cloud-apis
    default_action: BLOCK
    entries:
      - domain: .amazonaws.com
        action: ALLOW
      - domain: api.cloudflare.com
        action: ALLOW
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
    default_action:
      description:
        - What to do with a domain that isn't in the list.
      returned: when Cloudflare returns it
      type: str
    entries:
      description:
        - Every domain in the list.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        action:
          description:
            - Per-domain decision overriding the parent ACL's default_action.
          returned: when Cloudflare returns it
          type: str
        domain:
          description:
            - The domain. Start it with a dot, as in V(.example.com), to include its subdomains.
          returned: when Cloudflare returns it
          type: str
    id:
      description:
        - Server-assigned UUID.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name of the list.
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
    "name": "zero_trust_cws_domain_acl",
    "fields": {
        "default_action": {"nocase": True},
        "entries": {"unordered": True, "fields": {"action": {"nocase": True}, "domain": {}}},
        "name": {},
    },
    "create": ["POST", "/accounts/{account_id}/cws/domain-acls"],
    "read": ["GET", "/accounts/{account_id}/cws/domain-acls/{id}"],
    "update": ["PUT", "/accounts/{account_id}/cws/domain-acls/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/cws/domain-acls/{id}"],
    "list": "/accounts/{account_id}/cws/domain-acls",
    "match": ["name"],
    "required": ["default_action", "entries", "name"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "default_action": dict(type="str", choices=["ALLOW", "BLOCK"]),
    "entries": dict(
        type="list",
        elements="dict",
        options={
            "action": dict(type="str", choices=["ALLOW", "BLOCK"], required=True),
            "domain": dict(type="str", required=True),
        },
    ),
    "name": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["default_action", "name"], default=["name"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
