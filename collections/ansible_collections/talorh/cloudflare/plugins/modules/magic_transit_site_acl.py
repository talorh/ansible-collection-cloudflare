#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: magic_transit_site_acl
short_description: Manage Cloudflare site network policies
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Lets two LANs at the same site reach each other.
  - They can't by default.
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
      - The ID of an existing network policy.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  site_id:
    description:
      - The ID or name of the site.
    type: str
    required: true
  description:
    description:
      - Description for the ACL.
    type: str
  forward_locally:
    description:
      - The desired forwarding action for this ACL policy. If set to "false", the policy will forward traffic
        to Cloudflare. If set to "true", the policy will forward traffic locally on the Magic Connector. If
        not included in request, will default to false.
    type: bool
  lan_1:
    description:
      - The LAN 1.
      - Required when the object doesn't exist yet.
    type: dict
    suboptions:
      lan_id:
        description:
          - The ID or name of the LAN.
        type: str
        required: true
      lan_name:
        description:
          - The name of the LAN based on the provided lan_id.
        type: str
      port_ranges:
        description:
          - Array of port ranges on the provided LAN that will be included in the ACL. If no ports or port
            rangess are provided, communication on any port on this LAN is allowed.
        type: list
        elements: str
      ports:
        description:
          - Array of ports on the provided LAN that will be included in the ACL. If no ports or port ranges
            are provided, communication on any port on this LAN is allowed.
        type: list
        elements: int
      subnets:
        description:
          - Array of subnet IPs within the LAN that will be included in the ACL. If no subnets are provided,
            communication on any subnets on this LAN are allowed.
        type: list
        elements: str
  lan_2:
    description:
      - The LAN 2.
      - Required when the object doesn't exist yet.
    type: dict
    suboptions:
      lan_id:
        description:
          - The ID or name of the LAN.
        type: str
        required: true
      lan_name:
        description:
          - The name of the LAN based on the provided lan_id.
        type: str
      port_ranges:
        description:
          - Array of port ranges on the provided LAN that will be included in the ACL. If no ports or port
            rangess are provided, communication on any port on this LAN is allowed.
        type: list
        elements: str
      ports:
        description:
          - Array of ports on the provided LAN that will be included in the ACL. If no ports or port ranges
            are provided, communication on any port on this LAN is allowed.
        type: list
        elements: int
      subnets:
        description:
          - Array of subnet IPs within the LAN that will be included in the ACL. If no subnets are provided,
            communication on any subnets on this LAN are allowed.
        type: list
        elements: str
  name:
    description:
      - The name of the ACL.
      - Required when the object doesn't exist yet.
    type: str
  protocols:
    description:
      - The protocols.
    type: list
    elements: str
    choices:
      - tcp
      - udp
      - icmp
  unidirectional:
    description:
      - The desired traffic direction for this ACL policy. If set to "false", the policy will allow
        bidirectional traffic. If set to "true", the policy will only allow traffic in one direction. If not
        included in request, will default to false.
    type: bool
  match_on:
    description:
      - The options that identify an existing network policy when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
    default:
      - name
  state:
    description:
      - Whether the network policy should exist.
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
  - name: Cloudflare documentation for site network policies
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-wan/configuration/appliance/network-options/network-segmentation/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Let the office reach the printers
  talorh.cloudflare.magic_transit_site_acl:
    account_id: Example Bank
    site_id: '{{ brisbane.id }}'
    name: office-to-printers
    lan_1:
      lan_id: '{{ office_lan.id }}'
    lan_2:
      lan_id: '{{ printer_lan.id }}'
      ports:
        - 631
        - 9100
    protocols:
      - tcp
    forward_locally: true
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
    description:
      description:
        - Description for the ACL.
      returned: when Cloudflare returns it
      type: str
      sample: Allows local traffic between PIN pads and cash register.
    forward_locally:
      description:
        - The desired forwarding action for this ACL policy. If set to "false", the policy will forward
          traffic to Cloudflare. If set to "true", the policy will forward traffic locally on the Magic
          Connector. If not included in request, will default to false.
      returned: when Cloudflare returns it
      type: bool
    id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
      sample: 023e105f4ecef8ad9ca31a8372d0c353
    lan_1:
      description:
        - The LAN 1.
      returned: when Cloudflare returns it
      type: dict
      contains:
        lan_id:
          description:
            - The ID of the LAN.
          returned: when Cloudflare returns it
          type: str
        lan_name:
          description:
            - The name of the LAN based on the provided lan_id.
          returned: when Cloudflare returns it
          type: str
        port_ranges:
          description:
            - Array of port ranges on the provided LAN that will be included in the ACL. If no ports or port
              rangess are provided, communication on any port on this LAN is allowed.
          returned: when Cloudflare returns it
          type: list
          elements: str
        ports:
          description:
            - Array of ports on the provided LAN that will be included in the ACL. If no ports or port ranges
              are provided, communication on any port on this LAN is allowed.
          returned: when Cloudflare returns it
          type: list
          elements: int
        subnets:
          description:
            - Array of subnet IPs within the LAN that will be included in the ACL. If no subnets are provided,
              communication on any subnets on this LAN are allowed.
          returned: when Cloudflare returns it
          type: list
          elements: str
    lan_2:
      description:
        - The LAN 2.
      returned: when Cloudflare returns it
      type: dict
      contains:
        lan_id:
          description:
            - The ID of the LAN.
          returned: when Cloudflare returns it
          type: str
        lan_name:
          description:
            - The name of the LAN based on the provided lan_id.
          returned: when Cloudflare returns it
          type: str
        port_ranges:
          description:
            - Array of port ranges on the provided LAN that will be included in the ACL. If no ports or port
              rangess are provided, communication on any port on this LAN is allowed.
          returned: when Cloudflare returns it
          type: list
          elements: str
        ports:
          description:
            - Array of ports on the provided LAN that will be included in the ACL. If no ports or port ranges
              are provided, communication on any port on this LAN is allowed.
          returned: when Cloudflare returns it
          type: list
          elements: int
        subnets:
          description:
            - Array of subnet IPs within the LAN that will be included in the ACL. If no subnets are provided,
              communication on any subnets on this LAN are allowed.
          returned: when Cloudflare returns it
          type: list
          elements: str
    name:
      description:
        - The name of the ACL.
      returned: when Cloudflare returns it
      type: str
      sample: PIN Pad - Cash Register
    protocols:
      description:
        - The protocols.
      returned: when Cloudflare returns it
      type: list
      elements: str
    unidirectional:
      description:
        - The desired traffic direction for this ACL policy. If set to "false", the policy will allow
          bidirectional traffic. If set to "true", the policy will only allow traffic in one direction. If not
          included in request, will default to false.
      returned: when Cloudflare returns it
      type: bool
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "magic_transit_site_acl",
    "fields": {
        "description": {},
        "forward_locally": {},
        "lan_1": {
            "fields": {"lan_id": {"ref": "site_lan"}, "lan_name": {}, "port_ranges": {}, "ports": {}, "subnets": {}}
        },
        "lan_2": {
            "fields": {"lan_id": {"ref": "site_lan"}, "lan_name": {}, "port_ranges": {}, "ports": {}, "subnets": {}}
        },
        "name": {},
        "protocols": {"unordered": True, "nocase": True},
        "unidirectional": {},
    },
    "create": ["POST", "/accounts/{account_id}/magic/sites/{site_id}/acls"],
    "read": ["GET", "/accounts/{account_id}/magic/sites/{site_id}/acls/{id}"],
    "update": ["PUT", "/accounts/{account_id}/magic/sites/{site_id}/acls/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/magic/sites/{site_id}/acls/{id}"],
    "list": "/accounts/{account_id}/magic/sites/{site_id}/acls",
    "match": ["name"],
    "required": ["lan_1", "lan_2", "name"],
    "path_refs": {"site_id": "site"},
    "targets": {
        "site": {"label": "site", "list": "/accounts/{account_id}/magic/sites", "name": "name", "id": "id"},
        "site_lan": {
            "label": "LAN",
            "list": "/accounts/{account_id}/magic/sites/{site_id}/lans",
            "name": "name",
            "id": "id",
        },
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "site_id": dict(type="str", required=True),
    "description": dict(type="str"),
    "forward_locally": dict(type="bool"),
    "lan_1": dict(
        type="dict",
        options={
            "lan_id": dict(type="str", required=True),
            "lan_name": dict(type="str"),
            "port_ranges": dict(type="list", elements="str"),
            "ports": dict(type="list", elements="int"),
            "subnets": dict(type="list", elements="str"),
        },
    ),
    "lan_2": dict(
        type="dict",
        options={
            "lan_id": dict(type="str", required=True),
            "lan_name": dict(type="str"),
            "port_ranges": dict(type="list", elements="str"),
            "ports": dict(type="list", elements="int"),
            "subnets": dict(type="list", elements="str"),
        },
    ),
    "name": dict(type="str"),
    "protocols": dict(type="list", elements="str", choices=["tcp", "udp", "icmp"]),
    "unidirectional": dict(type="bool"),
    "match_on": dict(type="list", elements="str", choices=["name"], default=["name"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
