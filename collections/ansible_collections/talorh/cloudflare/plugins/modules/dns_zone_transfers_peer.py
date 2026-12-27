#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: dns_zone_transfers_peer
short_description: Manage Cloudflare secondary DNS peers
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Describes a nameserver that exchanges zones with Cloudflare.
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
      - The ID of an existing secondary DNS peer.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  ip:
    description:
      - IPv4/IPv6 address of primary or secondary nameserver, depending on what zone this peer is linked to.
        For primary zones this IP defines the IP of the secondary nameserver Cloudflare will NOTIFY upon zone
        changes. For secondary zones this IP defines the IP of the primary nameserver Cloudflare will send
        AXFR/IXFR requests to.
    type: str
  ixfr_enable:
    description:
      - Enable IXFR transfer protocol, default is AXFR. Only applicable to secondary zones.
    type: bool
  name:
    description:
      - The name of the peer.
      - Required when the object doesn't exist yet.
    type: str
  port:
    description:
      - DNS port of primary or secondary nameserver, depending on what zone this peer is linked to.
    type: float
  tsig_id:
    description:
      - TSIG authentication will be used for zone transfer if configured.
      - You can use a name in place of an ID.
    type: str
  match_on:
    description:
      - The options that identify an existing secondary DNS peer when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - ip
      - name
      - port
      - tsig_id
    default:
      - name
  state:
    description:
      - Whether the secondary DNS peer should exist.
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
  - name: Cloudflare documentation for secondary DNS peers
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/dns/zone-setups/zone-transfers/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Add the data centre nameserver as a peer
  talorh.cloudflare.dns_zone_transfers_peer:
    account_id: Example Bank
    name: datacentre-primary
    ip: 192.0.2.53
    port: 53
    ixfr_enable: true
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
    ip:
      description:
        - IPv4/IPv6 address of primary or secondary nameserver, depending on what zone this peer is linked to.
          For primary zones this IP defines the IP of the secondary nameserver Cloudflare will NOTIFY upon
          zone changes. For secondary zones this IP defines the IP of the primary nameserver Cloudflare will
          send AXFR/IXFR requests to.
      returned: when Cloudflare returns it
      type: str
      sample: 192.0.2.53
    ixfr_enable:
      description:
        - Enable IXFR transfer protocol, default is AXFR. Only applicable to secondary zones.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    name:
      description:
        - The name of the peer.
      returned: when Cloudflare returns it
      type: str
      sample: my-peer-1
    port:
      description:
        - DNS port of primary or secondary nameserver, depending on what zone this peer is linked to.
      returned: when Cloudflare returns it
      type: float
      sample: 53
    tsig_id:
      description:
        - TSIG authentication will be used for zone transfer if configured.
      returned: when Cloudflare returns it
      type: str
      sample: 69cd1e104af3e6ed3cb344f263fd0d5a
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "dns_zone_transfers_peer",
    "fields": {"ip": {}, "ixfr_enable": {}, "name": {}, "port": {}, "tsig_id": {"ref": "transfer_tsig"}},
    "create": ["POST", "/accounts/{account_id}/secondary_dns/peers"],
    "read": ["GET", "/accounts/{account_id}/secondary_dns/peers/{id}"],
    "update": ["PUT", "/accounts/{account_id}/secondary_dns/peers/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/secondary_dns/peers/{id}"],
    "list": "/accounts/{account_id}/secondary_dns/peers",
    "match": ["name"],
    "required": ["name"],
    "targets": {
        "transfer_tsig": {
            "label": "TSIG key",
            "list": "/accounts/{account_id}/secondary_dns/tsigs",
            "name": "name",
            "id": "id",
        }
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "ip": dict(type="str"),
    "ixfr_enable": dict(type="bool"),
    "name": dict(type="str"),
    "port": dict(type="float"),
    "tsig_id": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["ip", "name", "port", "tsig_id"], default=["name"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
