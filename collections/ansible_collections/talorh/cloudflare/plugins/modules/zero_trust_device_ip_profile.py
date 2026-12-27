#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_device_ip_profile
short_description: Manage Cloudflare device address profiles
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Chooses which address range each device gets its private address from.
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
      - The ID of an existing address profile.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  description:
    description:
      - An optional description of the Device IP profile.
    type: str
  enabled:
    description:
      - Whether the Device IP profile will be applied to matching devices.
      - Cloudflare uses V(true) if you never set it.
    type: bool
  match:
    description:
      - An expression that chooses the devices.
      - Required when the object doesn't exist yet.
    type: str
  name:
    description:
      - The name of the profile.
      - Required when the object doesn't exist yet.
    type: str
  precedence:
    description:
      - The precedence of the Device IP profile. Lower values indicate higher precedence. Device IP profile
        will be evaluated in ascending order of this field.
      - Required when the object doesn't exist yet.
    type: int
  subnet_id:
    description:
      - The ID or name of the address range.
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing address profile when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - match
      - name
      - precedence
      - subnet_id
    default:
      - name
  state:
    description:
      - Whether the address profile should exist.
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
  - name: Cloudflare documentation for device address profiles
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Give contractors addresses from their own range
  talorh.cloudflare.zero_trust_device_ip_profile:
    account_id: Example Bank
    name: Contractors
    match: any(identity.groups.name[*] in {"Contractors"})
    precedence: 10
    subnet_id: '{{ contractor_range.id }}'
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
    created_at:
      description:
        - The RFC3339Nano timestamp when the Device IP profile was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2025-02-14T13:17:00.123456789Z'
    description:
      description:
        - An optional description of the Device IP profile.
      returned: when Cloudflare returns it
      type: str
      sample: example comment
    enabled:
      description:
        - Whether the Device IP profile will be applied to matching devices.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    id:
      description:
        - The ID of the Device IP profile.
      returned: when Cloudflare returns it
      type: str
      sample: f70ff985-a4ef-4643-bbbc-4a0ed4fc8415
    match:
      description:
        - An expression that chooses the devices.
      returned: when Cloudflare returns it
      type: str
      sample: identity.email == "test@cloudflare.com"
    name:
      description:
        - The name of the profile.
      returned: when Cloudflare returns it
      type: str
      sample: IPv4 Cloudflare Source IPs
    precedence:
      description:
        - The precedence of the Device IP profile. Lower values indicate higher precedence. Device IP profile
          will be evaluated in ascending order of this field.
      returned: when Cloudflare returns it
      type: int
      sample: 100
    subnet_id:
      description:
        - The ID of the address range.
      returned: when Cloudflare returns it
      type: str
      sample: b70ff985-a4ef-4643-bbbc-4a0ed4fc8415
    updated_at:
      description:
        - The RFC3339Nano timestamp when the Device IP profile was last updated.
      returned: when Cloudflare returns it
      type: str
      sample: '2025-02-14T13:17:00.123456789Z'
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_device_ip_profile",
    "fields": {
        "description": {},
        "enabled": {},
        "match": {},
        "name": {},
        "precedence": {},
        "subnet_id": {"ref": "device_subnet"},
    },
    "create": ["POST", "/accounts/{account_id}/devices/ip-profiles"],
    "read": ["GET", "/accounts/{account_id}/devices/ip-profiles/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/devices/ip-profiles/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/devices/ip-profiles/{id}"],
    "list": "/accounts/{account_id}/devices/ip-profiles",
    "match": ["name"],
    "required": ["match", "name", "precedence", "subnet_id"],
    "defaults": {"enabled": True},
    "targets": {
        "device_subnet": {
            "label": "address range",
            "list": "/accounts/{account_id}/zerotrust/subnets",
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
    "description": dict(type="str"),
    "enabled": dict(type="bool"),
    "match": dict(type="str"),
    "name": dict(type="str"),
    "precedence": dict(type="int"),
    "subnet_id": dict(type="str"),
    "match_on": dict(
        type="list", elements="str", choices=["match", "name", "precedence", "subnet_id"], default=["name"]
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
