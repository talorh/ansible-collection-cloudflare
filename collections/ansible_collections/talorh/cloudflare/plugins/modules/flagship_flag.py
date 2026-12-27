#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: flagship_flag
short_description: Manage Cloudflare Flagship feature flags
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Turns features on or off, or gives people different variations, without a new deployment.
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
  app_id:
    description:
      - The ID or name of the app.
    type: str
    required: true
  key:
    description:
      - The name of the flag in the code.
    type: str
    required: true
  default_variation:
    description:
      - Variation served when no rule matches or the flag is disabled. Must be a key in O(variations).
      - Required when the object doesn't exist yet.
    type: str
  description:
    description:
      - Optional operator-facing description. It does not affect flag evaluation.
    type: str
  enabled:
    description:
      - When false, the flag bypasses all rules and always serves O(default_variation).
      - Required when the object doesn't exist yet.
    type: bool
  metadata:
    description:
      - Key-value metadata associated with the flag. V(null) or an empty object clears existing metadata;
        omission semantics depend on the endpoint (PUT clears it, PATCH preserves it).
    type: dict
  rules:
    description:
      - Who gets which variation. Use an empty list to give everybody the default.
      - Required when the object doesn't exist yet.
    type: list
    elements: dict
    suboptions:
      conditions:
        description:
          - Conditions the context must satisfy for this rule to match. An empty array matches all contexts.
        type: list
        elements: dict
        required: true
        suboptions:
          attribute:
            description:
              - The attribute.
            type: str
          clauses:
            description:
              - The clauses.
            type: list
            elements: dict
            suboptions:
              attribute:
                description:
                  - The attribute.
                type: str
              clauses:
                description:
                  - The clauses.
                type: list
                elements: dict
                suboptions:
                  attribute:
                    description:
                      - The attribute.
                    type: str
                  clauses:
                    description:
                      - The clauses.
                    type: list
                    elements: dict
                    suboptions:
                      attribute:
                        description:
                          - The attribute.
                        type: str
                      clauses:
                        description:
                          - The clauses.
                        type: list
                        elements: dict
                        suboptions:
                          attribute:
                            description:
                              - The attribute.
                            type: str
                          clauses:
                            description:
                              - The clauses.
                            type: list
                            elements: dict
                            suboptions:
                              attribute:
                                description:
                                  - The attribute.
                                type: str
                                required: true
                              operator:
                                description:
                                  - The operator.
                                type: str
                                choices:
                                  - equals
                                  - not_equals
                                  - greater_than
                                  - less_than
                                  - greater_than_or_equals
                                  - less_than_or_equals
                                  - contains
                                  - starts_with
                                  - ends_with
                                  - in
                                  - not_in
                                  - has
                                  - not_has
                                required: true
                              value:
                                description:
                                  - Value to compare against the context attribute. Must be an array for V(in)
                                    and V(not_in); numeric and ISO-8601 datetime strings are accepted by the
                                    ordering operators.
                                type: str
                                required: true
                          logical_operator:
                            description:
                              - The logical operator.
                            type: str
                            choices:
                              - AND
                              - OR
                          operator:
                            description:
                              - The operator.
                            type: str
                            choices:
                              - equals
                              - not_equals
                              - greater_than
                              - less_than
                              - greater_than_or_equals
                              - less_than_or_equals
                              - contains
                              - starts_with
                              - ends_with
                              - in
                              - not_in
                              - has
                              - not_has
                          value:
                            description:
                              - Value to compare against the context attribute. Must be an array for V(in) and
                                V(not_in); numeric and ISO-8601 datetime strings are accepted by the ordering
                                operators.
                            type: str
                      logical_operator:
                        description:
                          - The logical operator.
                        type: str
                        choices:
                          - AND
                          - OR
                      operator:
                        description:
                          - The operator.
                        type: str
                        choices:
                          - equals
                          - not_equals
                          - greater_than
                          - less_than
                          - greater_than_or_equals
                          - less_than_or_equals
                          - contains
                          - starts_with
                          - ends_with
                          - in
                          - not_in
                          - has
                          - not_has
                      value:
                        description:
                          - Value to compare against the context attribute. Must be an array for V(in) and
                            V(not_in); numeric and ISO-8601 datetime strings are accepted by the ordering
                            operators.
                        type: str
                  logical_operator:
                    description:
                      - The logical operator.
                    type: str
                    choices:
                      - AND
                      - OR
                  operator:
                    description:
                      - The operator.
                    type: str
                    choices:
                      - equals
                      - not_equals
                      - greater_than
                      - less_than
                      - greater_than_or_equals
                      - less_than_or_equals
                      - contains
                      - starts_with
                      - ends_with
                      - in
                      - not_in
                      - has
                      - not_has
                  value:
                    description:
                      - Value to compare against the context attribute. Must be an array for V(in) and
                        V(not_in); numeric and ISO-8601 datetime strings are accepted by the ordering
                        operators.
                    type: str
              logical_operator:
                description:
                  - The logical operator.
                type: str
                choices:
                  - AND
                  - OR
              operator:
                description:
                  - The operator.
                type: str
                choices:
                  - equals
                  - not_equals
                  - greater_than
                  - less_than
                  - greater_than_or_equals
                  - less_than_or_equals
                  - contains
                  - starts_with
                  - ends_with
                  - in
                  - not_in
                  - has
                  - not_has
              value:
                description:
                  - Value to compare against the context attribute. Must be an array for V(in) and V(not_in);
                    numeric and ISO-8601 datetime strings are accepted by the ordering operators.
                type: str
          logical_operator:
            description:
              - The logical operator.
            type: str
            choices:
              - AND
              - OR
          operator:
            description:
              - The operator.
            type: str
            choices:
              - equals
              - not_equals
              - greater_than
              - less_than
              - greater_than_or_equals
              - less_than_or_equals
              - contains
              - starts_with
              - ends_with
              - in
              - not_in
              - has
              - not_has
          value:
            description:
              - Value to compare against the context attribute. Must be an array for V(in) and V(not_in);
                numeric and ISO-8601 datetime strings are accepted by the ordering operators.
            type: str
      priority:
        description:
          - Evaluation order; lower numbers are evaluated first. Must be unique across the flag's rules.
        type: int
        required: true
      rollout:
        description:
          - The rollout.
        type: dict
        suboptions:
          attribute:
            description:
              - Context attribute used for sticky bucketing. Defaults to V(targetingKey). If absent at
                evaluation time, bucketing is random per request.
            type: str
          percentage:
            description:
              - Percentage of matching traffic (0–100, up to 2 decimal places) served this variation. For
                multi-way splits, use cumulative upper bounds across rules (e.g. 30, 70, 100).
            type: float
            required: true
      serve_variation:
        description:
          - Variation served when this rule matches. Must be a key in O(variations).
        type: str
        required: true
  type:
    description:
      - Deprecated compatibility field. Omit it; the API ignores this value and infers the type from the
        flag's variations.
      - Deprecated by Cloudflare. This attribute is deprecated.
    type: str
    choices:
      - boolean
      - string
      - number
      - json
  variations:
    description:
      - The values the flag can have, by name.
      - Required when the object doesn't exist yet.
    type: dict
  state:
    description:
      - Whether the feature flag should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Flagship Write) permission.
