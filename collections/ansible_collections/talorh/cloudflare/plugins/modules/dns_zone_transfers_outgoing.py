#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: dns_zone_transfers_outgoing
short_description: Manage Cloudflare outgoing zone transfers
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Makes Cloudflare the primary for a zone and lets your secondary nameservers copy it.
extends_documentation_fragment:
  - talorh.cloudflare.auth
  - talorh.cloudflare.attributes
options:
  zone_id:
    description:
      - The ID or name of the zone.
      - If you leave it out, the module uses the E(CLOUDFLARE_ZONE_ID) environment variable.
    type: str
    required: true
  name:
    description:
      - Zone name.
      - Required when the object doesn't exist yet.
    type: str
  peers:
    description:
      - A list of peer tags.
      - You can use a name in place of an ID.
      - Required when the object doesn't exist yet.
    type: list
    elements: str
  state:
    description:
      - Whether the outgoing zone transfer should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(DNS Write) permission.
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for outgoing zone transfers
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/dns/zone-setups/zone-transfers/cloudflare-as-primary/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Let the secondary nameservers copy the zone
  talorh.cloudflare.dns_zone_transfers_outgoing:
    zone_id: example.com
    name: example.com
    peers:
      - 23ff594956f20c2a721606e94745a8aa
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
    checked_time:
      description:
        - The time for a specific event.
      returned: when Cloudflare returns it
      type: str
      sample: '2019-10-24T17:09:42.883908+01:00'
    created_time:
      description:
        - The time for a specific event.
      returned: when Cloudflare returns it
      type: str
      sample: '2019-10-24T17:09:42.883908+01:00'
    id:
      description:
        - The ID.
      returned: when Cloudflare returns it
      type: str
      sample: 269d8f4853475ca241c4e730be286b20
    last_transferred_time:
      description:
        - The time for a specific event.
      returned: when Cloudflare returns it
      type: str
      sample: '2019-10-24T17:09:42.883908+01:00'
    name:
      description:
        - Zone name.
      returned: when Cloudflare returns it
      type: str
      sample: www.example.com.
    peers:
      description:
        - A list of peer tags.
      returned: when Cloudflare returns it
      type: list
      elements: str
    soa_serial:
      description:
        - The serial number of the SOA for the given zone.
      returned: when Cloudflare returns it
      type: float
      sample: 2019102400
    zone_id:
      description:
        - The zone ID.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "dns_zone_transfers_outgoing",
    "fields": {"name": {}, "peers": {"unordered": True, "ref": "transfer_peer"}},
    "create": ["POST", "/zones/{zone_id}/secondary_dns/outgoing"],
    "read": ["GET", "/zones/{zone_id}/secondary_dns/outgoing"],
    "update": ["PUT", "/zones/{zone_id}/secondary_dns/outgoing"],
    "delete": ["DELETE", "/zones/{zone_id}/secondary_dns/outgoing"],
    "required": ["name", "peers"],
    "targets": {
        "transfer_peer": {
            "label": "secondary DNS peer",
            "list": "/accounts/{account_id}/secondary_dns/peers",
            "name": "name",
            "id": "id",
        }
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "name": dict(type="str"),
    "peers": dict(type="list", elements="str"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
