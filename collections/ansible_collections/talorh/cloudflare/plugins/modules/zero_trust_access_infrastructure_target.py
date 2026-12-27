#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_access_infrastructure_target
short_description: Manage Cloudflare Access infrastructure targets
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Describes the private servers that infrastructure applications connect to.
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
      - The ID of an existing target.
      - You only need it to change O(hostname), or when more than one object matches O(match_on).
    type: str
  hostname:
    description:
      - The name of the server. It doesn't have to be a real hostname.
      - Required when the object doesn't exist yet.
    type: str
  ip:
    description:
      - The IPv4/IPv6 address that identifies where to reach a target.
      - Required when the object doesn't exist yet.
    type: dict
    suboptions:
      ipv4:
        description:
          - The target's IPv4 address.
        type: dict
        suboptions:
          ip_addr:
            description:
              - IP address of the target.
            type: str
          virtual_network_id:
            description:
              - (optional) Private virtual network identifier for the target. If omitted, the default virtual
                network ID will be used.
              - You can use a name in place of an ID.
            type: str
      ipv6:
        description:
          - The target's IPv6 address.
        type: dict
        suboptions:
          ip_addr:
            description:
              - IP address of the target.
            type: str
          virtual_network_id:
            description:
              - (optional) Private virtual network identifier for the target. If omitted, the default virtual
                network ID will be used.
              - You can use a name in place of an ID.
            type: str
  tags:
    description:
      - Optional tags to associate with the target. Keys and values are user-defined strings.
    type: dict
  match_on:
    description:
      - The options that identify an existing target when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - hostname
    default:
      - hostname
  state:
    description:
      - Whether the target should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Zero Trust Write) permission.
seealso:
  - name: Cloudflare documentation for Access infrastructure targets
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/access-controls/applications/non-http/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Describe the payments database server
  talorh.cloudflare.zero_trust_access_infrastructure_target:
    account_id: Example Bank
    hostname: payments-db-1
    ip:
      ipv4:
        ip_addr: 10.20.0.15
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
        - Account identifier.
      returned: when Cloudflare returns it
      type: str
    created_at:
      description:
        - Date and time at which the target was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2019-08-24T14:15:22Z'
    hostname:
      description:
        - The name of the server. It doesn't have to be a real hostname.
      returned: when Cloudflare returns it
      type: str
      sample: infra-access-target
    id:
      description:
        - Target identifier.
      returned: when Cloudflare returns it
      type: str
      sample: 0191dce4-9ab4-7fce-b660-8e5dec5172da
    ip:
      description:
        - The IPv4/IPv6 address that identifies where to reach a target.
      returned: when Cloudflare returns it
      type: dict
      contains:
        ipv4:
          description:
            - The target's IPv4 address.
          returned: when Cloudflare returns it
          type: dict
          contains:
            ip_addr:
              description:
                - IP address of the target.
              returned: when Cloudflare returns it
              type: str
            virtual_network_id:
              description:
                - (optional) Private virtual network identifier for the target. If omitted, the default
                  virtual network ID will be used.
              returned: when Cloudflare returns it
              type: str
        ipv6:
          description:
            - The target's IPv6 address.
          returned: when Cloudflare returns it
          type: dict
          contains:
            ip_addr:
              description:
                - IP address of the target.
              returned: when Cloudflare returns it
              type: str
            virtual_network_id:
              description:
                - (optional) Private virtual network identifier for the target. If omitted, the default
                  virtual network ID will be used.
              returned: when Cloudflare returns it
              type: str
    modified_at:
      description:
        - Date and time at which the target was modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2019-08-24T14:15:22Z'
    tags:
      description:
        - Optional tags to associate with the target. Keys and values are user-defined strings.
      returned: when Cloudflare returns it
      type: dict
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_access_infrastructure_target",
    "fields": {
        "hostname": {},
        "ip": {
            "fields": {
                "ipv4": {"fields": {"ip_addr": {}, "virtual_network_id": {"ref": "virtual_network"}}},
                "ipv6": {"fields": {"ip_addr": {}, "virtual_network_id": {"ref": "virtual_network"}}},
            }
        },
        "tags": {"map": True},
    },
    "create": ["POST", "/accounts/{account_id}/infrastructure/targets"],
    "read": ["GET", "/accounts/{account_id}/infrastructure/targets/{id}"],
    "update": ["PUT", "/accounts/{account_id}/infrastructure/targets/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/infrastructure/targets/{id}"],
    "list": "/accounts/{account_id}/infrastructure/targets",
    "match": ["hostname"],
    "required": ["hostname", "ip"],
    "targets": {
        "virtual_network": {
            "label": "virtual network",
            "list": "/accounts/{account_id}/teamnet/virtual_networks",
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
    "hostname": dict(type="str"),
    "ip": dict(
        type="dict",
        options={
            "ipv4": dict(
                type="dict",
                options={
                    "ip_addr": dict(type="str"),
                    "virtual_network_id": dict(type="str"),
                },
            ),
            "ipv6": dict(
                type="dict",
                options={
                    "ip_addr": dict(type="str"),
                    "virtual_network_id": dict(type="str"),
                },
            ),
        },
    ),
    "tags": dict(type="dict"),
    "match_on": dict(type="list", elements="str", choices=["hostname"], default=["hostname"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