seealso:
  - name: Cloudflare documentation for Flagship feature flags
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/flagship/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Try the new checkout with a tenth of the visitors
  talorh.cloudflare.flagship_flag:
    account_id: Example Bank
    app_id: '{{ shop_app.id }}'
    key: new-checkout
    enabled: true
    variations:
      "on": true
      "off": false
    default_variation: "off"
    rules:
      - priority: 1
        conditions: []
        serve_variation: "on"
        rollout:
          percentage: 10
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
        - Cloudflare account ID that owns the Flagship app.
      returned: when Cloudflare returns it
      type: str
    default_variation:
      description:
        - Variation served when no rule matches or the flag is disabled. Must be a key in V(variations).
      returned: when Cloudflare returns it
      type: str
    description:
      description:
        - Optional operator-facing description. It does not affect flag evaluation.
      returned: when Cloudflare returns it
      type: str
    enabled:
      description:
        - When false, the flag bypasses all rules and always serves V(default_variation).
      returned: when Cloudflare returns it
      type: bool
    key:
      description:
        - The name of the flag in the code.
      returned: when Cloudflare returns it
      type: str
    metadata:
      description:
        - Key-value metadata associated with the flag. V(null) or an empty object clears existing metadata;
          omission semantics depend on the endpoint (PUT clears it, PATCH preserves it).
      returned: when Cloudflare returns it
      type: dict
    rules:
      description:
        - Who gets which variation. Use an empty list to give everybody the default.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        conditions:
          description:
            - Conditions the context must satisfy for this rule to match. An empty array matches all contexts.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            attribute:
              description:
                - The attribute.
              returned: when Cloudflare returns it
              type: str
            clauses:
              description:
                - The clauses.
              returned: when Cloudflare returns it
              type: list
              elements: dict
              contains:
                attribute:
                  description:
                    - The attribute.
                  returned: when Cloudflare returns it
                  type: str
                clauses:
                  description:
                    - The clauses.
                  returned: when Cloudflare returns it
                  type: list
                  elements: dict
                  contains:
                    attribute:
                      description:
                        - The attribute.
                      returned: when Cloudflare returns it
                      type: str
                    clauses:
                      description:
                        - The clauses.
                      returned: when Cloudflare returns it
                      type: list
                      elements: dict
                      contains:
                        attribute:
                          description:
                            - The attribute.
                          returned: when Cloudflare returns it
                          type: str
                        clauses:
                          description:
                            - The clauses.
                          returned: when Cloudflare returns it
                          type: list
                          elements: dict
                          contains:
                            attribute:
                              description:
                                - The attribute.
                              returned: when Cloudflare returns it
                              type: str
                            clauses:
                              description:
                                - The clauses.
                              returned: when Cloudflare returns it
                              type: list
                              elements: dict
                              contains:
                                attribute:
                                  description:
                                    - The attribute.
                                  returned: when Cloudflare returns it
                                  type: str
                                operator:
                                  description:
                                    - The operator.
                                  returned: when Cloudflare returns it
                                  type: str
                                value:
                                  description:
                                    - Value to compare against the context attribute. Must be an array for
                                      V(in) and V(not_in); numeric and ISO-8601 datetime strings are accepted
                                      by the ordering operators.
                                  returned: when Cloudflare returns it
                                  type: str
                            logical_operator:
                              description:
                                - The logical operator.
                              returned: when Cloudflare returns it
                              type: str
                            operator:
                              description:
                                - The operator.
                              returned: when Cloudflare returns it
                              type: str
                            value:
                              description:
                                - Value to compare against the context attribute. Must be an array for V(in)
                                  and V(not_in); numeric and ISO-8601 datetime strings are accepted by the
                                  ordering operators.
                              returned: when Cloudflare returns it
                              type: str
                        logical_operator:
                          description:
                            - The logical operator.
                          returned: when Cloudflare returns it
                          type: str
                        operator:
                          description:
                            - The operator.
                          returned: when Cloudflare returns it
                          type: str
                        value:
                          description:
                            - Value to compare against the context attribute. Must be an array for V(in) and
                              V(not_in); numeric and ISO-8601 datetime strings are accepted by the ordering
                              operators.
                          returned: when Cloudflare returns it
                          type: str
                    logical_operator:
                      description:
                        - The logical operator.
                      returned: when Cloudflare returns it
                      type: str
                    operator:
                      description:
                        - The operator.
                      returned: when Cloudflare returns it
                      type: str
                    value:
                      description:
                        - Value to compare against the context attribute. Must be an array for V(in) and
                          V(not_in); numeric and ISO-8601 datetime strings are accepted by the ordering
                          operators.
                      returned: when Cloudflare returns it
                      type: str
                logical_operator:
                  description:
                    - The logical operator.
                  returned: when Cloudflare returns it
                  type: str
                operator:
                  description:
                    - The operator.
                  returned: when Cloudflare returns it
                  type: str
                value:
                  description:
                    - Value to compare against the context attribute. Must be an array for V(in) and
                      V(not_in); numeric and ISO-8601 datetime strings are accepted by the ordering operators.
                  returned: when Cloudflare returns it
                  type: str
            logical_operator:
              description:
                - The logical operator.
              returned: when Cloudflare returns it
              type: str
            operator:
              description:
                - The operator.
              returned: when Cloudflare returns it
              type: str
            value:
              description:
                - Value to compare against the context attribute. Must be an array for V(in) and V(not_in);
                  numeric and ISO-8601 datetime strings are accepted by the ordering operators.
              returned: when Cloudflare returns it
              type: str
        priority:
          description:
            - Evaluation order; lower numbers are evaluated first. Must be unique across the flag's rules.
          returned: when Cloudflare returns it
          type: int
        rollout:
          description:
            - The rollout.
          returned: when Cloudflare returns it
          type: dict
          contains:
            attribute:
              description:
                - Context attribute used for sticky bucketing. Defaults to V(targetingKey). If absent at
                  evaluation time, bucketing is random per request.
              returned: when Cloudflare returns it
              type: str
            percentage:
              description:
                - Percentage of matching traffic (0–100, up to 2 decimal places) served this variation. For
                  multi-way splits, use cumulative upper bounds across rules (e.g. 30, 70, 100).
              returned: when Cloudflare returns it
              type: float
        serve_variation:
          description:
            - Variation served when this rule matches. Must be a key in V(variations).
          returned: when Cloudflare returns it
          type: str
    type:
      description:
        - Deprecated compatibility field. Omit it; the API ignores this value and infers the type from the
          flag's variations.
      returned: when Cloudflare returns it
      type: str
    updated_at:
      description:
        - The updated at.
      returned: when Cloudflare returns it
      type: str
    updated_by:
      description:
        - The updated by.
      returned: when Cloudflare returns it
      type: str
    variations:
      description:
        - The values the flag can have, by name.
      returned: when Cloudflare returns it
      type: dict
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "flagship_flag",
    "fields": {
        "default_variation": {},
        "description": {},
        "enabled": {},
        "metadata": {"map": True},
        "rules": {
            "fields": {
                "conditions": {
                    "fields": {
                        "attribute": {},
                        "clauses": {
                            "fields": {
                                "attribute": {},
                                "clauses": {
                                    "fields": {
                                        "attribute": {},
                                        "clauses": {
                                            "fields": {
                                                "attribute": {},
                                                "clauses": {
                                                    "fields": {
                                                        "attribute": {},
                                                        "clauses": {
                                                            "fields": {
                                                                "attribute": {},
                                                                "operator": {"nocase": True},
                                                                "value": {},
                                                            }
                                                        },
                                                        "logical_operator": {"nocase": True},
                                                        "operator": {"nocase": True},
                                                        "value": {},
                                                    }
                                                },
                                                "logical_operator": {"nocase": True},
                                                "operator": {"nocase": True},
                                                "value": {},
                                            }
                                        },
                                        "logical_operator": {"nocase": True},
                                        "operator": {"nocase": True},
                                        "value": {},
                                    }
                                },
                                "logical_operator": {"nocase": True},
                                "operator": {"nocase": True},
                                "value": {},
                            }
                        },
                        "logical_operator": {"nocase": True},
                        "operator": {"nocase": True},
                        "value": {},
                    }
                },
                "priority": {},
                "rollout": {"fields": {"attribute": {}, "percentage": {}}},
                "serve_variation": {},
            }
        },
        "type": {"nocase": True},
        "variations": {"map": True},
        "key": {},
    },
    "create": ["POST", "/accounts/{account_id}/flagship/apps/{app_id}/flags"],
    "read": ["GET", "/accounts/{account_id}/flagship/apps/{app_id}/flags/{key}"],
    "update": ["PUT", "/accounts/{account_id}/flagship/apps/{app_id}/flags/{key}"],
    "delete": ["DELETE", "/accounts/{account_id}/flagship/apps/{app_id}/flags/{key}"],
    "id": "key",
    "required": ["default_variation", "enabled", "rules", "variations"],
    "path_refs": {"app_id": "flagship_app"},
    "targets": {
        "flagship_app": {
            "label": "Flagship app",
            "list": "/accounts/{account_id}/flagship/apps",
            "name": "name",
            "id": "id",
        }
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "app_id": dict(type="str", required=True),
    "key": dict(type="str", required=True, no_log=False),
    "default_variation": dict(type="str"),
    "description": dict(type="str"),
    "enabled": dict(type="bool"),
    "metadata": dict(type="dict"),
    "rules": dict(
        type="list",
        elements="dict",
        options={
            "conditions": dict(
                type="list",
                elements="dict",
                required=True,
                options={
                    "attribute": dict(type="str"),
                    "clauses": dict(
                        type="list",
                        elements="dict",
                        options={
                            "attribute": dict(type="str"),
                            "clauses": dict(
                                type="list",
                                elements="dict",
                                options={
                                    "attribute": dict(type="str"),
                                    "clauses": dict(
                                        type="list",
                                        elements="dict",
                                        options={
                                            "attribute": dict(type="str"),
                                            "clauses": dict(
                                                type="list",
                                                elements="dict",
                                                options={
                                                    "attribute": dict(type="str"),
                                                    "clauses": dict(
                                                        type="list",
                                                        elements="dict",
                                                        options={
                                                            "attribute": dict(type="str", required=True),
                                                            "operator": dict(
                                                                type="str",
                                                                choices=[
                                                                    "equals",
                                                                    "not_equals",
                                                                    "greater_than",
                                                                    "less_than",
                                                                    "greater_than_or_equals",
                                                                    "less_than_or_equals",
                                                                    "contains",
                                                                    "starts_with",
                                                                    "ends_with",
                                                                    "in",
                                                                    "not_in",
                                                                    "has",
                                                                    "not_has",
                                                                ],
                                                                required=True,
                                                            ),
                                                            "value": dict(type="str", required=True),
                                                        },
                                                    ),
                                                    "logical_operator": dict(type="str", choices=["AND", "OR"]),
                                                    "operator": dict(
                                                        type="str",
                                                        choices=[
                                                            "equals",
                                                            "not_equals",
                                                            "greater_than",
                                                            "less_than",
                                                            "greater_than_or_equals",
                                                            "less_than_or_equals",
                                                            "contains",
                                                            "starts_with",
                                                            "ends_with",
                                                            "in",
                                                            "not_in",
                                                            "has",
                                                            "not_has",
                                                        ],
                                                    ),
                                                    "value": dict(type="str"),
                                                },
                                            ),
                                            "logical_operator": dict(type="str", choices=["AND", "OR"]),
                                            "operator": dict(
                                                type="str",
                                                choices=[
                                                    "equals",
                                                    "not_equals",
                                                    "greater_than",
                                                    "less_than",
                                                    "greater_than_or_equals",
                                                    "less_than_or_equals",
                                                    "contains",
                                                    "starts_with",
                                                    "ends_with",
                                                    "in",
                                                    "not_in",
                                                    "has",
                                                    "not_has",
                                                ],
                                            ),
                                            "value": dict(type="str"),
                                        },
                                    ),
                                    "logical_operator": dict(type="str", choices=["AND", "OR"]),
                                    "operator": dict(
                                        type="str",
                                        choices=[
                                            "equals",
                                            "not_equals",
                                            "greater_than",
                                            "less_than",
                                            "greater_than_or_equals",
                                            "less_than_or_equals",
                                            "contains",
                                            "starts_with",
                                            "ends_with",
                                            "in",
                                            "not_in",
                                            "has",
                                            "not_has",
                                        ],
                                    ),
                                    "value": dict(type="str"),
                                },
                            ),
                            "logical_operator": dict(type="str", choices=["AND", "OR"]),
                            "operator": dict(
                                type="str",
                                choices=[
                                    "equals",
                                    "not_equals",
                                    "greater_than",
                                    "less_than",
                                    "greater_than_or_equals",
                                    "less_than_or_equals",
                                    "contains",
                                    "starts_with",
                                    "ends_with",
                                    "in",
                                    "not_in",
                                    "has",
                                    "not_has",
                                ],
                            ),
                            "value": dict(type="str"),
                        },
                    ),
                    "logical_operator": dict(type="str", choices=["AND", "OR"]),
                    "operator": dict(
                        type="str",
                        choices=[
                            "equals",
                            "not_equals",
                            "greater_than",
                            "less_than",
                            "greater_than_or_equals",
                            "less_than_or_equals",
                            "contains",
                            "starts_with",
                            "ends_with",
                            "in",
                            "not_in",
                            "has",
                            "not_has",
                        ],
                    ),
                    "value": dict(type="str"),
                },
            ),
            "priority": dict(type="int", required=True),
            "rollout": dict(
                type="dict",
                options={
                    "attribute": dict(type="str"),
                    "percentage": dict(type="float", required=True),
                },
            ),
            "serve_variation": dict(type="str", required=True),
        },
    ),
    "type": dict(type="str", choices=["boolean", "string", "number", "json"]),
    "variations": dict(type="dict"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
