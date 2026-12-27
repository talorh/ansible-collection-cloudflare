#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: user_agent_blocking_rule
short_description: Manage Cloudflare User Agent Blocking rules
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Blocks or challenges requests by their User-Agent header.
  - Cloudflare recommends WAF custom rules with M(talorh.cloudflare.ruleset) for new rules.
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
      - The ID of an existing User Agent Blocking rule.
      - You only need it to change O(configuration), or when more than one object matches O(match_on).
    type: str
  configuration:
    description:
      - What the rule applies to.
      - Required when the object doesn't exist yet.
    type: dict
    suboptions:
      target:
        description:
          - Always V(ua).
        type: str
        choices:
          - ua
        required: true
      value:
        description:
          - The exact User-Agent header to match.
        type: str
        required: true
  description:
    description:
      - What the rule is for.
    type: str
  mode:
    description:
      - What to do with matching requests.
      - Required when the object doesn't exist yet.
    type: str
    choices:
      - block
      - challenge
      - whitelist
      - js_challenge
      - managed_challenge
  paused:
    description:
      - Whether the rule is turned off.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  match_on:
    description:
      - The options that identify an existing User Agent Blocking rule when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - configuration
      - mode
    default:
      - configuration
  state:
    description:
      - Whether the User Agent Blocking rule should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Firewall Services Write) permission.
seealso:
  - name: Cloudflare documentation for User Agent Blocking rules
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/waf/tools/user-agent-blocking/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Block an old scraper
  talorh.cloudflare.user_agent_blocking_rule:
    zone_id: example.com
    description: Old scraper
    mode: block
    configuration:
      target: ua
      value: BadBot/1.0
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
    configuration:
      description:
        - What the rule applies to.
      returned: when Cloudflare returns it
      type: dict
      contains:
        target:
          description:
            - Always V(ua).
          returned: when Cloudflare returns it
          type: str
        value:
          description:
            - The exact User-Agent header to match.
          returned: when Cloudflare returns it
          type: str
    description:
      description:
        - What the rule is for.
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - The unique identifier of the User Agent Blocking rule.
      returned: when Cloudflare returns it
      type: str
    mode:
      description:
        - What to do with matching requests.
      returned: when Cloudflare returns it
      type: str
    paused:
      description:
        - Whether the rule is turned off.
      returned: when Cloudflare returns it
      type: bool
    zone_id:
      description:
        - Defines an identifier.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "user_agent_blocking_rule",
    "fields": {
        "configuration": {"fields": {"target": {"nocase": True}, "value": {}}},
        "description": {},
        "mode": {"nocase": True},
        "paused": {},
    },
    "create": ["POST", "/zones/{zone_id}/firewall/ua_rules"],
    "read": ["GET", "/zones/{zone_id}/firewall/ua_rules/{id}"],
    "update": ["PUT", "/zones/{zone_id}/firewall/ua_rules/{id}"],
    "delete": ["DELETE", "/zones/{zone_id}/firewall/ua_rules/{id}"],
    "list": "/zones/{zone_id}/firewall/ua_rules",
    "match": ["configuration"],
    "required": ["configuration", "mode"],
    "defaults": {"paused": False},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "id": dict(type="str"),
    "configuration": dict(
        type="dict",
        options={
            "target": dict(type="str", choices=["ua"], required=True),
            "value": dict(type="str", required=True),
        },
    ),
    "description": dict(type="str"),
    "mode": dict(type="str", choices=["block", "challenge", "whitelist", "js_challenge", "managed_challenge"]),
    "paused": dict(type="bool"),
    "match_on": dict(type="list", elements="str", choices=["configuration", "mode"], default=["configuration"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
