#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_device_subnet
short_description: Manage Cloudflare device address ranges
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Chooses the private addresses that devices with the Cloudflare One Client get.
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
      - The ID of an existing address range.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  comment:
    description:
      - An optional description of the subnet.
    type: str
  is_default_network:
    description:
      - If V(true), this is the default subnet for the account. There can only be one default subnet per
        account.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  name:
    description:
      - The name of the range.
      - Required when the object doesn't exist yet.
    type: str
  network:
    description:
      - The range, such as V(100.96.0.0/12).
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  match_on:
    description:
      - The options that identify an existing address range when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
      - network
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
      - Whether the address range should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Cloudflare Tunnel Write) permission.
seealso:
  - name: Cloudflare documentation for device address ranges
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Give contractors their own addresses
  talorh.cloudflare.zero_trust_device_subnet:
    account_id: Example Bank
    name: Contractors
    network: 100.80.0.0/20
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
        - Cloudflare account ID.
      returned: when Cloudflare returns it
      type: str
    capacity:
      description:
        - IP capacity information for the subnet.
      returned: when Cloudflare returns it
      type: dict
      contains:
        total:
          description:
            - Total number of assignable IPs in the subnet.
          returned: when Cloudflare returns it
          type: int
        used:
          description:
            - Number of assigned IPs in the subnet.
          returned: when Cloudflare returns it
          type: int
    comment:
      description:
        - An optional description of the subnet.
      returned: when Cloudflare returns it
      type: str
      sample: example comment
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
    id:
      description:
        - The UUID of the subnet.
      returned: when Cloudflare returns it
      type: str
      sample: f70ff985-a4ef-4643-bbbc-4a0ed4fc8415
    is_default_network:
      description:
        - If V(true), this is the default subnet for the account. There can only be one default subnet per
          account.
      returned: when Cloudflare returns it
      type: bool
    name:
      description:
        - The name of the range.
      returned: when Cloudflare returns it
      type: str
      sample: IPv4 Cloudflare Source IPs
    network:
      description:
        - The range, such as V(100.96.0.0/12).
      returned: when Cloudflare returns it
      type: str
      sample: 100.64.0.0/12
    subnet_type:
      description:
        - The type of subnet.
      returned: when Cloudflare returns it
      type: str
      sample: cloudflare_source
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_device_subnet",
    "fields": {"comment": {}, "is_default_network": {}, "name": {}, "network": {}},
    "create": ["POST", "/accounts/{account_id}/zerotrust/subnets/warp"],
    "read": ["GET", "/accounts/{account_id}/zerotrust/subnets/warp/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/zerotrust/subnets/warp/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/zerotrust/subnets/warp/{id}"],
    "list": "/accounts/{account_id}/zerotrust/subnets",
    "match": ["name"],
    "required": ["name", "network"],
    "immutable": ["network"],
    "defaults": {"is_default_network": False},
    "dead": {"deleted_at": ["*"]},
    "list_query": {"is_deleted": False},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "comment": dict(type="str"),
    "is_default_network": dict(type="bool"),
    "name": dict(type="str"),
    "network": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["name", "network"], default=["name"]),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
