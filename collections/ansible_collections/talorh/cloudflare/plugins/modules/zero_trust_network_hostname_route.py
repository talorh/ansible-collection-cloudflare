#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_network_hostname_route
short_description: Manage Cloudflare private hostname routes
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Sends traffic for a private hostname through a tunnel, whatever its address is.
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
      - The ID of an existing hostname route.
      - You only need it to change O(hostname), or when more than one object matches O(match_on).
    type: str
  comment:
    description:
      - An optional description of the hostname route.
    type: str
  hostname:
    description:
      - The private hostname.
      - Required when the object doesn't exist yet.
    type: str
  tunnel_id:
    description:
      - The ID or name of the tunnel.
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing hostname route when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - hostname
      - tunnel_id
    default:
      - hostname
  state:
    description:
      - Whether the hostname route should exist.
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
  - name: Cloudflare documentation for private hostname routes
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/networks/routes/add-routes/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Reach the wiki by name
  talorh.cloudflare.zero_trust_network_hostname_route:
    account_id: Example Bank
    hostname: wiki.example.internal
    tunnel_id: '{{ sydney_tunnel.id }}'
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
        - An optional description of the hostname route.
      returned: when Cloudflare returns it
      type: str
      sample: example comment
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
    hostname:
      description:
        - The private hostname.
      returned: when Cloudflare returns it
      type: str
      sample: office-1.local
    id:
      description:
        - The hostname route ID.
      returned: when Cloudflare returns it
      type: str
      sample: f70ff985-a4ef-4643-bbbc-4a0ed4fc8415
    tun_type:
      description:
        - The type of tunnel.
      returned: when Cloudflare returns it
      type: str
    tunnel_id:
      description:
        - The ID of the tunnel.
      returned: when Cloudflare returns it
      type: str
      sample: f70ff985-a4ef-4643-bbbc-4a0ed4fc8415
    tunnel_name:
      description:
        - A user-friendly name for a tunnel.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_network_hostname_route",
    "fields": {"comment": {}, "hostname": {"nocase": True}, "tunnel_id": {"ref": "tunnel"}},
    "create": ["POST", "/accounts/{account_id}/zerotrust/routes/hostname"],
    "read": ["GET", "/accounts/{account_id}/zerotrust/routes/hostname/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/zerotrust/routes/hostname/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/zerotrust/routes/hostname/{id}"],
    "list": "/accounts/{account_id}/zerotrust/routes/hostname",
    "match": ["hostname"],
    "required": ["hostname", "tunnel_id"],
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
        }
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "comment": dict(type="str"),
    "hostname": dict(type="str"),
    "tunnel_id": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["hostname", "tunnel_id"], default=["hostname"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
