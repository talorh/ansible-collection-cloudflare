#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_tunnel_cloudflared_route
short_description: Manage Cloudflare private network routes
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Sends traffic for a private network through a tunnel, for people who use the Cloudflare One Client.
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
      - The ID of an existing route.
      - You only need it to change O(network) and O(virtual_network_id), or when more than one object matches
        O(match_on).
    type: str
  comment:
    description:
      - Optional remark describing the route.
    type: str
  network:
    description:
      - The private network, such as V(10.20.0.0/16).
      - Required when the object doesn't exist yet.
    type: str
  tunnel_id:
    description:
      - The ID or name of the tunnel.
      - Required when the object doesn't exist yet.
    type: str
  virtual_network_id:
    description:
      - The ID or name of the virtual network. The default is your default virtual network.
    type: str
  match_on:
    description:
      - The options that identify an existing route when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - network
      - tunnel_id
      - virtual_network_id
    default:
      - network
      - virtual_network_id
  state:
    description:
      - Whether the route should exist.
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
  - name: Cloudflare documentation for private network routes
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/networks/routes/add-routes/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Reach the data centre through the tunnel
  talorh.cloudflare.zero_trust_tunnel_cloudflared_route:
    account_id: Example Bank
    network: 10.20.0.0/16
    tunnel_id: '{{ sydney_tunnel.id }}'
    comment: Sydney data centre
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
        - Optional remark describing the route.
      returned: when Cloudflare returns it
      type: str
      sample: Example comment for this route.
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
        - UUID of the route.
      returned: when Cloudflare returns it
      type: str
      sample: f70ff985-a4ef-4643-bbbc-4a0ed4fc8415
    network:
      description:
        - The private network, such as V(10.20.0.0/16).
      returned: when Cloudflare returns it
      type: str
      sample: 172.16.0.0/16
    tunnel_id:
      description:
        - The ID of the tunnel.
      returned: when Cloudflare returns it
      type: str
      sample: f70ff985-a4ef-4643-bbbc-4a0ed4fc8415
    virtual_network_id:
      description:
        - The ID of the virtual network. The default is your default virtual network.
      returned: when Cloudflare returns it
      type: str
      sample: f70ff985-a4ef-4643-bbbc-4a0ed4fc8415
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_tunnel_cloudflared_route",
    "fields": {
        "comment": {},
        "network": {},
        "tunnel_id": {"ref": "tunnel"},
        "virtual_network_id": {"ref": "virtual_network"},
    },
    "create": ["POST", "/accounts/{account_id}/teamnet/routes"],
    "read": ["GET", "/accounts/{account_id}/teamnet/routes/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/teamnet/routes/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/teamnet/routes/{id}"],
    "list": "/accounts/{account_id}/teamnet/routes",
    "match": ["network", "virtual_network_id"],
    "required": ["network", "tunnel_id"],
    "dead": {"deleted_at": ["*"]},
    "list_query": {"is_deleted": False},
    "targets": {
        "tunnel": {
            "label": "tunnel",
            "list": "/accounts/{account_id}/tunnels",
            "name": "name",
            "id": "id",
            "list_query": {"is_deleted": False},
            "dead": {"deleted_at": ["*"]},
        },
        "virtual_network": {
            "label": "virtual network",
            "list": "/accounts/{account_id}/teamnet/virtual_networks",
            "name": "name",
            "id": "id",
            "list_query": {"is_deleted": False},
            "dead": {"deleted_at": ["*"]},
        },
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "comment": dict(type="str"),
    "network": dict(type="str"),
    "tunnel_id": dict(type="str"),
    "virtual_network_id": dict(type="str"),
    "match_on": dict(
        type="list",
        elements="str",
        choices=["network", "tunnel_id", "virtual_network_id"],
        default=["network", "virtual_network_id"],
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
