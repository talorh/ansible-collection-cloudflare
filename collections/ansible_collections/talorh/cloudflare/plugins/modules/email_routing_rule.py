#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: email_routing_rule
short_description: Manage Cloudflare Email Routing rules
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Decides what happens to mail for an address.
  - You can forward it, drop it or send it to a Worker.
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
      - The ID of an existing Email Routing rule.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  actions:
    description:
      - What to do with the messages.
      - Required when the object doesn't exist yet.
    type: list
    elements: dict
    suboptions:
      type:
        description:
          - Type of supported action.
        type: str
        choices:
          - drop
          - forward
          - worker
        required: true
      value:
        description:
          - The addresses to forward to, or the name of the Worker.
        type: list
        elements: str
  enabled:
    description:
      - Routing rule status.
      - Cloudflare uses V(true) if you never set it.
    type: bool
  matchers:
    description:
      - Which messages the rule is for.
      - Required when the object doesn't exist yet.
    type: list
    elements: dict
    suboptions:
      field:
        description:
          - Field for type matcher. Required for V(literal) matchers, and must be V(to).
        type: str
        choices:
          - to
      type:
        description:
          - Type of matcher.
        type: str
        choices:
          - all
          - literal
        required: true
      value:
        description:
          - The address the message was sent to.
        type: str
  name:
    description:
      - A name for the rule. The module uses it to find the rule again.
    type: str
  priority:
    description:
      - Which rule to use first. The lowest number wins.
      - Cloudflare uses V(0) if you never set it.
    type: int
  match_on:
    description:
      - The options that identify an existing Email Routing rule when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
      - priority
    default:
      - name
  state:
    description:
      - Whether the Email Routing rule should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Email Routing Rules Write) permission.
seealso:
  - name: Cloudflare documentation for Email Routing rules
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/email-service/configuration/email-routing-addresses/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Forward support mail to the service desk
  talorh.cloudflare.email_routing_rule:
    zone_id: example.com
    name: support
    enabled: true
    matchers:
      - type: literal
        field: to
        value: support@example.com
    actions:
      - type: forward
        value:
          - servicedesk@example.net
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
    actions:
      description:
        - What to do with the messages.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        type:
          description:
            - Type of supported action.
          returned: when Cloudflare returns it
          type: str
        value:
          description:
            - The addresses to forward to, or the name of the Worker.
          returned: when Cloudflare returns it
          type: list
          elements: str
    enabled:
      description:
        - Routing rule status.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    id:
      description:
        - Routing rule identifier.
      returned: when Cloudflare returns it
      type: str
      sample: a7e6fb77503c41d8a7f3113c6918f10c
    matchers:
      description:
        - Which messages the rule is for.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        field:
          description:
            - Field for type matcher. Required for V(literal) matchers, and must be V(to).
          returned: when Cloudflare returns it
          type: str
        type:
          description:
            - Type of matcher.
          returned: when Cloudflare returns it
          type: str
        value:
          description:
            - The address the message was sent to.
          returned: when Cloudflare returns it
          type: str
    name:
      description:
        - A name for the rule. The module uses it to find the rule again.
      returned: when Cloudflare returns it
      type: str
      sample: Send to user@example.net rule.
    priority:
      description:
        - Which rule to use first. The lowest number wins.
      returned: when Cloudflare returns it
      type: int
    tag:
      description:
        - Routing rule tag. (Deprecated, replaced by routing rule identifier).
      returned: when Cloudflare returns it
      type: str
      sample: a7e6fb77503c41d8a7f3113c6918f10c
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "email_routing_rule",
    "fields": {
        "actions": {"fields": {"type": {"nocase": True}, "value": {}}},
        "enabled": {},
        "matchers": {"fields": {"field": {"nocase": True}, "type": {"nocase": True}, "value": {"nocase": True}}},
        "name": {},
        "priority": {},
    },
    "create": ["POST", "/zones/{zone_id}/email/routing/rules"],
    "read": ["GET", "/zones/{zone_id}/email/routing/rules/{id}"],
    "update": ["PUT", "/zones/{zone_id}/email/routing/rules/{id}"],
    "delete": ["DELETE", "/zones/{zone_id}/email/routing/rules/{id}"],
    "list": "/zones/{zone_id}/email/routing/rules",
    "match": ["name"],
    "required": ["actions", "matchers"],
    "defaults": {"enabled": True, "priority": 0},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "id": dict(type="str"),
    "actions": dict(
        type="list",
        elements="dict",
        options={
            "type": dict(type="str", choices=["drop", "forward", "worker"], required=True),
            "value": dict(type="list", elements="str"),
        },
    ),
    "enabled": dict(type="bool"),
    "matchers": dict(
        type="list",
        elements="dict",
        options={
            "field": dict(type="str", choices=["to"]),
            "type": dict(type="str", choices=["all", "literal"], required=True),
            "value": dict(type="str"),
        },
    ),
    "name": dict(type="str"),
    "priority": dict(type="int"),
    "match_on": dict(type="list", elements="str", choices=["name", "priority"], default=["name"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
