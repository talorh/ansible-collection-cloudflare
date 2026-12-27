#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: magic_transit_site_wan
short_description: Manage Cloudflare site WANs
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Sets up an internet connection at a Cloudflare WAN site.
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
      - The ID of an existing WAN.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  site_id:
    description:
      - The ID or name of the site.
    type: str
    required: true
  health_check_rate:
    description:
      - Magic WAN health check rate for tunnels created on this link. The default value is V(mid).
    type: str
    choices:
      - low
      - mid
      - high
  load_balance_inner_flows:
    description:
      - The load balance inner flows.
      - Cloudflare uses V(true) if you never set it.
    type: bool
  name:
    description:
      - The name of the WAN.
    type: str
  physport:
    description:
      - The physical port on the appliance.
      - Required when the object doesn't exist yet.
    type: int
  priority:
    description:
      - The priority.
    type: int
  provisioned_download_kbps:
    description:
      - Provisioned download rate of the WAN circuit in kilobits per second.
      - Between 1 and 1000000000.
    type: int
  provisioned_upload_kbps:
    description:
      - Provisioned upload rate of the WAN circuit in kilobits per second.
      - Between 1 and 1000000000.
    type: int
  static_addressing:
    description:
      - The address of the connection. Leave it out to use DHCP.
    type: dict
    suboptions:
      address:
        description:
          - A valid CIDR notation representing an IP range.
        type: str
        required: true
      gateway_address:
        description:
          - A valid IPv4 address.
        type: str
        required: true
      secondary_address:
        description:
          - A valid CIDR notation representing an IP range.
        type: str
      secondary_gateway_address:
        description:
          - Gateway address for the secondary connector of a high availability site.
        type: str
  vlan_tag:
    description:
      - The VLAN ID. Use 0 for untagged traffic.
    type: int
  match_on:
    description:
      - The options that identify an existing WAN when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - health_check_rate
      - name
      - physport
      - priority
      - provisioned_download_kbps
      - provisioned_upload_kbps
      - vlan_tag
    default:
      - name
  state:
    description:
      - Whether the WAN should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Magic WAN Write) permission.
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for site WANs
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-wan/configuration/appliance/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Set up the main internet connection
  talorh.cloudflare.magic_transit_site_wan:
    account_id: Example Bank
    site_id: '{{ brisbane.id }}'
    name: primary
    physport: 1
    vlan_tag: 0
    priority: 0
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
        - Identifier.
      returned: when Cloudflare returns it
      type: str
    health_check_rate:
      description:
        - Magic WAN health check rate for tunnels created on this link. The default value is V(mid).
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
    load_balance_inner_flows:
      description:
        - The load balance inner flows.
      returned: when Cloudflare returns it
      type: bool
    name:
      description:
        - The name of the WAN.
      returned: when Cloudflare returns it
      type: str
    physport:
      description:
        - The physical port on the appliance.
      returned: when Cloudflare returns it
      type: int
    priority:
      description:
        - The priority.
      returned: when Cloudflare returns it
      type: int
    provisioned_download_kbps:
      description:
        - Provisioned download rate of the WAN circuit in kilobits per second.
      returned: when Cloudflare returns it
      type: int
    provisioned_upload_kbps:
      description:
        - Provisioned upload rate of the WAN circuit in kilobits per second.
      returned: when Cloudflare returns it
      type: int
    static_addressing:
      description:
        - The address of the connection. Leave it out to use DHCP.
      returned: when Cloudflare returns it
      type: dict
      contains:
        address:
          description:
            - A valid CIDR notation representing an IP range.
          returned: when Cloudflare returns it
          type: str
        gateway_address:
          description:
            - A valid IPv4 address.
          returned: when Cloudflare returns it
          type: str
        secondary_address:
          description:
            - A valid CIDR notation representing an IP range.
          returned: when Cloudflare returns it
          type: str
        secondary_gateway_address:
          description:
            - Gateway address for the secondary connector of a high availability site.
          returned: when Cloudflare returns it
          type: str
    vlan_tag:
      description:
        - The VLAN ID. Use 0 for untagged traffic.
      returned: when Cloudflare returns it
      type: int
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "magic_transit_site_wan",
    "fields": {
        "health_check_rate": {"nocase": True},
        "load_balance_inner_flows": {},
        "name": {},
        "physport": {},
        "priority": {},
        "provisioned_download_kbps": {},
        "provisioned_upload_kbps": {},
        "static_addressing": {
            "fields": {"address": {}, "gateway_address": {}, "secondary_address": {}, "secondary_gateway_address": {}}
        },
        "vlan_tag": {},
    },
    "create": ["POST", "/accounts/{account_id}/magic/sites/{site_id}/wans"],
    "read": ["GET", "/accounts/{account_id}/magic/sites/{site_id}/wans/{id}"],
    "update": ["PUT", "/accounts/{account_id}/magic/sites/{site_id}/wans/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/magic/sites/{site_id}/wans/{id}"],
    "list": "/accounts/{account_id}/magic/sites/{site_id}/wans",
    "match": ["name"],
    "required": ["physport"],
    "defaults": {"health_check_rate": "mid", "load_balance_inner_flows": True},
    "path_refs": {"site_id": "site"},
    "targets": {"site": {"label": "site", "list": "/accounts/{account_id}/magic/sites", "name": "name", "id": "id"}},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "site_id": dict(type="str", required=True),
    "health_check_rate": dict(type="str", choices=["low", "mid", "high"]),
    "load_balance_inner_flows": dict(type="bool"),
    "name": dict(type="str"),
    "physport": dict(type="int"),
    "priority": dict(type="int"),
    "provisioned_download_kbps": dict(type="int"),
    "provisioned_upload_kbps": dict(type="int"),
    "static_addressing": dict(
        type="dict",
        options={
            "address": dict(type="str", required=True),
            "gateway_address": dict(type="str", required=True),
            "secondary_address": dict(type="str"),
            "secondary_gateway_address": dict(type="str"),
        },
    ),
    "vlan_tag": dict(type="int"),
    "match_on": dict(
        type="list",
        elements="str",
        choices=[
            "health_check_rate",
            "name",
            "physport",
            "priority",
            "provisioned_download_kbps",
            "provisioned_upload_kbps",
            "vlan_tag",
        ],
        default=["name"],
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
