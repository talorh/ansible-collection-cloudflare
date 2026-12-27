#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: oauth_client
short_description: Manage Cloudflare OAuth clients
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Registers applications that people can sign in to with their Cloudflare account.
  - The client secret is only returned when the client is created.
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
      - The ID of an existing OAuth client.
      - You only need it to change O(client_name), or when more than one object matches O(match_on).
    type: str
  allowed_cors_origins:
    description:
      - Array of allowed CORS origins.
    type: list
    elements: str
  client_name:
    description:
      - The name people see when they sign in.
      - Required when the object doesn't exist yet.
    type: str
  client_uri:
    description:
      - URL of the home page of the client.
    type: str
  grant_types:
    description:
      - Array of OAuth grant types the client is allowed to use. V(authorization_code) is required;
        V(refresh_token) may be included optionally.
      - Required when the object doesn't exist yet.
    type: list
    elements: str
    choices:
      - authorization_code
      - refresh_token
  logo_uri:
    description:
      - URL of the client's logo.
    type: str
  optional_scopes:
    description:
      - Scopes that the authorizing user may decline during consent. Each value must also appear in O(scopes).
        The scopes V(openid), V(offline), and V(offline_access) cannot be optional.
    type: list
    elements: str
  policy_uri:
    description:
      - URL that points to a privacy policy document.
    type: str
  post_logout_redirect_uris:
    description:
      - Array of allowed post-logout redirect URIs.
    type: list
    elements: str
  redirect_uris:
    description:
      - Array of allowed redirect URIs for the client.
      - Required when the object doesn't exist yet.
    type: list
    elements: str
  response_types:
    description:
      - Array of OAuth response types the client is allowed to use.
      - Required when the object doesn't exist yet.
    type: list
    elements: str
    choices:
      - token
      - id_token
      - code
  scopes:
    description:
      - Array of OAuth scopes the client is allowed to request. Colon-delimited scopes are not accepted.
        Dot-delimited scopes are validated against available OAuth API scopes; simple identity scopes are
        allowed. Protocol scopes V(offline_access) and V(openid) are added or removed automatically based on
        O(grant_types) and O(response_types).
      - Required when the object doesn't exist yet.
    type: list
    elements: str
  token_endpoint_auth_method:
    description:
      - The authentication method the client uses at the token endpoint.
      - Required when the object doesn't exist yet.
    type: str
    choices:
      - none
      - client_secret_basic
      - client_secret_post
  tos_uri:
    description:
      - URL that points to a terms of service document.
    type: str
  visibility:
    description:
      - Promote the OAuth client from private to public visibility. Only V(public) is accepted; demotion to
        V(private) is not supported. Promotion requires a non-empty client name, logo URI, verified client URI
        host, and at least one non-identity scope.
    type: str
    choices:
      - public
  match_on:
    description:
      - The options that identify an existing OAuth client when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - client_name
      - client_uri
      - logo_uri
      - policy_uri
      - token_endpoint_auth_method
      - tos_uri
      - visibility
    default:
      - client_name
  state:
    description:
      - Whether the OAuth client should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - Set C(no_log=true) on the task that creates a client, because the result holds its secret.
  - The API token needs the C(OAuth Client Write) permission.
