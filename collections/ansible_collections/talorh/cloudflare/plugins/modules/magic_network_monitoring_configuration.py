#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: magic_network_monitoring_configuration
short_description: Manage Cloudflare Network Flow configuration
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Tells Network Flow, which used to be called Magic Network Monitoring, which routers send it flow data.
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
  default_sampling:
    description:
      - How your routers sample packets, as one packet in this many.
      - Cloudflare uses V(1) if you never set it.
    type: float
  name:
    description:
      - A name for the configuration.
      - Required when the object doesn't exist yet.
    type: str
  router_ips:
    description:
      - The public addresses of the routers that send flow data. The API refuses private and reserved
        addresses.
    type: list
    elements: str
  warp_devices:
    description:
      - The WARP devices.
    type: list
    elements: dict
    suboptions:
      id:
        description:
          - Unique identifier for the warp device.
        type: str
        required: true
      name:
        description:
          - Name of the warp device.
        type: str
        required: true
      router_ip:
        description:
          - IPv4 CIDR of the router sourcing flow data associated with this warp device. Only /32 addresses
            are currently supported.
        type: str
        required: true
  state:
    description:
      - Whether the Network Flow configuration should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Magic Network Monitoring Config Write) permission.
seealso:
  - name: Cloudflare documentation for Network Flow configuration
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/network-flow/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Accept flow data from two routers
  talorh.cloudflare.magic_network_monitoring_configuration:
    account_id: Example Bank
    name: Example Bank
    default_sampling: 1000
    router_ips:
      - 198.51.100.1
      - 198.51.100.2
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
        - The account ID.
      returned: when Cloudflare returns it
      type: str
    default_sampling:
      description:
        - How your routers sample packets, as one packet in this many.
      returned: when Cloudflare returns it
      type: float
    name:
      description:
        - A name for the configuration.
      returned: when Cloudflare returns it
      type: str
      sample: cloudflare user's account
    router_ips:
      description:
        - The public addresses of the routers that send flow data. The API refuses private and reserved
          addresses.
      returned: when Cloudflare returns it
      type: list
      elements: str
    warp_devices:
      description:
        - The WARP devices.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        id:
          description:
            - Unique identifier for the warp device.
          returned: when Cloudflare returns it
          type: str
        name:
          description:
            - Name of the warp device.
          returned: when Cloudflare returns it
          type: str
        router_ip:
          description:
            - IPv4 CIDR of the router sourcing flow data associated with this warp device. Only /32 addresses
              are currently supported.
          returned: when Cloudflare returns it
          type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "magic_network_monitoring_configuration",
    "fields": {
        "default_sampling": {},
        "name": {},
        "router_ips": {"unordered": True},
        "warp_devices": {"unordered": True, "fields": {"id": {}, "name": {}, "router_ip": {}}},
    },
    "create": ["POST", "/accounts/{account_id}/mnm/config"],
    "read": ["GET", "/accounts/{account_id}/mnm/config"],
    "update": ["PUT", "/accounts/{account_id}/mnm/config"],
    "delete": ["DELETE", "/accounts/{account_id}/mnm/config"],
    "required": ["name"],
    "defaults": {"default_sampling": 1},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "default_sampling": dict(type="float"),
    "name": dict(type="str"),
    "router_ips": dict(type="list", elements="str"),
    "warp_devices": dict(
        type="list",
        elements="dict",
        options={
            "id": dict(type="str", required=True),
            "name": dict(type="str", required=True),
            "router_ip": dict(type="str", required=True),
        },
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
