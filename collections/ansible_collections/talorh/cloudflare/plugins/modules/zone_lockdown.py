#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zone_lockdown
short_description: Manage Cloudflare zone lockdown rules
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Limits URLs to a set of addresses.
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
      - The ID of an existing zone lockdown rule.
      - You only need it to change O(urls), or when more than one object matches O(match_on).
    type: str
  configurations:
    description:
      - Who can still reach the URLs.
      - Required when the object doesn't exist yet.
    type: list
    elements: dict
    suboptions:
      target:
        description:
          - The kind of value.
        type: str
        choices:
          - ip
          - ip_range
      value:
        description:
          - The address or CIDR range.
        type: str
  description:
    description:
      - What the rule is for.
    type: str
  paused:
    description:
      - Whether the rule is turned off.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  priority:
    description:
      - The order the rules run in. Rules with a lower number run first.
    type: int
  urls:
    description:
      - The URLs to protect. You can use wildcards.
      - Required when the object doesn't exist yet.
    type: list
    elements: str
  match_on:
    description:
      - The options that identify an existing zone lockdown rule when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - urls
    default:
      - urls
  update_secrets:
    description:
      - When to send values that Cloudflare doesn't show again, such as passwords and keys.
      - With V(on_create) they are sent when the object is created, and may be sent along with other changes.
      - With V(always) they are sent on every run, which always reports a change.
    type: str
    choices:
      - on_create
      - always
    default: on_create
  state:
    description:
      - Whether the zone lockdown rule should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Firewall Services Write) permission.
  - Available on these zone plans - Pro, Business, Enterprise.
seealso:
  - name: Cloudflare documentation for zone lockdown rules
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/waf/tools/zone-lockdown/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Only the office can reach the admin pages
  talorh.cloudflare.zone_lockdown:
    zone_id: example.com
    description: Admin pages
    urls:
      - example.com/admin*
    configurations:
      - target: ip_range
        value: 192.0.2.0/24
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
    configurations:
      description:
        - Who can still reach the URLs.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        target:
          description:
            - The kind of value.
          returned: when Cloudflare returns it
          type: str
        value:
          description:
            - The address or CIDR range.
          returned: when Cloudflare returns it
          type: str
    created_on:
      description:
        - The timestamp of when the rule was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    description:
      description:
        - What the rule is for.
      returned: when Cloudflare returns it
      type: str
      sample: Restrict access to these endpoints to requests from a known IP address
    id:
      description:
        - The unique identifier of the Zone Lockdown rule.
      returned: when Cloudflare returns it
      type: str
      sample: 372e67954025e0ba6aaa6d586b9e0b59
    modified_on:
      description:
        - The timestamp of when the rule was last modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    paused:
      description:
        - Whether the rule is turned off.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    priority:
      description:
        - The order the rules run in. Rules with a lower number run first.
      returned: when Cloudflare returns it
      type: int
    urls:
      description:
        - The URLs to protect. You can use wildcards.
      returned: when Cloudflare returns it
      type: list
      elements: str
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
    "name": "zone_lockdown",
    "fields": {
        "configurations": {"unordered": True, "fields": {"target": {"nocase": True}, "value": {}}},
        "description": {},
        "paused": {},
        "priority": {"hidden": True},
        "urls": {"unordered": True},
    },
    "create": ["POST", "/zones/{zone_id}/firewall/lockdowns"],
    "read": ["GET", "/zones/{zone_id}/firewall/lockdowns/{id}"],
    "update": ["PUT", "/zones/{zone_id}/firewall/lockdowns/{id}"],
    "delete": ["DELETE", "/zones/{zone_id}/firewall/lockdowns/{id}"],
    "list": "/zones/{zone_id}/firewall/lockdowns",
    "match": ["urls"],
    "required": ["configurations", "urls"],
    "defaults": {"paused": False},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "id": dict(type="str"),
    "configurations": dict(
        type="list",
        elements="dict",
        options={
            "target": dict(type="str", choices=["ip", "ip_range"]),
            "value": dict(type="str"),
        },
    ),
    "description": dict(type="str"),
    "paused": dict(type="bool"),
    "priority": dict(type="int"),
    "urls": dict(type="list", elements="str"),
    "match_on": dict(type="list", elements="str", choices=["urls"], default=["urls"]),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