seealso:
  - name: Cloudflare documentation for OAuth clients
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/fundamentals/oauth/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Register the internal developer portal
  talorh.cloudflare.oauth_client:
    account_id: Example Bank
    client_name: Developer portal
    grant_types:
      - authorization_code
      - refresh_token
    response_types:
      - code
    redirect_uris:
      - https://portal.example.com/oauth/callback
    scopes:
      - account:read
    token_endpoint_auth_method: client_secret_basic
    state: present
  no_log: true
  register: portal_client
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
        - Account identifier tag.
      returned: when Cloudflare returns it
      type: str
    allowed_cors_origins:
      description:
        - Array of allowed CORS origins.
      returned: when Cloudflare returns it
      type: list
      elements: str
    client_id:
      description:
        - The unique identifier for an OAuth client.
      returned: when Cloudflare returns it
      type: str
    client_name:
      description:
        - The name people see when they sign in.
      returned: when Cloudflare returns it
      type: str
      sample: My OAuth App
    client_secret:
      description:
        - The client secret. This is the only time the secret is returned in a response.
      returned: when Cloudflare returns it
      type: str
    client_uri:
      description:
        - URL of the home page of the client.
      returned: when Cloudflare returns it
      type: str
      sample: https://example.com
    client_uri_verification:
      description:
        - Client URI domain control verification state.
      returned: when Cloudflare returns it
      type: dict
      contains:
        status:
          description:
            - Current verification status for the client URI host.
          returned: when Cloudflare returns it
          type: str
        text:
          description:
            - Exact TXT record value that must be added to DNS to prove ownership of the client URI host.
          returned: when Cloudflare returns it
          type: str
    created_at:
      description:
        - Timestamp when the OAuth client was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2025-01-01T00:00:00Z'
    grant_types:
      description:
        - Array of OAuth grant types the client is allowed to use. V(authorization_code) is required;
          V(refresh_token) may be included optionally.
      returned: when Cloudflare returns it
      type: list
      elements: str
    has_rotated_secret:
      description:
        - Indicates whether the client has a rotated secret that has not yet been deleted.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    logo_uri:
      description:
        - URL of the client's logo.
      returned: when Cloudflare returns it
      type: str
      sample: https://example.com/logo.png
    optional_scopes:
      description:
        - Scopes that the authorizing user may decline during consent. Each value must also appear in
          V(scopes). The scopes V(openid), V(offline), and V(offline_access) cannot be optional.
      returned: when Cloudflare returns it
      type: list
      elements: str
    policy_uri:
      description:
        - URL that points to a privacy policy document.
      returned: when Cloudflare returns it
      type: str
      sample: https://example.com/privacy
    post_logout_redirect_uris:
      description:
        - Array of allowed post-logout redirect URIs.
      returned: when Cloudflare returns it
      type: list
      elements: str
    promoted_at:
      description:
        - Timestamp when the OAuth client was promoted to public visibility.
      returned: when Cloudflare returns it
      type: str
      sample: '2026-05-13T12:00:00Z'
    redirect_uris:
      description:
        - Array of allowed redirect URIs for the client.
      returned: when Cloudflare returns it
      type: list
      elements: str
    response_types:
      description:
        - Array of OAuth response types the client is allowed to use.
      returned: when Cloudflare returns it
      type: list
      elements: str
    scopes:
      description:
        - Array of OAuth scopes the client is allowed to request. Colon-delimited scopes are not accepted.
          Dot-delimited scopes are validated against available OAuth API scopes; simple identity scopes are
          allowed. Protocol scopes V(offline_access) and V(openid) are added or removed automatically based on
          V(grant_types) and V(response_types).
      returned: when Cloudflare returns it
      type: list
      elements: str
    token_endpoint_auth_method:
      description:
        - The authentication method the client uses at the token endpoint.
      returned: when Cloudflare returns it
      type: str
      sample: client_secret_post
    tos_uri:
      description:
        - URL that points to a terms of service document.
      returned: when Cloudflare returns it
      type: str
      sample: https://example.com/tos
    updated_at:
      description:
        - Timestamp when the OAuth client was last updated.
      returned: when Cloudflare returns it
      type: str
      sample: '2025-01-01T00:00:00Z'
    visibility:
      description:
        - Promote the OAuth client from private to public visibility. Only V(public) is accepted; demotion to
          V(private) is not supported. Promotion requires a non-empty client name, logo URI, verified client
          URI host, and at least one non-identity scope.
      returned: when Cloudflare returns it
      type: str
      sample: private
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "oauth_client",
    "fields": {
        "allowed_cors_origins": {},
        "client_name": {},
        "client_uri": {},
        "grant_types": {"unordered": True, "nocase": True},
        "logo_uri": {},
        "optional_scopes": {},
        "policy_uri": {},
        "post_logout_redirect_uris": {},
        "redirect_uris": {"unordered": True},
        "response_types": {"unordered": True, "nocase": True},
        "scopes": {"unordered": True},
        "token_endpoint_auth_method": {"nocase": True},
        "tos_uri": {},
        "visibility": {"nocase": True},
    },
    "create": ["POST", "/accounts/{account_id}/oauth_clients"],
    "read": ["GET", "/accounts/{account_id}/oauth_clients/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/oauth_clients/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/oauth_clients/{id}"],
    "list": "/accounts/{account_id}/oauth_clients",
    "id": "client_id",
    "match": ["client_name"],
    "required": [
        "client_name",
        "grant_types",
        "redirect_uris",
        "response_types",
        "scopes",
        "token_endpoint_auth_method",
    ],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "allowed_cors_origins": dict(type="list", elements="str"),
    "client_name": dict(type="str"),
    "client_uri": dict(type="str"),
    "grant_types": dict(type="list", elements="str", choices=["authorization_code", "refresh_token"]),
    "logo_uri": dict(type="str"),
    "optional_scopes": dict(type="list", elements="str"),
    "policy_uri": dict(type="str"),
    "post_logout_redirect_uris": dict(type="list", elements="str"),
    "redirect_uris": dict(type="list", elements="str"),
    "response_types": dict(type="list", elements="str", choices=["token", "id_token", "code"]),
    "scopes": dict(type="list", elements="str"),
    "token_endpoint_auth_method": dict(type="str", choices=["none", "client_secret_basic", "client_secret_post"]),
    "tos_uri": dict(type="str"),
    "visibility": dict(type="str", choices=["public"]),
    "match_on": dict(
        type="list",
        elements="str",
        choices=[
            "client_name",
            "client_uri",
            "logo_uri",
            "policy_uri",
            "token_endpoint_auth_method",
            "tos_uri",
            "visibility",
        ],
        default=["client_name"],
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
