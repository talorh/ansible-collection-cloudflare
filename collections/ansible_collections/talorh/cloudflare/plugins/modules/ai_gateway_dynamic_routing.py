#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: ai_gateway_dynamic_routing
short_description: Manage Cloudflare AI Gateway dynamic routes
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Chooses which AI model answers a request, with conditions, limits and fallbacks.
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
      - The ID of an existing dynamic route.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  gateway_id:
    description:
      - The name of the gateway.
    type: str
    required: true
  elements:
    description:
      - The steps of the route. A change creates a new version and deploys it.
      - Required when the object doesn't exist yet.
    type: list
    elements: dict
    suboptions:
      id:
        description:
          - The ID.
        type: str
        required: true
      outputs:
        description:
          - The outputs.
        type: dict
        required: true
        suboptions:
          element_id:
            description:
              - The element ID.
            type: str
          fallback:
            description:
              - The fallback.
            type: dict
            suboptions:
              element_id:
                description:
                  - The element ID.
                type: str
                required: true
          "false":
            description:
              - The false.
            type: dict
            suboptions:
              element_id:
                description:
                  - The element ID.
                type: str
                required: true
          next:
            description:
              - The next.
            type: dict
            suboptions:
              element_id:
                description:
                  - The element ID.
                type: str
                required: true
          success:
            description:
              - The success.
            type: dict
            suboptions:
              element_id:
                description:
                  - The element ID.
                type: str
                required: true
          "true":
            description:
              - The true.
            type: dict
            suboptions:
              element_id:
                description:
                  - The element ID.
                type: str
                required: true
      properties:
        description:
          - The properties.
        type: dict
        suboptions:
          conditions:
            description:
              - The conditions.
            type: str
          key:
            description:
              - The key.
            type: str
          limit:
            description:
              - The limit.
            type: float
          limit_type:
            description:
              - The limit type.
            type: str
            choices:
              - count
              - cost
          model:
            description:
              - The model.
            type: str
          retries:
            description:
              - The retries.
            type: float
          timeout:
            description:
              - The timeout.
            type: float
          window:
            description:
              - The window.
            type: float
          provider:
            description:
              - The provider.
            type: str
      type:
        description:
          - The type.
        type: str
        choices:
          - start
          - conditional
          - percentage
          - rate
          - model
          - end
        required: true
  name:
    description:
      - The name of the route.
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing dynamic route when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
    default:
      - name
  state:
    description:
      - Whether the dynamic route should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(AI Gateway Write) permission.
