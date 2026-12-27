#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_tunnel_warp_connector
short_description: Manage Cloudflare WARP Connector tunnels
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates tunnels for WARP Connector, which joins whole networks together in both directions.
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
      - The ID of an existing WARP Connector tunnel.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  ha:
    description:
      - Whether several connectors share the tunnel.
      - Can't be changed on an existing object. See O(recreate).
    type: bool
  name:
    description:
      - The name of the tunnel.
      - Required when the object doesn't exist yet.
    type: str
  tunnel_secret:
    description:
      - The secret of the tunnel, at least 32 bytes in Base64. Cloudflare makes one when you leave it out.
    type: str
  include_token:
    description:
      - Whether to return the token that the connector starts with. Set V(no_log=true) on the task.
      - Cloudflare uses V(false) if you never set it.
    type: bool
    default: false
  match_on:
    description:
      - The options that identify an existing WARP Connector tunnel when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
    default:
      - name
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
  update_secrets:
    description:
      - When to send values that Cloudflare doesn't show again, such as passwords and keys.
      - With V(on_create) they are sent when the object is created, and may be sent along with other changes.
      - With V(always) they are sent on every run, which always reports a change.
    type: str
    choices:
      - on_create
      - always
    default: on_create
  state:
    description:
      - Whether the WARP Connector tunnel should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - 'The API token needs the C(Cloudflare One Connector: WARP Write) permission.'
seealso:
  - name: Cloudflare documentation for WARP Connector tunnels
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-mesh/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Create a tunnel for the branch office
  talorh.cloudflare.zero_trust_tunnel_warp_connector:
    account_id: Example Bank
    name: melbourne-branch
    include_token: true
    state: present
  no_log: true
  register: melbourne_branch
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
    account_tag:
      description:
        - Cloudflare account ID.
      returned: when Cloudflare returns it
      type: str
      sample: 699d98642c564d2e855e9661899b7252
    connections:
      description:
        - The Cloudflare Tunnel connections between your origin and Cloudflare's edge.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        client_id:
          description:
            - UUID of the Cloudflare Tunnel connector.
          returned: when Cloudflare returns it
          type: str
        client_version:
          description:
            - The cloudflared version used to establish this connection.
          returned: when Cloudflare returns it
          type: str
        colo_name:
          description:
            - The Cloudflare data center used for this connection.
          returned: when Cloudflare returns it
          type: str
        id:
          description:
            - UUID of the Cloudflare Tunnel connection.
          returned: when Cloudflare returns it
          type: str
        is_pending_reconnect:
          description:
            - Cloudflare continues to track connections for several minutes after they disconnect. This is an
              optimization to improve latency and reliability of reconnecting. If V(true), the connection has
              disconnected but is still being tracked. If V(false), the connection is actively serving
              traffic.
          returned: when Cloudflare returns it
          type: bool
        opened_at:
          description:
            - Timestamp of when the connection was established.
          returned: when Cloudflare returns it
          type: str
        origin_ip:
          description:
            - The public IP address of the host running cloudflared.
          returned: when Cloudflare returns it
          type: str
        uuid:
          description:
            - UUID of the Cloudflare Tunnel connection.
          returned: when Cloudflare returns it
          type: str
    conns_active_at:
      description:
        - Timestamp of when the tunnel established at least one connection to Cloudflare's edge. If V(null),
          the tunnel is inactive.
      returned: when Cloudflare returns it
      type: str
      sample: '2009-11-10T23:00:00Z'
    conns_inactive_at:
      description:
        - Timestamp of when the tunnel became inactive (no connections to Cloudflare's edge). If V(null), the
          tunnel is active.
      returned: when Cloudflare returns it
      type: str
      sample: '2009-11-10T23:00:00Z'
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
    ha:
      description:
        - Whether several connectors share the tunnel.
      returned: when Cloudflare returns it
      type: bool
    id:
      description:
        - UUID of the tunnel.
      returned: when Cloudflare returns it
      type: str
      sample: f70ff985-a4ef-4643-bbbc-4a0ed4fc8415
    metadata:
      description:
        - Metadata associated with the tunnel.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name of the tunnel.
      returned: when Cloudflare returns it
      type: str
      sample: blog
    status:
      description:
        - The status of the tunnel. Valid values are V(inactive) (tunnel has never been run), V(degraded)
          (tunnel is active and able to serve traffic but in an unhealthy state), V(healthy) (tunnel is active
          and able to serve traffic), or V(down) (tunnel can not serve traffic as it has no connections to the
          Cloudflare Edge).
      returned: when Cloudflare returns it
      type: str
      sample: healthy
    tun_type:
      description:
        - The type of tunnel.
      returned: when Cloudflare returns it
      type: str
      sample: cfd_tunnel
    tunnel_secret:
      description:
        - The secret of the tunnel, at least 32 bytes in Base64. Cloudflare makes one when you leave it out.
      returned: when Cloudflare returns it
      type: str
    include_token:
      description:
        - Whether to return the token that the connector starts with. Set V(no_log=true) on the task.
      returned: when Cloudflare returns it
      type: bool
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.zero_trust import Tunnel
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "zero_trust_tunnel_warp_connector",
    "fields": {"ha": {"hidden": True}, "name": {}, "tunnel_secret": {"secret": True}},
    "create": ["POST", "/accounts/{account_id}/warp_connector"],
    "read": ["GET", "/accounts/{account_id}/warp_connector/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/warp_connector/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/warp_connector/{id}"],
    "list": "/accounts/{account_id}/warp_connector",
    "match": ["name"],
    "query": {"name": "name"},
    "required": ["name"],
    "immutable": ["ha"],
    "dead": {"deleted_at": ["*"]},
    "list_query": {"is_deleted": False},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "ha": dict(type="bool"),
    "name": dict(type="str"),
    "tunnel_secret": dict(type="str", no_log=True),
    "include_token": dict(type="bool", default=False),
    "match_on": dict(type="list", elements="str", choices=["name"], default=["name"]),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=Tunnel)


if __name__ == "__main__":
    main()
