#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_access_ai_controls_mcp_portal
short_description: Manage Cloudflare Access MCP portals
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Gives people one address for all the MCP servers they can use.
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
  allow_code_mode:
    description:
      - 'Deprecated: use O(code_mode) for new integrations. V(true) maps to any non-off Code Mode policy;
        V(false) maps to V(code_mode: off). If both fields are sent, they must be consistent or the request
        returns a 400.'
      - Deprecated by Cloudflare. This attribute is deprecated.
    type: bool
  code_mode:
    description:
      - 'Code Mode policy for this portal. V(off): Code Mode is unavailable; query parameters are ignored.
        V(opt_in): Code Mode is off by default; clients turn it on with V(?codemode=search_and_execute).
        V(default_on): Code Mode is on by default; clients can opt out with V(?codemode=off). V(enforced):
        Code Mode is always on; query parameters are ignored. Defaults to V(opt_in) when omitted on create. If
        both O(code_mode) and O(allow_code_mode) are sent, they must be consistent or the request returns a
        400.'
    type: str
    choices:
      - "off"
      - opt_in
      - default_on
      - enforced
  description:
    description:
      - Optional description of the MCP portal.
    type: str
  hostname:
    description:
      - The hostname of the portal.
      - Required when the object doesn't exist yet.
    type: str
  id:
    description:
      - The ID of the portal. You choose it.
    type: str
    required: true
  name:
    description:
      - The name of the portal.
      - Required when the object doesn't exist yet.
    type: str
  secure_web_gateway:
    description:
      - Route outbound MCP traffic through Zero Trust Secure Web Gateway.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  servers:
    description:
      - The MCP servers in the portal.
    type: list
    elements: dict
    suboptions:
      default_disabled:
        description:
          - Disable this server by default for clients connecting through the portal.
          - Cloudflare uses V(false) if you never set it.
        type: bool
      on_behalf:
        description:
          - Use end-user OAuth credentials when connecting this server to the portal.
          - Cloudflare uses V(true) if you never set it.
        type: bool
      server_id:
        description:
          - Unique identifier for the MCP server.
        type: str
        required: true
      updated_prompts:
        description:
          - Portal-specific prompt overrides.
        type: list
        elements: dict
        suboptions:
          alias:
            description:
              - Custom name exposed for the capability.
            type: str
          description:
            description:
              - Custom description exposed for the capability.
            type: str
          enabled:
            description:
              - Whether the capability is available through the MCP server.
            type: bool
          name:
            description:
              - Name of the tool or prompt capability to override.
            type: str
            required: true
      updated_tools:
        description:
          - Portal-specific tool overrides.
        type: list
        elements: dict
        suboptions:
          alias:
            description:
              - Custom name exposed for the capability.
            type: str
          description:
            description:
              - Custom description exposed for the capability.
            type: str
          enabled:
            description:
              - Whether the capability is available through the MCP server.
            type: bool
          name:
            description:
              - Name of the tool or prompt capability to override.
            type: str
            required: true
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
      - Whether the MCP portal should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - 'The API token needs the C(Access: Apps and Policies Write) permission.'
