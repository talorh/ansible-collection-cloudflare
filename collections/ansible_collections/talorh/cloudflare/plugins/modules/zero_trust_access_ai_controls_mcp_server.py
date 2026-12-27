#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_access_ai_controls_mcp_server
short_description: Manage Cloudflare Access MCP servers
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Adds the MCP servers that people can use through a portal.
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
  auth_credentials:
    description:
      - 'Credential configuration for the upstream MCP server. For auth_type "bearer", either a raw token
        string (e.g. "sk-abc123"), which is wrapped server-side as V(Authorization: Bearer), or a JSON-encoded
        object of the form V({"headers":{"Header-Name":"value",...}}) for custom or multiple static headers
        (e.g. Cloudflare Access service tokens:
        V({"headers":{"cf-access-client-id":"...","cf-access-client-secret":"..."}})). For auth_type "oauth"
        with a pre-registered client, send a JSON-encoded object containing V(auth_mode:"manual"),
        V(config.authorization_endpoint), V(config.token_endpoint), and V(registration_info.client_id). Also
        provide V(registration_info.redirect_uris) unless O(is_shared_oauth_callback_enabled) is true.
        Optional fields include V(config.issuer), V(config.revocation_endpoint), V(registration_info.scope),
        and V(registration_info.token_endpoint_auth_method). Send the client secret in the separate
        O(client_secret) field. Omit O(auth_credentials) on update to preserve the existing configuration.'
    type: str
  auth_type:
    description:
      - Authentication method used to connect to the upstream MCP server.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - oauth
      - bearer
      - unauthenticated
  client_secret:
    description:
      - Provides 'client_secret' for a pre-registered OAuth client. This field is accepted on create or update
        only when 'auth_credentials.auth_mode' is 'manual'. It is required when creating an MCP server with
        manual OAuth credentials or changing an existing server to use manual OAuth credentials. Omit
        'client_secret' on update to preserve the existing secret. Provide a new 'client_secret' to rotate the
        secret. The secret is never returned by read, create, or update requests.
    type: str
  description:
    description:
      - Optional description of the MCP server.
    type: str
  hostname:
    description:
      - The address of the server, such as V(https://mcp.example.com/mcp).
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  id:
    description:
      - The ID of the server. You choose it.
    type: str
    required: true
  is_shared_oauth_callback_enabled:
    description:
      - When true, per-user authorization uses the shared Cloudflare callback URL as the 'redirect_uri'
        instead of the portal callback URL. The default is false. Set 'is_shared_oauth_callback_enabled' to
        true to enable the shared Cloudflare callback URL for this MCP server.
    type: bool
  name:
    description:
      - The name of the server.
      - Required when the object doesn't exist yet.
    type: str
  secure_web_gateway:
    description:
      - Route outbound traffic to this MCP server through Zero Trust Secure Web Gateway.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  updated_prompts:
    description:
      - Changes to the prompts of the server.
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
      - Changes to the tools of the server.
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
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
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
      - Whether the MCP server should exist.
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
  - name: Cloudflare documentation for Access MCP servers
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/access-controls/ai-controls/secure-mcp-servers/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Add the MCP server of the ticket system
  talorh.cloudflare.zero_trust_access_ai_controls_mcp_server:
    account_id: Example Bank
    id: tickets
    name: Tickets
    hostname: https://tickets.example.com/mcp
    auth_type: oauth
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
    auth_config_summary:
      description:
        - Safe subset of auth_credentials surfaced to the dashboard. Includes auth_mode (dcr|manual),
          has_client_secret, client_secret_version, and the OAuth endpoints + client_id for manual servers.
          Never includes the secret value.
      returned: when Cloudflare returns it
      type: dict
      contains:
        auth_mode:
          description:
            - The auth mode.
          returned: when Cloudflare returns it
          type: str
        client_secret_version:
          description:
            - The client secret version.
          returned: when Cloudflare returns it
          type: float
        config:
          description:
            - The config.
          returned: when Cloudflare returns it
          type: dict
          contains:
            authorization_endpoint:
              description:
                - The authorization endpoint.
              returned: when Cloudflare returns it
              type: str
            issuer:
              description:
                - The issuer.
              returned: when Cloudflare returns it
              type: str
            resource:
              description:
                - The resource.
              returned: when Cloudflare returns it
              type: str
            revocation_endpoint:
              description:
                - The revocation endpoint.
              returned: when Cloudflare returns it
              type: str
            token_endpoint:
              description:
                - The token endpoint.
              returned: when Cloudflare returns it
              type: str
        has_client_secret:
          description:
            - The has client secret.
          returned: when Cloudflare returns it
          type: bool
        registration_info:
          description:
            - The registration info.
          returned: when Cloudflare returns it
          type: dict
          contains:
            client_id:
              description:
                - The client ID.
              returned: when Cloudflare returns it
              type: str
            redirect_uris:
              description:
                - The redirect uris.
              returned: when Cloudflare returns it
              type: list
              elements: str
            scope:
              description:
                - The scope.
              returned: when Cloudflare returns it
              type: str
            token_endpoint_auth_method:
              description:
                - The token endpoint auth method.
              returned: when Cloudflare returns it
              type: str
    auth_credentials:
      description:
        - 'Credential configuration for the upstream MCP server. For auth_type "bearer", either a raw token
          string (e.g. "sk-abc123"), which is wrapped server-side as V(Authorization: Bearer), or a
          JSON-encoded object of the form V({"headers":{"Header-Name":"value",...}}) for custom or multiple
          static headers (e.g. Cloudflare Access service tokens:
          V({"headers":{"cf-access-client-id":"...","cf-access-client-secret":"..."}})). For auth_type "oauth"
          with a pre-registered client, send a JSON-encoded object containing V(auth_mode:"manual"),
          V(config.authorization_endpoint), V(config.token_endpoint), and V(registration_info.client_id). Also
          provide V(registration_info.redirect_uris) unless V(is_shared_oauth_callback_enabled) is true.
          Optional fields include V(config.issuer), V(config.revocation_endpoint), V(registration_info.scope),
          and V(registration_info.token_endpoint_auth_method). Send the client secret in the separate
          V(client_secret) field. Omit V(auth_credentials) on update to preserve the existing configuration.'
      returned: when Cloudflare returns it
      type: str
    auth_type:
      description:
        - Authentication method used to connect to the upstream MCP server.
      returned: when Cloudflare returns it
      type: str
      sample: unauthenticated
    authentication_status:
      description:
        - Whether administrative authentication is required before capabilities can be synced. Manual OAuth is
          user-managed and has no administrative authentication flow.
      returned: when Cloudflare returns it
      type: str
    client_secret:
      description:
        - Provides 'client_secret' for a pre-registered OAuth client. This field is accepted on create or
          update only when 'auth_credentials.auth_mode' is 'manual'. It is required when creating an MCP
          server with manual OAuth credentials or changing an existing server to use manual OAuth credentials.
          Omit 'client_secret' on update to preserve the existing secret. Provide a new 'client_secret' to
          rotate the secret. The secret is never returned by read, create, or update requests.
      returned: when Cloudflare returns it
      type: str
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
        - Optional description of the MCP server.
      returned: when Cloudflare returns it
      type: str
      sample: This is one remote MCP server
    error:
      description:
        - The error.
      returned: when Cloudflare returns it
      type: str
    error_details:
      description:
        - The error details.
      returned: when Cloudflare returns it
      type: dict
      contains:
        cause:
          description:
            - Underlying error message.
          returned: when Cloudflare returns it
          type: str
        is_upstream:
          description:
            - True = MCP server returned an error. False = couldn't reach the server.
          returned: when Cloudflare returns it
          type: bool
        mcp_code:
          description:
            - MCP protocol error code.
          returned: when Cloudflare returns it
          type: float
        retryable:
          description:
            - Whether the error is transient and worth retrying.
          returned: when Cloudflare returns it
          type: bool
        status_code:
          description:
            - HTTP status code from the server.
          returned: when Cloudflare returns it
          type: float
    hostname:
      description:
        - The address of the server, such as V(https://mcp.example.com/mcp).
      returned: when Cloudflare returns it
      type: str
      sample: https://example.com/mcp
    id:
      description:
        - The ID of the server. You choose it.
      returned: when Cloudflare returns it
      type: str
      sample: my-mcp-server
    is_shared_oauth_callback_enabled:
      description:
        - When true, per-user authorization uses the shared Cloudflare callback URL as the 'redirect_uri'
          instead of the portal callback URL. The default is false. Set 'is_shared_oauth_callback_enabled' to
          true to enable the shared Cloudflare callback URL for this MCP server.
      returned: when Cloudflare returns it
      type: bool
    last_successful_sync:
      description:
        - The last successful sync.
      returned: when Cloudflare returns it
      type: str
    last_synced:
      description:
        - The last synced.
      returned: when Cloudflare returns it
      type: str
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
        - The name of the server.
      returned: when Cloudflare returns it
      type: str
      sample: My MCP Server
    prompts:
      description:
        - The prompts.
      returned: when Cloudflare returns it
      type: list
      elements: dict
    registered_at:
      description:
        - Timestamp of the most recent successful admin OAuth registration.
      returned: when Cloudflare returns it
      type: str
    secure_web_gateway:
      description:
        - Route outbound traffic to this MCP server through Zero Trust Secure Web Gateway.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    status:
      description:
        - Current sync state of the server.
      returned: when Cloudflare returns it
      type: str
      sample: ready
    tools:
      description:
        - The tools.
      returned: when Cloudflare returns it
      type: list
      elements: dict
    updated_prompts:
      description:
        - Changes to the prompts of the server.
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
        - Changes to the tools of the server.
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

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_access_ai_controls_mcp_server",
    "fields": {
        "auth_credentials": {"secret": True},
        "auth_type": {"nocase": True},
        "client_secret": {"secret": True},
        "description": {},
        "hostname": {},
        "id": {},
        "is_shared_oauth_callback_enabled": {},
        "name": {},
        "secure_web_gateway": {},
        "updated_prompts": {"unordered": True, "fields": {"alias": {}, "description": {}, "enabled": {}, "name": {}}},
        "updated_tools": {"unordered": True, "fields": {"alias": {}, "description": {}, "enabled": {}, "name": {}}},
    },
    "create": ["POST", "/accounts/{account_id}/access/ai-controls/mcp/servers"],
    "read": ["GET", "/accounts/{account_id}/access/ai-controls/mcp/servers/{id}"],
    "update": ["PUT", "/accounts/{account_id}/access/ai-controls/mcp/servers/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/access/ai-controls/mcp/servers/{id}"],
    "list": "/accounts/{account_id}/access/ai-controls/mcp/servers",
    "required": ["auth_type", "hostname", "name"],
    "immutable": ["auth_type", "hostname"],
    "defaults": {"is_shared_oauth_callback_enabled": False, "secure_web_gateway": False},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "auth_credentials": dict(type="str", no_log=True),
    "auth_type": dict(type="str", choices=["oauth", "bearer", "unauthenticated"]),
    "client_secret": dict(type="str", no_log=True),
    "description": dict(type="str"),
    "hostname": dict(type="str"),
    "id": dict(type="str", required=True),
    "is_shared_oauth_callback_enabled": dict(type="bool"),
    "name": dict(type="str"),
    "secure_web_gateway": dict(type="bool"),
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
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