seealso:
  - name: Cloudflare documentation for AI Gateway dynamic routes
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/ai-gateway/features/routing/dynamic-routing/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Fall back to a second model
  talorh.cloudflare.ai_gateway_dynamic_routing:
    account_id: Example Bank
    gateway_id: customer-service
    name: chat
    elements:
      - id: start
        type: start
        outputs:
          next:
            element_id: first
      - id: first
        type: model
        properties:
          provider: workers-ai
          model: '@cf/meta/llama-3.3-70b-instruct-fp8-fast'
          retries: 1
          timeout: 10000
        outputs:
          success:
            element_id: end
          fallback:
            element_id: second
      - id: second
        type: model
        properties:
          provider: workers-ai
          model: '@cf/meta/llama-3.1-8b-instruct-fast'
          retries: 1
          timeout: 10000
        outputs:
          success:
            element_id: end
          fallback:
            element_id: end
      - id: end
        type: end
        outputs: {}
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
        - The created at.
      returned: when Cloudflare returns it
      type: str
    deployment:
      description:
        - The deployment.
      returned: when Cloudflare returns it
      type: dict
      contains:
        created_at:
          description:
            - The created at.
          returned: when Cloudflare returns it
          type: str
        deployment_id:
          description:
            - The deployment ID.
          returned: when Cloudflare returns it
          type: str
        version_id:
          description:
            - The version ID.
          returned: when Cloudflare returns it
          type: str
    elements:
      description:
        - The steps of the route. A change creates a new version and deploys it.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        id:
          description:
            - The ID.
          returned: when Cloudflare returns it
          type: str
        outputs:
          description:
            - The outputs.
          returned: when Cloudflare returns it
          type: dict
          contains:
            element_id:
              description:
                - The element ID.
              returned: when Cloudflare returns it
              type: str
            fallback:
              description:
                - The fallback.
              returned: when Cloudflare returns it
              type: dict
              contains:
                element_id:
                  description:
                    - The element ID.
                  returned: when Cloudflare returns it
                  type: str
            "false":
              description:
                - The false.
              returned: when Cloudflare returns it
              type: dict
              contains:
                element_id:
                  description:
                    - The element ID.
                  returned: when Cloudflare returns it
                  type: str
            next:
              description:
                - The next.
              returned: when Cloudflare returns it
              type: dict
              contains:
                element_id:
                  description:
                    - The element ID.
                  returned: when Cloudflare returns it
                  type: str
            success:
              description:
                - The success.
              returned: when Cloudflare returns it
              type: dict
              contains:
                element_id:
                  description:
                    - The element ID.
                  returned: when Cloudflare returns it
                  type: str
            "true":
              description:
                - The true.
              returned: when Cloudflare returns it
              type: dict
              contains:
                element_id:
                  description:
                    - The element ID.
                  returned: when Cloudflare returns it
                  type: str
        properties:
          description:
            - The properties.
          returned: when Cloudflare returns it
          type: dict
          contains:
            conditions:
              description:
                - The conditions.
              returned: when Cloudflare returns it
              type: str
            key:
              description:
                - The key.
              returned: when Cloudflare returns it
              type: str
            limit:
              description:
                - The limit.
              returned: when Cloudflare returns it
              type: float
            limit_type:
              description:
                - The limit type.
              returned: when Cloudflare returns it
              type: str
            model:
              description:
                - The model.
              returned: when Cloudflare returns it
              type: str
            retries:
              description:
                - The retries.
              returned: when Cloudflare returns it
              type: float
            timeout:
              description:
                - The timeout.
              returned: when Cloudflare returns it
              type: float
            window:
              description:
                - The window.
              returned: when Cloudflare returns it
              type: float
            provider:
              description:
                - The provider.
              returned: when Cloudflare returns it
              type: str
        type:
          description:
            - The type.
          returned: when Cloudflare returns it
          type: str
    id:
      description:
        - The ID.
      returned: when Cloudflare returns it
      type: str
    modified_at:
      description:
        - The modified at.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name of the route.
      returned: when Cloudflare returns it
      type: str
    route:
      description:
        - The route.
      returned: when Cloudflare returns it
      type: dict
      contains:
        account_tag:
          description:
            - The account tag.
          returned: when Cloudflare returns it
          type: str
        created_at:
          description:
            - The created at.
          returned: when Cloudflare returns it
          type: str
        deployment:
          description:
            - The deployment.
          returned: when Cloudflare returns it
          type: dict
          contains:
            created_at:
              description:
                - The created at.
              returned: when Cloudflare returns it
              type: str
            deployment_id:
              description:
                - The deployment ID.
              returned: when Cloudflare returns it
              type: str
            version_id:
              description:
                - The version ID.
              returned: when Cloudflare returns it
              type: str
        elements:
          description:
            - The elements.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            id:
              description:
                - The ID.
              returned: when Cloudflare returns it
              type: str
            outputs:
              description:
                - The outputs.
              returned: when Cloudflare returns it
              type: dict
              contains:
                element_id:
                  description:
                    - The element ID.
                  returned: when Cloudflare returns it
                  type: str
                fallback:
                  description:
                    - The fallback.
                  returned: when Cloudflare returns it
                  type: dict
                  contains:
                    element_id:
                      description:
                        - The element ID.
                      returned: when Cloudflare returns it
                      type: str
                "false":
                  description:
                    - The false.
                  returned: when Cloudflare returns it
                  type: dict
                  contains:
                    element_id:
                      description:
                        - The element ID.
                      returned: when Cloudflare returns it
                      type: str
                next:
                  description:
                    - The next.
                  returned: when Cloudflare returns it
                  type: dict
                  contains:
                    element_id:
                      description:
                        - The element ID.
                      returned: when Cloudflare returns it
                      type: str
                success:
                  description:
                    - The success.
                  returned: when Cloudflare returns it
                  type: dict
                  contains:
                    element_id:
                      description:
                        - The element ID.
                      returned: when Cloudflare returns it
                      type: str
                "true":
                  description:
                    - The true.
                  returned: when Cloudflare returns it
                  type: dict
                  contains:
                    element_id:
                      description:
                        - The element ID.
                      returned: when Cloudflare returns it
                      type: str
            properties:
              description:
                - The properties.
              returned: when Cloudflare returns it
              type: dict
              contains:
                ai_gateway_dynamic_routing_provider:
                  description:
                    - The AI gateway dynamic routing provider.
                  returned: when Cloudflare returns it
                  type: str
                conditions:
                  description:
                    - The conditions.
                  returned: when Cloudflare returns it
                  type: str
                key:
                  description:
                    - The key.
                  returned: when Cloudflare returns it
                  type: str
                limit:
                  description:
                    - The limit.
                  returned: when Cloudflare returns it
                  type: float
                limit_type:
                  description:
                    - The limit type.
                  returned: when Cloudflare returns it
                  type: str
                model:
                  description:
                    - The model.
                  returned: when Cloudflare returns it
                  type: str
                retries:
                  description:
                    - The retries.
                  returned: when Cloudflare returns it
                  type: float
                timeout:
                  description:
                    - The timeout.
                  returned: when Cloudflare returns it
                  type: float
                window:
                  description:
                    - The window.
                  returned: when Cloudflare returns it
                  type: float
            type:
              description:
                - The type.
              returned: when Cloudflare returns it
              type: str
        gateway_id:
          description:
            - The gateway ID.
          returned: when Cloudflare returns it
          type: str
        id:
          description:
            - The ID.
          returned: when Cloudflare returns it
          type: str
        modified_at:
          description:
            - The modified at.
          returned: when Cloudflare returns it
          type: str
        name:
          description:
            - The name.
          returned: when Cloudflare returns it
          type: str
        version:
          description:
            - The version.
          returned: when Cloudflare returns it
          type: dict
          contains:
            active:
              description:
                - The active.
              returned: when Cloudflare returns it
              type: str
            created_at:
              description:
                - The created at.
              returned: when Cloudflare returns it
              type: str
            data:
              description:
                - The data.
              returned: when Cloudflare returns it
              type: str
            is_valid:
              description:
                - The is valid.
              returned: when Cloudflare returns it
              type: bool
            version_id:
              description:
                - The version ID.
              returned: when Cloudflare returns it
              type: str
    success:
      description:
        - The success.
      returned: when Cloudflare returns it
      type: bool
    version:
      description:
        - The version.
      returned: when Cloudflare returns it
      type: dict
      contains:
        active:
          description:
            - The active.
          returned: when Cloudflare returns it
          type: str
        created_at:
          description:
            - The created at.
          returned: when Cloudflare returns it
          type: str
        data:
          description:
            - The data.
          returned: when Cloudflare returns it
          type: str
        is_valid:
          description:
            - The is valid.
          returned: when Cloudflare returns it
          type: bool
        version_id:
          description:
            - The version ID.
          returned: when Cloudflare returns it
          type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.media import DynamicRoute
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "ai_gateway_dynamic_routing",
    "fields": {
        "elements": {
            "fields": {
                "id": {},
                "outputs": {
                    "fields": {
                        "element_id": {"wire": "elementId"},
                        "fallback": {"fields": {"element_id": {"wire": "elementId"}}},
                        "false": {"fields": {"element_id": {"wire": "elementId"}}},
                        "next": {"fields": {"element_id": {"wire": "elementId"}}},
                        "success": {"fields": {"element_id": {"wire": "elementId"}}},
                        "true": {"fields": {"element_id": {"wire": "elementId"}}},
                    }
                },
                "properties": {
                    "fields": {
                        "conditions": {},
                        "key": {},
                        "limit": {},
                        "limit_type": {"wire": "limitType", "nocase": True},
                        "model": {},
                        "retries": {},
                        "timeout": {},
                        "window": {},
                        "provider": {},
                    }
                },
                "type": {"nocase": True},
            }
        },
        "name": {},
    },
    "create": ["POST", "/accounts/{account_id}/ai-gateway/gateways/{gateway_id}/routes"],
    "read": ["GET", "/accounts/{account_id}/ai-gateway/gateways/{gateway_id}/routes/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/ai-gateway/gateways/{gateway_id}/routes/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/ai-gateway/gateways/{gateway_id}/routes/{id}"],
    "list": "/accounts/{account_id}/ai-gateway/gateways/{gateway_id}/routes",
    "match": ["name"],
    "required": ["elements", "name"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "gateway_id": dict(type="str", required=True),
    "elements": dict(
        type="list",
        elements="dict",
        options={
            "id": dict(type="str", required=True),
            "outputs": dict(
                type="dict",
                required=True,
                options={
                    "element_id": dict(type="str"),
                    "fallback": dict(
                        type="dict",
                        options={
                            "element_id": dict(type="str", required=True),
                        },
                    ),
                    "false": dict(
                        type="dict",
                        options={
                            "element_id": dict(type="str", required=True),
                        },
                    ),
                    "next": dict(
                        type="dict",
                        options={
                            "element_id": dict(type="str", required=True),
                        },
                    ),
                    "success": dict(
                        type="dict",
                        options={
                            "element_id": dict(type="str", required=True),
                        },
                    ),
                    "true": dict(
                        type="dict",
                        options={
                            "element_id": dict(type="str", required=True),
                        },
                    ),
                },
            ),
            "properties": dict(
                type="dict",
                options={
                    "conditions": dict(type="str"),
                    "key": dict(type="str", no_log=False),
                    "limit": dict(type="float"),
                    "limit_type": dict(type="str", choices=["count", "cost"]),
                    "model": dict(type="str"),
                    "retries": dict(type="float"),
                    "timeout": dict(type="float"),
                    "window": dict(type="float"),
                    "provider": dict(type="str"),
                },
            ),
            "type": dict(
                type="str", choices=["start", "conditional", "percentage", "rate", "model", "end"], required=True
            ),
        },
    ),
    "name": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["name"], default=["name"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=DynamicRoute)


if __name__ == "__main__":
    main()