seealso:
  - name: Cloudflare documentation for Access MCP portals
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/access-controls/ai-controls/mcp-portals/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Create the portal
  talorh.cloudflare.zero_trust_access_ai_controls_mcp_portal:
    account_id: Example Bank
    id: staff
    name: Staff tools
    hostname: mcp.example.com
    servers:
      - server_id: tickets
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
    allow_code_mode:
      description:
        - 'Deprecated: use V(code_mode) for new integrations. V(true) maps to any non-off Code Mode policy;
          V(false) maps to V(code_mode: off). If both fields are sent, they must be consistent or the request
          returns a 400.'
      returned: when Cloudflare returns it
      type: bool
      sample: true
    code_mode:
      description:
        - 'Code Mode policy for this portal. V(off): Code Mode is unavailable; query parameters are ignored.
          V(opt_in): Code Mode is off by default; clients turn it on with V(?codemode=search_and_execute).
          V(default_on): Code Mode is on by default; clients can opt out with V(?codemode=off). V(enforced):
          Code Mode is always on; query parameters are ignored. Defaults to V(opt_in) when omitted on create.
          If both V(code_mode) and V(allow_code_mode) are sent, they must be consistent or the request returns
          a 400.'
      returned: when Cloudflare returns it
      type: str
      sample: opt_in
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
    created_by:
      description:
        - The created by.
      returned: when Cloudflare returns it
      type: str
    description:
      description:
        - Optional description of the MCP portal.
      returned: when Cloudflare returns it
      type: str
      sample: This is my custom MCP Portal
    hostname:
      description:
        - The hostname of the portal.
      returned: when Cloudflare returns it
      type: str
      sample: example.com
    id:
      description:
        - The ID of the portal. You choose it.
      returned: when Cloudflare returns it
      type: str
      sample: my-mcp-portal
    modified_at:
      description:
        - The modified at.
      returned: when Cloudflare returns it
      type: str
    modified_by:
      description:
        - The modified by.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name of the portal.
      returned: when Cloudflare returns it
      type: str
      sample: My MCP Portal
    secure_web_gateway:
      description:
        - Route outbound MCP traffic through Zero Trust Secure Web Gateway.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    servers:
      description:
        - The MCP servers in the portal.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        default_disabled:
          description:
            - Disable this server by default for clients connecting through the portal.
          returned: when Cloudflare returns it
          type: bool
        on_behalf:
          description:
            - Use end-user OAuth credentials when connecting this server to the portal.
          returned: when Cloudflare returns it
          type: bool
        server_id:
          description:
            - Unique identifier for the MCP server.
          returned: when Cloudflare returns it
          type: str
        updated_prompts:
          description:
            - Portal-specific prompt overrides.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            alias:
              description:
                - Custom name exposed for the capability.
              returned: when Cloudflare returns it
              type: str
            description:
              description:
                - Custom description exposed for the capability.
              returned: when Cloudflare returns it
              type: str
            enabled:
              description:
                - Whether the capability is available through the MCP server.
              returned: when Cloudflare returns it
              type: bool
            name:
              description:
                - Name of the tool or prompt capability to override.
              returned: when Cloudflare returns it
              type: str
        updated_tools:
          description:
            - Portal-specific tool overrides.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            alias:
              description:
                - Custom name exposed for the capability.
              returned: when Cloudflare returns it
              type: str
            description:
              description:
                - Custom description exposed for the capability.
              returned: when Cloudflare returns it
              type: str
            enabled:
              description:
                - Whether the capability is available through the MCP server.
              returned: when Cloudflare returns it
              type: bool
            name:
              description:
                - Name of the tool or prompt capability to override.
              returned: when Cloudflare returns it
              type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.access import McpPortal
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "zero_trust_access_ai_controls_mcp_portal",
    "fields": {
        "allow_code_mode": {},
        "code_mode": {"nocase": True},
        "description": {},
        "hostname": {"nocase": True},
        "id": {},
        "name": {},
        "secure_web_gateway": {},
        "servers": {
            "unordered": True,
            "fields": {
                "default_disabled": {"default": False},
                "on_behalf": {"default": True},
                "server_id": {},
                "updated_prompts": {
                    "unordered": True,
                    "fields": {"alias": {"hidden": True}, "description": {"hidden": True}, "enabled": {}, "name": {}},
                },
                "updated_tools": {
                    "unordered": True,
                    "fields": {"alias": {"hidden": True}, "description": {"hidden": True}, "enabled": {}, "name": {}},
                },
            },
        },
    },
    "create": ["POST", "/accounts/{account_id}/access/ai-controls/mcp/portals"],
    "read": ["GET", "/accounts/{account_id}/access/ai-controls/mcp/portals/{id}"],
    "update": ["PUT", "/accounts/{account_id}/access/ai-controls/mcp/portals/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/access/ai-controls/mcp/portals/{id}"],
    "list": "/accounts/{account_id}/access/ai-controls/mcp/portals",
    "required": ["hostname", "name"],
    "defaults": {"secure_web_gateway": False},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "allow_code_mode": dict(type="bool"),
    "code_mode": dict(type="str", choices=["off", "opt_in", "default_on", "enforced"]),
    "description": dict(type="str"),
    "hostname": dict(type="str"),
    "id": dict(type="str", required=True),
    "name": dict(type="str"),
    "secure_web_gateway": dict(type="bool"),
    "servers": dict(
        type="list",
        elements="dict",
        options={
            "default_disabled": dict(type="bool"),
            "on_behalf": dict(type="bool"),
            "server_id": dict(type="str", required=True),
            "updated_prompts": dict(
                type="list",
                elements="dict",
                options={
                    "alias": dict(type="str"),
                    "description": dict(type="str"),
                    "enabled": dict(type="bool"),
                    "name": dict(type="str", required=True),
                },
            ),
            "updated_tools": dict(
                type="list",
                elements="dict",
                options={
                    "alias": dict(type="str"),
                    "description": dict(type="str"),
                    "enabled": dict(type="bool"),
                    "name": dict(type="str", required=True),
                },
            ),
        },
    ),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=McpPortal)


if __name__ == "__main__":
    main()
