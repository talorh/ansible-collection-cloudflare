#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_tunnel_cloudflared_virtual_network
short_description: Manage Cloudflare virtual networks
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates virtual networks, which keep private networks with the same addresses apart.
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
      - The ID of an existing virtual network.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  comment:
    description:
      - Optional remark describing the virtual network.
    type: str
  is_default_network:
    description:
      - Whether routes use this virtual network when they don't name one.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  name:
    description:
      - The name of the virtual network.
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing virtual network when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
    default:
      - name
  state:
    description:
      - Whether the virtual network should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Cloudflare Tunnel Write) permission.
seealso:
  - name: Cloudflare documentation for virtual networks
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/networks/virtual-networks/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Create a virtual network for the staging environment
  talorh.cloudflare.zero_trust_tunnel_cloudflared_virtual_network:
    account_id: Example Bank
    name: staging
    comment: Same addresses as production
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
        - Cloudflare account ID.
      returned: when Cloudflare returns it
      type: str
    comment:
      description:
        - Optional remark describing the virtual network.
      returned: when Cloudflare returns it
      type: str
      sample: Staging VPC for data science
    created_at:
      description:
        - Timestamp of when the resource was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2021-01-25T18:22:34.317854Z'
    deleted_at:
      description:
        - Timestamp of when the resource was deleted. If V(null), the resource has not been deleted.
      returned: when Cloudflare returns it
      type: str
      sample: '2009-11-10T23:00:00.000000Z'
    id:
      description:
        - UUID of the virtual network.
      returned: when Cloudflare returns it
      type: str
      sample: f70ff985-a4ef-4643-bbbc-4a0ed4fc8415
    is_default_network:
      description:
        - Whether routes use this virtual network when they don't name one.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    name:
      description:
        - The name of the virtual network.
      returned: when Cloudflare returns it
      type: str
      sample: us-east-1-vpc
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_tunnel_cloudflared_virtual_network",
    "fields": {"comment": {}, "is_default_network": {}, "name": {}},
    "create": ["POST", "/accounts/{account_id}/teamnet/virtual_networks"],
    "read": ["GET", "/accounts/{account_id}/teamnet/virtual_networks/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/teamnet/virtual_networks/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/teamnet/virtual_networks/{id}"],
    "list": "/accounts/{account_id}/teamnet/virtual_networks",
    "match": ["name"],
    "query": {"name": "name"},
    "required": ["name"],
    "defaults": {"is_default_network": False},
    "dead": {"deleted_at": ["*"]},
    "list_query": {"is_deleted": False},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "comment": dict(type="str"),
    "is_default_network": dict(type="bool"),
    "name": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["name"], default=["name"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
