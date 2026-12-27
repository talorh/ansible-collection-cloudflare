#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: web3_hostname
short_description: Manage Cloudflare Web3 gateways
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Serves IPFS content or the Ethereum network from your own hostname.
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
  id:
    description:
      - The ID of an existing Web3 gateway.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  description:
    description:
      - Specify an optional description of the hostname.
    type: str
  dnslink:
    description:
      - Specify the DNSLink value used if the target is ipfs.
    type: str
  name:
    description:
      - The hostname.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  target:
    description:
      - Specify the target gateway of the hostname.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - ethereum
      - ipfs
      - ipfs_universal_path
  match_on:
    description:
      - The options that identify an existing Web3 gateway when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - dnslink
      - name
      - target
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
      - Whether the Web3 gateway should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Web3 Hostnames Write) permission.
seealso:
  - name: Cloudflare documentation for Web3 gateways
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/web3/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Serve IPFS content
  talorh.cloudflare.web3_hostname:
    zone_id: example.com
    name: ipfs.example.com
    target: ipfs
    dnslink: /ipns/onboarding.ipfs.cloudflare.com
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
    created_on:
      description:
        - The created on.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    description:
      description:
        - Specify an optional description of the hostname.
      returned: when Cloudflare returns it
      type: str
      sample: This is my IPFS gateway.
    dnslink:
      description:
        - Specify the DNSLink value used if the target is ipfs.
      returned: when Cloudflare returns it
      type: str
      sample: /ipns/onboarding.ipfs.cloudflare.com
    id:
      description:
        - Specify the identifier of the hostname.
      returned: when Cloudflare returns it
      type: str
      sample: 023e105f4ecef8ad9ca31a8372d0c353
    modified_on:
      description:
        - The modified on.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    name:
      description:
        - The hostname.
      returned: when Cloudflare returns it
      type: str
      sample: gateway.example.com
    status:
      description:
        - Specifies the status of the hostname's activation.
      returned: when Cloudflare returns it
      type: str
      sample: active
    target:
      description:
        - Specify the target gateway of the hostname.
      returned: when Cloudflare returns it
      type: str
      sample: ipfs
    zone_id:
      description:
        - Specify the identifier of the hostname.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "web3_hostname",
    "fields": {"description": {}, "dnslink": {}, "name": {"nocase": True}, "target": {"nocase": True}},
    "create": ["POST", "/zones/{zone_id}/web3/hostnames"],
    "read": ["GET", "/zones/{zone_id}/web3/hostnames/{id}"],
    "update": ["PATCH", "/zones/{zone_id}/web3/hostnames/{id}"],
    "delete": ["DELETE", "/zones/{zone_id}/web3/hostnames/{id}"],
    "list": "/zones/{zone_id}/web3/hostnames",
    "match": ["name"],
    "required": ["name", "target"],
    "immutable": ["name", "target"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "id": dict(type="str"),
    "description": dict(type="str"),
    "dnslink": dict(type="str"),
    "name": dict(type="str"),
    "target": dict(type="str", choices=["ethereum", "ipfs", "ipfs_universal_path"]),
    "match_on": dict(type="list", elements="str", choices=["dnslink", "name", "target"], default=["name"]),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
