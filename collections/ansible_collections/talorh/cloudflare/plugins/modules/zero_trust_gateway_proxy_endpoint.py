#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_gateway_proxy_endpoint
short_description: Manage Cloudflare Gateway proxy endpoints
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates proxy servers for browsers on devices without the Cloudflare One Client.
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
      - The ID of an existing proxy endpoint.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  ips:
    description:
      - The addresses that can use the endpoint.
    type: list
    elements: str
  kind:
    description:
      - The proxy endpoint kind.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - ip
      - identity
  name:
    description:
      - The name of the endpoint.
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing proxy endpoint when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - kind
      - name
    default:
      - name
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
  state:
    description:
      - Whether the proxy endpoint should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Zero Trust Write) permission.
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for Gateway proxy endpoints
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/networks/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Create a proxy for the Sydney office
  talorh.cloudflare.zero_trust_gateway_proxy_endpoint:
    account_id: Example Bank
    name: Sydney office
    ips:
      - 192.0.2.1/32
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
        - Specify the Cloudflare account identifier.
      returned: when Cloudflare returns it
      type: str
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - The ID.
      returned: when Cloudflare returns it
      type: str
    ips:
      description:
        - The addresses that can use the endpoint.
      returned: when Cloudflare returns it
      type: list
      elements: str
    kind:
      description:
        - The proxy endpoint kind.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name of the endpoint.
      returned: when Cloudflare returns it
      type: str
    subdomain:
      description:
        - Specify the subdomain to use as the destination in the proxy client.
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
    "name": "zero_trust_gateway_proxy_endpoint",
    "fields": {"ips": {"unordered": True}, "kind": {"nocase": True}, "name": {}},
    "create": ["POST", "/accounts/{account_id}/gateway/proxy_endpoints"],
    "read": ["GET", "/accounts/{account_id}/gateway/proxy_endpoints/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/gateway/proxy_endpoints/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/gateway/proxy_endpoints/{id}"],
    "list": "/accounts/{account_id}/gateway/proxy_endpoints",
    "match": ["name"],
    "required": ["name"],
    "immutable": ["kind"],
    "missing": [2002],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "ips": dict(type="list", elements="str"),
    "kind": dict(type="str", choices=["ip", "identity"]),
    "name": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["kind", "name"], default=["name"]),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
