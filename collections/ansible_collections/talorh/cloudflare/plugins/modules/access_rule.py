#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: access_rule
short_description: Manage Cloudflare IP Access rules
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Allows, blocks or challenges an address, range, network or country.
  - Cloudflare recommends WAF custom rules with M(talorh.cloudflare.ruleset) for new rules.
extends_documentation_fragment:
  - talorh.cloudflare.auth
  - talorh.cloudflare.attributes
options:
  account_id:
    description:
      - The ID or name of the account.
      - Set this for an account, or O(zone_id) instead. Exactly one is required.
    type: str
  zone_id:
    description:
      - The ID or name of the zone.
      - Set this for a zone, or O(account_id) instead. Exactly one is required.
    type: str
  id:
    description:
      - The ID of an existing IP Access rule.
      - You only need it to change O(configuration), or when more than one object matches O(match_on).
    type: str
  configuration:
    description:
      - What the rule applies to.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: dict
    suboptions:
      target:
        description:
          - The kind of value. Use V(ip6) for an IPv6 address.
        type: str
        choices:
          - ip
          - ip6
          - ip_range
          - asn
          - country
      value:
        description:
          - The address, CIDR range, ASN such as V(AS64496), or two-letter country code.
        type: str
  mode:
    description:
      - What to do. V(whitelist) lets the traffic through without further checks.
      - Required when the object doesn't exist yet.
    type: str
    choices:
      - block
      - challenge
      - whitelist
      - js_challenge
      - managed_challenge
  notes:
    description:
      - Why the rule exists.
    type: str
  match_on:
    description:
      - The options that identify an existing IP Access rule when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - configuration
      - mode
    default:
      - configuration
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
  state:
    description:
      - Whether the IP Access rule should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs at least one of these permissions, depending on what you manage - C(Account Firewall
    Access Rules Write), C(Firewall Services Write).
seealso:
  - name: Cloudflare documentation for IP Access rules
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/waf/tools/ip-access-rules/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Always allow the monitoring service
  talorh.cloudflare.access_rule:
    zone_id: example.com
    configuration:
      target: ip
      value: 192.0.2.25
    mode: whitelist
    notes: Uptime monitoring
    state: present
- name: Challenge a network in every zone of the account
  talorh.cloudflare.access_rule:
    account_id: Example Bank
    configuration:
      target: asn
      value: AS64496
    mode: managed_challenge
    notes: Scraping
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
        - The Account ID to use for this endpoint. Mutually exclusive with the Zone ID.
      returned: when Cloudflare returns it
      type: str
    allowed_modes:
      description:
        - The available actions that a rule can apply to a matched request.
      returned: when Cloudflare returns it
      type: list
      elements: str
    configuration:
      description:
        - What the rule applies to.
      returned: when Cloudflare returns it
      type: dict
      contains:
        target:
          description:
            - The kind of value. Use V(ip6) for an IPv6 address.
          returned: when Cloudflare returns it
          type: str
        value:
          description:
            - The address, CIDR range, ASN such as V(AS64496), or two-letter country code.
          returned: when Cloudflare returns it
          type: str
    created_on:
      description:
        - The timestamp of when the rule was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    id:
      description:
        - The unique identifier of the IP Access rule.
      returned: when Cloudflare returns it
      type: str
      sample: 92f17202ed8bd63d69a66b86a49a8f6b
    mode:
      description:
        - What to do. V(whitelist) lets the traffic through without further checks.
      returned: when Cloudflare returns it
      type: str
    modified_on:
      description:
        - The timestamp of when the rule was last modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    notes:
      description:
        - Why the rule exists.
      returned: when Cloudflare returns it
      type: str
      sample: This rule is enabled because of an event that occurred on date X.
    scope:
      description:
        - All zones owned by the user will have the rule applied.
      returned: when Cloudflare returns it
      type: dict
      contains:
        email:
          description:
            - The contact email address of the user.
          returned: when Cloudflare returns it
          type: str
        id:
          description:
            - Defines an identifier.
          returned: when Cloudflare returns it
          type: str
        type:
          description:
            - Defines the scope of the rule.
          returned: when Cloudflare returns it
          type: str
    zone_id:
      description:
        - The Zone ID to use for this endpoint. Mutually exclusive with the Account ID.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.security import AccessRule
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
)

DEFINITION = {
    "name": "access_rule",
    "fields": {
        "configuration": {"fields": {"target": {"nocase": True}, "value": {"nocase": True}}},
        "mode": {"nocase": True},
        "notes": {},
    },
    "create": ["POST", "/{scope}/firewall/access_rules/rules"],
    "read": ["GET", "/{scope}/firewall/access_rules/rules/{id}"],
    "update": ["PATCH", "/{scope}/firewall/access_rules/rules/{id}"],
    "delete": ["DELETE", "/{scope}/firewall/access_rules/rules/{id}"],
    "list": "/{scope}/firewall/access_rules/rules",
    "match": ["configuration"],
    "query": {"configuration.value": "configuration.value", "configuration.target": "configuration.target"},
    "required": ["configuration", "mode"],
    "immutable": ["configuration"],
}

ARGUMENT_SPEC = {
    "account_id": dict(type="str"),
    "zone_id": dict(type="str"),
    "id": dict(type="str"),
    "configuration": dict(
        type="dict",
        options={
            "target": dict(type="str", choices=["ip", "ip6", "ip_range", "asn", "country"]),
            "value": dict(type="str"),
        },
    ),
    "mode": dict(type="str", choices=["block", "challenge", "whitelist", "js_challenge", "managed_challenge"]),
    "notes": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["configuration", "mode"], default=["configuration"]),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(
        DEFINITION,
        ARGUMENT_SPEC,
        resource_class=AccessRule,
        mutually_exclusive=[("account_id", "zone_id")],
        required_one_of=[("account_id", "zone_id")],
    )


if __name__ == "__main__":
    main()
