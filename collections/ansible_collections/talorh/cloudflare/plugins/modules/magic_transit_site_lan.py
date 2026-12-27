#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: magic_transit_site_lan
short_description: Manage Cloudflare site LANs
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Sets up a local network at a Cloudflare WAN site.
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
      - The ID of an existing LAN.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  site_id:
    description:
      - The ID or name of the site.
    type: str
    required: true
  bond_id:
    description:
      - The bond ID.
    type: int
  ha_link:
    description:
      - Mark true to use this LAN for HA probing. only works for site with HA turned on. only one LAN can be
        set as the ha_link.
      - Can't be changed on an existing object. See O(recreate).
    type: bool
  is_breakout:
    description:
      - Mark true to use this LAN for source-based breakout traffic.
    type: bool
  is_prioritized:
    description:
      - Mark true to use this LAN for source-based prioritized traffic.
    type: bool
  name:
    description:
      - The name of the LAN.
    type: str
  nat:
    description:
      - The nat.
    type: dict
    suboptions:
      static_prefix:
        description:
          - A valid CIDR notation representing an IP range.
        type: str
  physport:
    description:
      - The physical port on the appliance.
    type: int
  remote_subnets:
    description:
      - The remote subnets.
    type: list
    elements: dict
    suboptions:
      local_alias_prefix:
        description:
          - A valid CIDR notation representing an IP range.
        type: str
        required: true
      remote_prefix:
        description:
          - A valid CIDR notation representing an IP range.
        type: str
        required: true
  routed_subnets:
    description:
      - The routed subnets.
    type: list
    elements: dict
    suboptions:
      nat:
        description:
          - The nat.
        type: dict
        suboptions:
          static_prefix:
            description:
              - A valid CIDR notation representing an IP range.
            type: str
      next_hop:
        description:
          - A valid IPv4 address.
        type: str
        required: true
      prefix:
        description:
          - A valid CIDR notation representing an IP range.
        type: str
        required: true
  static_addressing:
    description:
      - If the site is not configured in high availability mode, this configuration is optional (if omitted,
        use DHCP). However, if in high availability mode, static_address is required along with secondary and
        virtual address.
    type: dict
    suboptions:
      address:
        description:
          - A valid CIDR notation representing an IP range.
        type: str
        required: true
      dhcp_relay:
        description:
          - The dhcp relay.
        type: dict
        suboptions:
          server_addresses:
            description:
              - List of DHCP server IPs.
            type: list
            elements: str
      dhcp_server:
        description:
          - The dhcp server.
        type: dict
        suboptions:
          dhcp_options:
            description:
              - Optional list of custom DHCP options to include in DHCP responses. Only valid when DHCP server
                is enabled.
            type: list
            elements: dict
            suboptions:
              code:
                description:
                  - DHCP option number (1-254). Options 0 and 255 are reserved by RFC 2132. Options 3, 6, and
                    51 are not allowed because they conflict with connector-managed configuration.
                type: int
                required: true
              type:
                description:
                  - 'The type of the option value. text: a string (max 255 bytes). hex: colon-separated hex
                    bytes (e.g. "01:04:aa:bb:cc", max 255 bytes). ip: an IPv4 address (e.g. "10.20.30.40").
                    byte: an unsigned integer 0-255 (1 byte). short: an unsigned integer 0-65535 (2 bytes).
                    integer: an unsigned integer 0-4294967295 (4 bytes).'
                type: str
                choices:
                  - text
                  - hex
                  - ip
                  - byte
                  - short
                  - integer
                required: true
              value:
                description:
                  - The option value, interpreted according to the type field.
                type: str
                required: true
          dhcp_pool_end:
            description:
              - A valid IPv4 address.
            type: str
          dhcp_pool_start:
            description:
              - A valid IPv4 address.
            type: str
          dns_server:
            description:
              - A valid IPv4 address.
              - Deprecated by Cloudflare. This attribute is deprecated.
            type: str
          dns_servers:
            description:
              - The DNS servers.
            type: list
            elements: str
          reservations:
            description:
              - Mapping of MAC addresses to IP addresses.
            type: dict
      secondary_address:
        description:
          - A valid CIDR notation representing an IP range.
        type: str
      virtual_address:
        description:
          - A valid CIDR notation representing an IP range.
        type: str
  vlan_tag:
    description:
      - The VLAN ID. Use 0 for untagged traffic.
    type: int
  match_on:
    description:
      - The options that identify an existing LAN when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - bond_id
      - name
      - physport
      - vlan_tag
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
      - Whether the LAN should exist.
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
  - name: Cloudflare documentation for site LANs
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-wan/configuration/appliance/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Set up the office LAN
  talorh.cloudflare.magic_transit_site_lan:
    account_id: Example Bank
    site_id: brisbane-branch
    name: office
    physport: 2
    vlan_tag: 0
    static_addressing:
      address: 10.30.0.1/24
      dhcp_server:
        dhcp_pool_start: 10.30.0.100
        dhcp_pool_end: 10.30.0.200
        dns_servers:
          - 10.30.0.1
    state: present
