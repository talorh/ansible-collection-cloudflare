#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zone_tracing_rules
short_description: Manage Cloudflare zone tracing rules
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Changes how often matching requests are traced.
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
  rules:
    description:
      - Every tracing rule, in order. A rule that isn't in the list is removed.
      - Required when the object doesn't exist yet.
    type: list
    elements: dict
    suboptions:
      action:
        description:
          - The action.
        type: str
        choices:
          - set_trace_settings
        required: true
      action_parameters:
        description:
          - The action parameters.
        type: dict
        required: true
        suboptions:
          sampling_ratio:
            description:
              - The ratio of requests sampled for tracing, from 0 to 1.
            type: float
            required: true
      description:
        description:
          - The description.
        type: str
        required: true
      enabled:
        description:
          - The enabled.
        type: bool
        required: true
      expression:
        description:
          - A Rules language expression that selects requests.
        type: str
        required: true
  state:
    description:
      - Whether the list of tracing rules should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Zone Settings Write) permission.
seealso:
  - name: Cloudflare documentation for zone tracing rules
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/observability/traces/configuration/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Trace every payment request
  talorh.cloudflare.zone_tracing_rules:
    zone_id: example.com
    rules:
      - description: Payments
        enabled: true
        expression: starts_with(http.request.uri.path, "/payments/")
        action: set_trace_settings
        action_parameters:
          sampling_ratio: 1.0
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
        - Every tracing rule, in order. A rule that isn't in the list is removed.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        action:
          description:
            - The action.
          returned: when Cloudflare returns it
          type: str
        action_parameters:
          description:
            - The action parameters.
          returned: when Cloudflare returns it
          type: dict
          contains:
            sampling_ratio:
              description:
                - The ratio of requests sampled for tracing, from 0 to 1.
              returned: when Cloudflare returns it
              type: float
        description:
          description:
            - The description.
          returned: when Cloudflare returns it
          type: str
        enabled:
          description:
            - The enabled.
          returned: when Cloudflare returns it
          type: bool
        expression:
          description:
            - A Rules language expression that selects requests.
          returned: when Cloudflare returns it
          type: str
    zone_id:
      description:
        - Specify the zone ID.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zone_tracing_rules",
    "fields": {
        "rules": {
            "fields": {
                "action": {"nocase": True},
                "action_parameters": {"fields": {"sampling_ratio": {}}},
                "description": {},
                "enabled": {},
                "expression": {},
            }
        }
    },
    "create": ["PUT", "/zones/{zone_id}/observability/tracing/rules"],
    "read": ["GET", "/zones/{zone_id}/observability/tracing/rules"],
    "update": ["PUT", "/zones/{zone_id}/observability/tracing/rules"],
    "delete": ["DELETE", "/zones/{zone_id}/observability/tracing/rules"],
    "required": ["rules"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "rules": dict(
        type="list",
        elements="dict",
        options={
            "action": dict(type="str", choices=["set_trace_settings"], required=True),
            "action_parameters": dict(
                type="dict",
                required=True,
                options={
                    "sampling_ratio": dict(type="float", required=True),
                },
            ),
            "description": dict(type="str", required=True),
            "enabled": dict(type="bool", required=True),
            "expression": dict(type="str", required=True),
        },
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
