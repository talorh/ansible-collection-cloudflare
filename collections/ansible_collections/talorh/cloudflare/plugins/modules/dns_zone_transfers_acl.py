#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: dns_zone_transfers_acl
short_description: Manage Cloudflare secondary DNS access lists
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Lists the addresses that may ask Cloudflare for a zone transfer or send it NOTIFY messages.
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
      - The ID of an existing secondary DNS access list.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  ip_range:
    description:
      - Allowed IPv4/IPv6 address range of primary or secondary nameservers. This will be applied for the
        entire account. The IP range is used to allow additional NOTIFY IPs for secondary zones and IPs
        Cloudflare allows AXFR/IXFR requests from for primary zones. CIDRs are limited to a maximum of /24 for
        IPv4 and /64 for IPv6 respectively.
      - Required when the object doesn't exist yet.
    type: str
  name:
    description:
      - The name of the acl.
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing secondary DNS access list when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - ip_range
      - name
    default:
      - name
  state:
    description:
      - Whether the secondary DNS access list should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Account Settings Write) permission.
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for secondary DNS access lists
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/dns/zone-setups/zone-transfers/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Allow transfers from the data centre
  talorh.cloudflare.dns_zone_transfers_acl:
    account_id: Example Bank
    name: datacentre-dns
    ip_range: 192.0.2.53/32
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
    id:
      description:
        - The ID.
      returned: when Cloudflare returns it
      type: str
      sample: 23ff594956f20c2a721606e94745a8aa
    ip_range:
      description:
        - Allowed IPv4/IPv6 address range of primary or secondary nameservers. This will be applied for the
          entire account. The IP range is used to allow additional NOTIFY IPs for secondary zones and IPs
          Cloudflare allows AXFR/IXFR requests from for primary zones. CIDRs are limited to a maximum of /24
          for IPv4 and /64 for IPv6 respectively.
      returned: when Cloudflare returns it
      type: str
      sample: 192.0.2.53/28
    name:
      description:
        - The name of the acl.
      returned: when Cloudflare returns it
      type: str
      sample: my-acl-1
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "dns_zone_transfers_acl",
    "fields": {"ip_range": {}, "name": {}},
    "create": ["POST", "/accounts/{account_id}/secondary_dns/acls"],
    "read": ["GET", "/accounts/{account_id}/secondary_dns/acls/{id}"],
    "update": ["PUT", "/accounts/{account_id}/secondary_dns/acls/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/secondary_dns/acls/{id}"],
    "list": "/accounts/{account_id}/secondary_dns/acls",
    "match": ["name"],
    "required": ["ip_range", "name"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "ip_range": dict(type="str"),
    "name": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["ip_range", "name"], default=["name"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
