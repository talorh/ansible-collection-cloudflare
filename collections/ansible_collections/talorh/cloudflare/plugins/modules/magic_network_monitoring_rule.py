#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: magic_network_monitoring_rule
short_description: Manage Cloudflare Network Flow rules
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Tells you when traffic to your networks goes over a limit, and can start Magic Transit automatically.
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
      - The ID of an existing Network Flow rule.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  automatic_advertisement:
    description:
      - Whether to start announcing the networks through Magic Transit when the rule fires.
      - Required when the object doesn't exist yet.
    type: bool
  bandwidth_threshold:
    description:
      - The number of bits per second for the rule. When this value is exceeded for the set duration, an alert
        notification is sent. Minimum of 1 and no maximum.
    type: float
  duration:
    description:
      - The amount of time that the rule threshold must be exceeded to send an alert notification. The final
        value must be equivalent to one of the following 8 values
        ["1m","5m","10m","15m","20m","30m","45m","60m"].
    type: str
    choices:
      - 1m
      - 5m
      - 10m
      - 15m
      - 20m
      - 30m
      - 45m
      - 60m
  name:
    description:
      - The name of the rule. Use letters, numbers, underscores, hyphens, full stops and tildes, but no
        spaces.
      - Required when the object doesn't exist yet.
    type: str
  packet_threshold:
    description:
      - The number of packets per second for the rule. When this value is exceeded for the set duration, an
        alert notification is sent. Minimum of 1 and no maximum.
    type: float
  prefix_match:
    description:
      - Prefix match type to be applied for a prefix auto advertisement when using an advanced_ddos rule.
    type: str
    choices:
      - exact
      - subnet
      - supernet
  prefixes:
    description:
      - The networks to watch.
      - Required when the object doesn't exist yet.
    type: list
    elements: str
  type:
    description:
      - MNM rule type.
      - Required when the object doesn't exist yet.
    type: str
    choices:
      - threshold
      - zscore
      - advanced_ddos
  zscore_sensitivity:
    description:
      - Level of sensitivity set for zscore rules.
    type: str
    choices:
      - low
      - medium
      - high
  zscore_target:
    description:
      - Target of the zscore rule analysis.
    type: str
    choices:
      - bits
      - packets
  match_on:
    description:
      - The options that identify an existing Network Flow rule when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - bandwidth_threshold
      - duration
      - name
      - packet_threshold
      - prefix_match
      - type
      - zscore_sensitivity
      - zscore_target
    default:
      - name
  state:
    description:
      - Whether the Network Flow rule should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Magic Network Monitoring Config Write) permission.
seealso:
  - name: Cloudflare documentation for Network Flow rules
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/network-flow/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Report more than 1 Gbps to the web servers
  talorh.cloudflare.magic_network_monitoring_rule:
    account_id: Example Bank
    name: web-servers-1gbps
    type: threshold
    prefixes:
      - 192.0.2.0/24
    bandwidth_threshold: 1000000000
    duration: 5m
    automatic_advertisement: false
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
    automatic_advertisement:
      description:
        - Whether to start announcing the networks through Magic Transit when the rule fires.
      returned: when Cloudflare returns it
      type: bool
    bandwidth_threshold:
      description:
        - The number of bits per second for the rule. When this value is exceeded for the set duration, an
          alert notification is sent. Minimum of 1 and no maximum.
      returned: when Cloudflare returns it
      type: float
      sample: 1000
    duration:
      description:
        - The amount of time that the rule threshold must be exceeded to send an alert notification. The final
          value must be equivalent to one of the following 8 values
          ["1m","5m","10m","15m","20m","30m","45m","60m"].
      returned: when Cloudflare returns it
      type: str
      sample: 300s
    id:
      description:
        - The id of the rule. Must be unique.
      returned: when Cloudflare returns it
      type: str
      sample: 2890e6fa406311ed9b5a23f70f6fb8cf
    name:
      description:
        - The name of the rule. Use letters, numbers, underscores, hyphens, full stops and tildes, but no
          spaces.
      returned: when Cloudflare returns it
      type: str
      sample: my_rule_1
    packet_threshold:
      description:
        - The number of packets per second for the rule. When this value is exceeded for the set duration, an
          alert notification is sent. Minimum of 1 and no maximum.
      returned: when Cloudflare returns it
      type: float
      sample: 10000
    prefix_match:
      description:
        - Prefix match type to be applied for a prefix auto advertisement when using an advanced_ddos rule.
      returned: when Cloudflare returns it
      type: str
      sample: exact
    prefixes:
      description:
        - The networks to watch.
      returned: when Cloudflare returns it
      type: list
      elements: str
    type:
      description:
        - MNM rule type.
      returned: when Cloudflare returns it
      type: str
      sample: zscore
    zscore_sensitivity:
      description:
        - Level of sensitivity set for zscore rules.
      returned: when Cloudflare returns it
      type: str
      sample: high
    zscore_target:
      description:
        - Target of the zscore rule analysis.
      returned: when Cloudflare returns it
      type: str
      sample: bits
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "magic_network_monitoring_rule",
    "fields": {
        "automatic_advertisement": {},
        "bandwidth_threshold": {},
        "duration": {"nocase": True, "duration": True},
        "name": {},
        "packet_threshold": {},
        "prefix_match": {"nocase": True},
        "prefixes": {"unordered": True},
        "type": {"nocase": True},
        "zscore_sensitivity": {"nocase": True},
        "zscore_target": {"nocase": True},
    },
    "create": ["POST", "/accounts/{account_id}/mnm/rules"],
    "read": ["GET", "/accounts/{account_id}/mnm/rules/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/mnm/rules/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/mnm/rules/{id}"],
    "list": "/accounts/{account_id}/mnm/rules",
    "match": ["name"],
    "required": ["automatic_advertisement", "name", "prefixes", "type"],
    "defaults": {"duration": "1m"},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "automatic_advertisement": dict(type="bool"),
    "bandwidth_threshold": dict(type="float"),
    "duration": dict(type="str", choices=["1m", "5m", "10m", "15m", "20m", "30m", "45m", "60m"]),
    "name": dict(type="str"),
    "packet_threshold": dict(type="float"),
    "prefix_match": dict(type="str", choices=["exact", "subnet", "supernet"]),
    "prefixes": dict(type="list", elements="str"),
    "type": dict(type="str", choices=["threshold", "zscore", "advanced_ddos"]),
    "zscore_sensitivity": dict(type="str", choices=["low", "medium", "high"]),
    "zscore_target": dict(type="str", choices=["bits", "packets"]),
    "match_on": dict(
        type="list",
        elements="str",
        choices=[
            "bandwidth_threshold",
            "duration",
            "name",
            "packet_threshold",
            "prefix_match",
            "type",
            "zscore_sensitivity",
            "zscore_target",
        ],
        default=["name"],
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