- name: Set up a separate LAN for printers
  talorh.cloudflare.magic_transit_site_lan:
    account_id: Example Bank
    site_id: brisbane-branch
    name: printers
    physport: 3
    vlan_tag: 20
    static_addressing:
      address: 10.30.20.1/24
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
    bond_id:
      description:
        - The bond ID.
      returned: when Cloudflare returns it
      type: int
    ha_link:
      description:
        - Mark true to use this LAN for HA probing. only works for site with HA turned on. only one LAN can be
          set as the ha_link.
      returned: when Cloudflare returns it
      type: bool
    id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
    is_breakout:
      description:
        - Mark true to use this LAN for source-based breakout traffic.
      returned: when Cloudflare returns it
      type: bool
    is_prioritized:
      description:
        - Mark true to use this LAN for source-based prioritized traffic.
      returned: when Cloudflare returns it
      type: bool
    name:
      description:
        - The name of the LAN.
      returned: when Cloudflare returns it
      type: str
    nat:
      description:
        - The nat.
      returned: when Cloudflare returns it
      type: dict
      contains:
        static_prefix:
          description:
            - A valid CIDR notation representing an IP range.
          returned: when Cloudflare returns it
          type: str
    physport:
      description:
        - The physical port on the appliance.
      returned: when Cloudflare returns it
      type: int
    remote_subnets:
      description:
        - The remote subnets.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        local_alias_prefix:
          description:
            - A valid CIDR notation representing an IP range.
          returned: when Cloudflare returns it
          type: str
        remote_prefix:
          description:
            - A valid CIDR notation representing an IP range.
          returned: when Cloudflare returns it
          type: str
    routed_subnets:
      description:
        - The routed subnets.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        nat:
          description:
            - The nat.
          returned: when Cloudflare returns it
          type: dict
          contains:
            static_prefix:
              description:
                - A valid CIDR notation representing an IP range.
              returned: when Cloudflare returns it
              type: str
        next_hop:
          description:
            - A valid IPv4 address.
          returned: when Cloudflare returns it
          type: str
        prefix:
          description:
            - A valid CIDR notation representing an IP range.
          returned: when Cloudflare returns it
          type: str
    static_addressing:
      description:
        - If the site is not configured in high availability mode, this configuration is optional (if omitted,
          use DHCP). However, if in high availability mode, static_address is required along with secondary
          and virtual address.
      returned: when Cloudflare returns it
      type: dict
      contains:
        address:
          description:
            - A valid CIDR notation representing an IP range.
          returned: when Cloudflare returns it
          type: str
        dhcp_relay:
          description:
            - The dhcp relay.
          returned: when Cloudflare returns it
          type: dict
          contains:
            server_addresses:
              description:
                - List of DHCP server IPs.
              returned: when Cloudflare returns it
              type: list
              elements: str
        dhcp_server:
          description:
            - The dhcp server.
          returned: when Cloudflare returns it
          type: dict
          contains:
            dhcp_options:
              description:
                - Optional list of custom DHCP options to include in DHCP responses. Only valid when DHCP
                  server is enabled.
              returned: when Cloudflare returns it
              type: list
              elements: dict
              contains:
                code:
                  description:
                    - DHCP option number (1-254). Options 0 and 255 are reserved by RFC 2132. Options 3, 6,
                      and 51 are not allowed because they conflict with connector-managed configuration.
                  returned: when Cloudflare returns it
                  type: int
                type:
                  description:
                    - 'The type of the option value. text: a string (max 255 bytes). hex: colon-separated hex
                      bytes (e.g. "01:04:aa:bb:cc", max 255 bytes). ip: an IPv4 address (e.g. "10.20.30.40").
                      byte: an unsigned integer 0-255 (1 byte). short: an unsigned integer 0-65535 (2 bytes).
                      integer: an unsigned integer 0-4294967295 (4 bytes).'
                  returned: when Cloudflare returns it
                  type: str
                value:
                  description:
                    - The option value, interpreted according to the type field.
                  returned: when Cloudflare returns it
                  type: str
            dhcp_pool_end:
              description:
                - A valid IPv4 address.
              returned: when Cloudflare returns it
              type: str
            dhcp_pool_start:
              description:
                - A valid IPv4 address.
              returned: when Cloudflare returns it
              type: str
            dns_server:
              description:
                - A valid IPv4 address.
              returned: when Cloudflare returns it
              type: str
            dns_servers:
              description:
                - The DNS servers.
              returned: when Cloudflare returns it
              type: list
              elements: str
            reservations:
              description:
                - Mapping of MAC addresses to IP addresses.
              returned: when Cloudflare returns it
              type: dict
        secondary_address:
          description:
            - A valid CIDR notation representing an IP range.
          returned: when Cloudflare returns it
          type: str
        virtual_address:
          description:
            - A valid CIDR notation representing an IP range.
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
    "name": "magic_transit_site_lan",
    "fields": {
        "bond_id": {},
        "ha_link": {},
        "is_breakout": {},
        "is_prioritized": {},
        "name": {},
        "nat": {"fields": {"static_prefix": {}}},
        "physport": {},
        "remote_subnets": {"fields": {"local_alias_prefix": {}, "remote_prefix": {}}},
        "routed_subnets": {
            "unordered": True,
            "fields": {"nat": {"fields": {"static_prefix": {}}}, "next_hop": {}, "prefix": {}},
        },
        "static_addressing": {
            "fields": {
                "address": {},
                "dhcp_relay": {"fields": {"server_addresses": {}}},
                "dhcp_server": {
                    "fields": {
                        "dhcp_options": {"fields": {"code": {}, "type": {"nocase": True}, "value": {}}},
                        "dhcp_pool_end": {},
                        "dhcp_pool_start": {},
                        "dns_server": {},
                        "dns_servers": {},
                        "reservations": {"map": True},
                    }
                },
                "secondary_address": {},
                "virtual_address": {},
            }
        },
        "vlan_tag": {},
    },
    "create": ["POST", "/accounts/{account_id}/magic/sites/{site_id}/lans"],
    "read": ["GET", "/accounts/{account_id}/magic/sites/{site_id}/lans/{id}"],
    "update": ["PUT", "/accounts/{account_id}/magic/sites/{site_id}/lans/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/magic/sites/{site_id}/lans/{id}"],
    "list": "/accounts/{account_id}/magic/sites/{site_id}/lans",
    "match": ["name"],
    "immutable": ["ha_link"],
    "path_refs": {"site_id": "site"},
    "targets": {"site": {"label": "site", "list": "/accounts/{account_id}/magic/sites", "name": "name", "id": "id"}},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "site_id": dict(type="str", required=True),
    "bond_id": dict(type="int"),
    "ha_link": dict(type="bool"),
    "is_breakout": dict(type="bool"),
    "is_prioritized": dict(type="bool"),
    "name": dict(type="str"),
    "nat": dict(
        type="dict",
        options={
            "static_prefix": dict(type="str"),
        },
    ),
    "physport": dict(type="int"),
    "remote_subnets": dict(
        type="list",
        elements="dict",
        options={
            "local_alias_prefix": dict(type="str", required=True),
            "remote_prefix": dict(type="str", required=True),
        },
    ),
    "routed_subnets": dict(
        type="list",
        elements="dict",
        options={
            "nat": dict(
                type="dict",
                options={
                    "static_prefix": dict(type="str"),
                },
            ),
            "next_hop": dict(type="str", required=True),
            "prefix": dict(type="str", required=True),
        },
    ),
    "static_addressing": dict(
        type="dict",
        options={
            "address": dict(type="str", required=True),
            "dhcp_relay": dict(
                type="dict",
                options={
                    "server_addresses": dict(type="list", elements="str"),
                },
            ),
            "dhcp_server": dict(
                type="dict",
                options={
                    "dhcp_options": dict(
                        type="list",
                        elements="dict",
                        options={
                            "code": dict(type="int", required=True),
                            "type": dict(
                                type="str", choices=["text", "hex", "ip", "byte", "short", "integer"], required=True
                            ),
                            "value": dict(type="str", required=True),
                        },
                    ),
                    "dhcp_pool_end": dict(type="str"),
                    "dhcp_pool_start": dict(type="str"),
                    "dns_server": dict(type="str"),
                    "dns_servers": dict(type="list", elements="str"),
                    "reservations": dict(type="dict"),
                },
            ),
            "secondary_address": dict(type="str"),
            "virtual_address": dict(type="str"),
        },
    ),
    "vlan_tag": dict(type="int"),
    "match_on": dict(
        type="list", elements="str", choices=["bond_id", "name", "physport", "vlan_tag"], default=["name"]
    ),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
