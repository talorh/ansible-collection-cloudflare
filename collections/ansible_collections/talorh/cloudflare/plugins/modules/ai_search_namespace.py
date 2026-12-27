#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: ai_search_namespace
short_description: Manage Cloudflare AI Search namespaces
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Groups AI Search instances and sets who can search them.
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
  name:
    description:
      - The name of the namespace.
    type: str
    required: true
  description:
    description:
      - Optional description for the namespace. Max 256 characters.
    type: str
  public_endpoint_params:
    description:
      - The public endpoint params.
    type: dict
    suboptions:
      authorized_hosts:
        description:
          - The authorized hosts.
        type: list
        elements: str
      chat_completions_endpoint:
        description:
          - The chat completions endpoint.
        type: dict
        suboptions:
          disabled:
            description:
              - Disable chat completions endpoint for this public endpoint.
              - Cloudflare uses V(false) if you never set it.
            type: bool
      custom_domains:
        description:
          - Custom domain hostnames that alias this public endpoint. GET and create responses return the
            current set; on update (PUT) this field is only echoed back when supplied in the request body,
            otherwise it is null (omit it to leave domains unchanged).
        type: list
        elements: str
      default_domain_enabled:
        description:
          - When false, the instance is reachable only via a registered custom domain and the default
            .search.ai.cloudflare.com host returns 404. Requires at least one custom domain. Defaults to true.
            public_endpoint_params is replaced wholesale on update, so resend default_domain_enabled on every
            update to keep the default host off — omitting it resets to true.
        type: bool
      enabled:
        description:
          - The enabled.
          - Cloudflare uses V(false) if you never set it.
        type: bool
      instances_allowed:
        description:
          - Instance IDs exposed through the namespace public endpoint. Empty means nothing is searchable.
            Every ID must reference an existing instance in this namespace, and the list must stay within the
            account's multi-instance search limit.
        type: list
        elements: str
      mcp:
        description:
          - The mcp.
        type: dict
        suboptions:
          description:
            description:
              - The description.
              - Cloudflare uses V(Finds exactly what you're looking for) if you never set it.
            type: str
          disabled:
            description:
              - Disable MCP endpoint for this public endpoint.
              - Cloudflare uses V(false) if you never set it.
            type: bool
      rate_limit:
        description:
          - The rate limit.
        type: dict
        suboptions:
          period_ms:
            description:
              - The period ms.
              - Between 60000 and 3600000.
            type: int
          requests:
            description:
              - The requests.
            type: int
          technique:
            description:
              - The technique.
            type: str
            choices:
              - fixed
              - sliding
      search_endpoint:
        description:
          - The search endpoint.
        type: dict
        suboptions:
          disabled:
            description:
              - Disable search endpoint for this public endpoint.
              - Cloudflare uses V(false) if you never set it.
            type: bool
  state:
    description:
      - Whether the AI Search namespace should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(AI Search Write) permission.
seealso:
  - name: Cloudflare documentation for AI Search namespaces
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/ai-search/concepts/namespaces/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Create a namespace for the support team
  talorh.cloudflare.ai_search_namespace:
    account_id: Example Bank
    name: support
    description: Articles for the support team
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
    description:
      description:
        - Optional description for the namespace. Max 256 characters.
      returned: when Cloudflare returns it
      type: str
      sample: Production environment
    name:
      description:
        - The name of the namespace.
      returned: when Cloudflare returns it
      type: str
      sample: production
    public_endpoint_id:
      description:
        - The public endpoint ID.
      returned: when Cloudflare returns it
      type: str
    public_endpoint_params:
      description:
        - The public endpoint params.
      returned: when Cloudflare returns it
      type: dict
      contains:
        authorized_hosts:
          description:
            - The authorized hosts.
          returned: when Cloudflare returns it
          type: list
          elements: str
        chat_completions_endpoint:
          description:
            - The chat completions endpoint.
          returned: when Cloudflare returns it
          type: dict
          contains:
            disabled:
              description:
                - Disable chat completions endpoint for this public endpoint.
              returned: when Cloudflare returns it
              type: bool
        custom_domains:
          description:
            - Custom domain hostnames that alias this public endpoint. GET and create responses return the
              current set; on update (PUT) this field is only echoed back when supplied in the request body,
              otherwise it is null (omit it to leave domains unchanged).
          returned: when Cloudflare returns it
          type: list
          elements: str
        default_domain_enabled:
          description:
            - When false, the instance is reachable only via a registered custom domain and the default
              .search.ai.cloudflare.com host returns 404. Requires at least one custom domain. Defaults to
              true. public_endpoint_params is replaced wholesale on update, so resend default_domain_enabled
              on every update to keep the default host off — omitting it resets to true.
          returned: when Cloudflare returns it
          type: bool
        enabled:
          description:
            - The enabled.
          returned: when Cloudflare returns it
          type: bool
        instances_allowed:
          description:
            - Instance IDs exposed through the namespace public endpoint. Empty means nothing is searchable.
              Every ID must reference an existing instance in this namespace, and the list must stay within
              the account's multi-instance search limit.
          returned: when Cloudflare returns it
          type: list
          elements: str
        mcp:
          description:
            - The mcp.
          returned: when Cloudflare returns it
          type: dict
          contains:
            description:
              description:
                - The description.
              returned: when Cloudflare returns it
              type: str
            disabled:
              description:
                - Disable MCP endpoint for this public endpoint.
              returned: when Cloudflare returns it
              type: bool
        rate_limit:
          description:
            - The rate limit.
          returned: when Cloudflare returns it
          type: dict
          contains:
            period_ms:
              description:
                - The period ms.
              returned: when Cloudflare returns it
              type: int
            requests:
              description:
                - The requests.
              returned: when Cloudflare returns it
              type: int
            technique:
              description:
                - The technique.
              returned: when Cloudflare returns it
              type: str
        search_endpoint:
          description:
            - The search endpoint.
          returned: when Cloudflare returns it
          type: dict
          contains:
            disabled:
              description:
                - Disable search endpoint for this public endpoint.
              returned: when Cloudflare returns it
              type: bool
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "ai_search_namespace",
    "fields": {
        "description": {},
        "public_endpoint_params": {
            "fields": {
                "authorized_hosts": {"unordered": True},
                "chat_completions_endpoint": {"fields": {"disabled": {}}},
                "custom_domains": {"unordered": True},
                "default_domain_enabled": {},
                "enabled": {},
                "instances_allowed": {"unordered": True},
                "mcp": {"fields": {"description": {}, "disabled": {}}},
                "rate_limit": {"fields": {"period_ms": {}, "requests": {}, "technique": {"nocase": True}}},
                "search_endpoint": {"fields": {"disabled": {}}},
            }
        },
        "name": {},
    },
    "create": ["POST", "/accounts/{account_id}/ai-search/namespaces"],
    "update": ["PUT", "/accounts/{account_id}/ai-search/namespaces/{name}"],
    "delete": ["DELETE", "/accounts/{account_id}/ai-search/namespaces/{name}"],
    "list": "/accounts/{account_id}/ai-search/namespaces",
    "id": "name",
    "match": ["name"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "name": dict(type="str", required=True),
    "description": dict(type="str"),
    "public_endpoint_params": dict(
        type="dict",
        options={
            "authorized_hosts": dict(type="list", elements="str"),
            "chat_completions_endpoint": dict(
                type="dict",
                options={
                    "disabled": dict(type="bool"),
                },
            ),
            "custom_domains": dict(type="list", elements="str"),
            "default_domain_enabled": dict(type="bool"),
            "enabled": dict(type="bool"),
            "instances_allowed": dict(type="list", elements="str"),
            "mcp": dict(
                type="dict",
                options={
                    "description": dict(type="str"),
                    "disabled": dict(type="bool"),
                },
            ),
            "rate_limit": dict(
                type="dict",
                options={
                    "period_ms": dict(type="int"),
                    "requests": dict(type="int"),
                    "technique": dict(type="str", choices=["fixed", "sliding"]),
                },
            ),
            "search_endpoint": dict(
                type="dict",
                options={
                    "disabled": dict(type="bool"),
                },
            ),
        },
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
