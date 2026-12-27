#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: waiting_room_rules
short_description: Manage Cloudflare waiting room bypass rules
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Lets some visitors skip a waiting room.
  - This is the complete list of rules.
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
  waiting_room_id:
    description:
      - The ID or name of the waiting room.
    type: str
    required: true
  rules:
    description:
      - Every rule, in order. A rule that isn't in the list is removed.
      - Required when the object doesn't exist yet.
    type: list
    elements: dict
    suboptions:
      action:
        description:
          - The action to take when the expression matches.
        type: str
        choices:
          - bypass_waiting_room
        required: true
      description:
        description:
          - The description of the rule.
        type: str
      enabled:
        description:
          - When set to true, the rule is enabled.
        type: bool
      expression:
        description:
          - Criteria defining when there is a match for the current rule.
        type: str
        required: true
  state:
    description:
      - Whether the list of bypass rules should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Waiting Rooms Write) permission.
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for waiting room bypass rules
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/waiting-room/additional-options/waiting-room-rules/bypass-rules/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Let staff skip the queue
  talorh.cloudflare.waiting_room_rules:
    zone_id: example.com
    waiting_room_id: 699d98642c564d2e855e9661899b7252
    rules:
      - action: bypass_waiting_room
        description: Office
        expression: ip.src in {192.0.2.0/24}
        enabled: true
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
    rules:
      description:
        - Every rule, in order. A rule that isn't in the list is removed.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        action:
          description:
            - The action to take when the expression matches.
          returned: when Cloudflare returns it
          type: str
        description:
          description:
            - The description of the rule.
          returned: when Cloudflare returns it
          type: str
        enabled:
          description:
            - When set to true, the rule is enabled.
          returned: when Cloudflare returns it
          type: bool
        expression:
          description:
            - Criteria defining when there is a match for the current rule.
          returned: when Cloudflare returns it
          type: str
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "waiting_room_rules",
    "fields": {
        "rules": {
            "fields": {
                "action": {"nocase": True},
                "description": {"kept": True},
                "enabled": {"default": True},
                "expression": {},
            }
        }
    },
    "create": ["PUT", "/zones/{zone_id}/waiting_rooms/{waiting_room_id}/rules"],
    "read": ["GET", "/zones/{zone_id}/waiting_rooms/{waiting_room_id}/rules"],
    "update": ["PUT", "/zones/{zone_id}/waiting_rooms/{waiting_room_id}/rules"],
    "delete": ["PUT", "/zones/{zone_id}/waiting_rooms/{waiting_room_id}/rules", []],
    "required": ["rules"],
    "gone": {"rules": [[]]},
    "whole": "rules",
    "path_refs": {"waiting_room_id": "waiting_room"},
    "targets": {
        "waiting_room": {"label": "waiting room", "list": "/zones/{zone_id}/waiting_rooms", "name": "name", "id": "id"}
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "waiting_room_id": dict(type="str", required=True),
    "rules": dict(
        type="list",
        elements="dict",
        options={
            "action": dict(type="str", choices=["bypass_waiting_room"], required=True),
            "description": dict(type="str"),
            "enabled": dict(type="bool"),
            "expression": dict(type="str", required=True),
        },
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
