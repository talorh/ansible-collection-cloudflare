#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: token_validation_rules
short_description: Manage Cloudflare JWT validation rules
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Sets which API endpoints need a valid token, and what happens when it is missing or wrong.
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
      - The ID of an existing JWT validation rule.
      - You only need it to change O(title), or when more than one object matches O(match_on).
    type: str
  action:
    description:
      - Action to take on requests that match operations included in O(selector) and fail O(expression).
      - Required when the object doesn't exist yet.
    type: str
    choices:
      - log
      - block
  description:
    description:
      - What the rule is for.
      - Required when the object doesn't exist yet.
    type: str
  enabled:
    description:
      - Whether the rule runs.
      - Required when the object doesn't exist yet.
    type: bool
  expression:
    description:
      - The tokens to require, such as "is_jwt_valid("<configuration ID>")".
      - Required when the object doesn't exist yet.
    type: str
  position:
    description:
      - Where to put the rule among the others.
    type: dict
    suboptions:
      after:
        description:
          - Move rule to after rule with this ID.
        type: str
      before:
        description:
          - Move rule to before rule with this ID.
        type: str
      index:
        description:
          - Move rule to this position.
        type: int
  selector:
    description:
      - Which endpoints the rule covers.
      - Required when the object doesn't exist yet.
    type: dict
    suboptions:
      exclude:
        description:
          - Ignore operations that were otherwise included by O(selector.include).
        type: list
        elements: dict
        suboptions:
          operation_ids:
            description:
              - Excluded operation IDs.
            type: list
            elements: str
      include:
        description:
          - Select all matching operations.
        type: list
        elements: dict
        suboptions:
          host:
            description:
              - Included hostnames.
            type: list
            elements: str
  title:
    description:
      - The name of the rule.
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing JWT validation rule when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - action
      - expression
      - title
    default:
      - title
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
      - Whether the JWT validation rule should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs at least one of these permissions, depending on what you manage - C(Account API
    Gateway), C(Account API Gateway Read), C(Domain API Gateway), C(Domain API Gateway Read).
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for JWT validation rules
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/api-shield/security/jwt-validation/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Log API calls without a valid token
  talorh.cloudflare.token_validation_rules:
    zone_id: example.com
    title: Require a customer token
    description: Every call to the public API
    action: log
    enabled: true
    expression: is_jwt_valid("52973293-cb04-4a97-8f55-e7d2ad1107dd")
    selector:
      include:
        - host:
            - api.example.com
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
    action:
      description:
        - Action to take on requests that match operations included in V(selector) and fail V(expression).
      returned: when Cloudflare returns it
      type: str
      sample: log
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
    description:
      description:
        - What the rule is for.
      returned: when Cloudflare returns it
      type: str
      sample: Long description for Token Validation Rule
    enabled:
      description:
        - Whether the rule runs.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    expression:
      description:
        - The tokens to require, such as "is_jwt_valid("<configuration ID>")".
      returned: when Cloudflare returns it
      type: str
      sample: is_jwt_valid("52973293-cb04-4a97-8f55-e7d2ad1107dd") or
        is_jwt_valid("46eab8d1-6376-45e3-968f-2c649d77d423")
    id:
      description:
        - UUID.
      returned: when Cloudflare returns it
      type: str
    last_updated:
      description:
        - The last updated.
      returned: when Cloudflare returns it
      type: str
    position:
      description:
        - Where to put the rule among the others.
      returned: when Cloudflare returns it
      type: dict
      contains:
        after:
          description:
            - Move rule to after rule with this ID.
          returned: when Cloudflare returns it
          type: str
        before:
          description:
            - Move rule to before rule with this ID.
          returned: when Cloudflare returns it
          type: str
        index:
          description:
            - Move rule to this position.
          returned: when Cloudflare returns it
          type: int
    selector:
      description:
        - Which endpoints the rule covers.
      returned: when Cloudflare returns it
      type: dict
      contains:
        exclude:
          description:
            - Ignore operations that were otherwise included by V(include).
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            operation_ids:
              description:
                - Excluded operation IDs.
              returned: when Cloudflare returns it
              type: list
              elements: str
        include:
          description:
            - Select all matching operations.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            host:
              description:
                - Included hostnames.
              returned: when Cloudflare returns it
              type: list
              elements: str
    title:
      description:
        - The name of the rule.
      returned: when Cloudflare returns it
      type: str
      sample: Example Token Validation Rule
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
    "name": "token_validation_rules",
    "fields": {
        "action": {"nocase": True},
        "description": {},
        "enabled": {},
        "expression": {},
        "position": {"hidden": True, "fields": {"after": {}, "before": {}, "index": {}}},
        "selector": {"fields": {"exclude": {"fields": {"operation_ids": {}}}, "include": {"fields": {"host": {}}}}},
        "title": {},
    },
    "create": ["POST", "/zones/{zone_id}/token_validation/rules"],
    "read": ["GET", "/zones/{zone_id}/token_validation/rules/{id}"],
    "update": ["PATCH", "/zones/{zone_id}/token_validation/rules/{id}"],
    "delete": ["DELETE", "/zones/{zone_id}/token_validation/rules/{id}"],
    "list": "/zones/{zone_id}/token_validation/rules",
    "match": ["title"],
    "required": ["action", "description", "enabled", "expression", "selector", "title"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "id": dict(type="str"),
    "action": dict(type="str", choices=["log", "block"]),
    "description": dict(type="str"),
    "enabled": dict(type="bool"),
    "expression": dict(type="str"),
    "position": dict(
        type="dict",
        options={
            "after": dict(type="str"),
            "before": dict(type="str"),
            "index": dict(type="int"),
        },
    ),
    "selector": dict(
        type="dict",
        options={
            "exclude": dict(
                type="list",
                elements="dict",
                options={
                    "operation_ids": dict(type="list", elements="str"),
                },
            ),
            "include": dict(
                type="list",
                elements="dict",
                options={
                    "host": dict(type="list", elements="str"),
                },
            ),
        },
    ),
    "title": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["action", "expression", "title"], default=["title"]),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
