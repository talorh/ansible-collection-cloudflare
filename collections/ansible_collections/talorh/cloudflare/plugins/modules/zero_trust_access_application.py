#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_access_application
short_description: Manage Cloudflare Access applications
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Puts your own sites, SaaS applications, SSH servers and MCP servers behind Cloudflare Access.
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
      - The ID of an existing Access application.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  allow_authenticate_via_warp:
    description:
      - When set to true, users can authenticate to this application using their WARP session. When set to
        false this application will always require direct IdP authentication. This setting always overrides
        the organization setting for WARP authentication.
    type: bool
  allow_iframe:
    description:
      - Enables loading application content in an iFrame.
    type: bool
  allowed_idps:
    description:
      - The IDs or names of the identity providers people can use. The default is all of them.
    type: list
    elements: str
  app_launcher_logo_url:
    description:
      - The image URL of the logo shown in the App Launcher header.
    type: str
  app_launcher_visible:
    description:
      - Displays the application in the App Launcher.
    type: bool
  auto_redirect_to_identity:
    description:
      - When set to V(true), users skip the identity provider selection step during login. You must specify
        only one identity provider in allowed_idps.
    type: bool
  bg_color:
    description:
      - The background color of the App Launcher page.
    type: str
  cors_headers:
    description:
      - The CORS headers.
    type: dict
    suboptions:
      allow_all_headers:
        description:
          - Allows all HTTP request headers.
        type: bool
      allow_all_methods:
        description:
          - Allows all HTTP request methods.
        type: bool
      allow_all_origins:
        description:
          - Allows all origins.
        type: bool
      allow_credentials:
        description:
          - When set to V(true), includes credentials (cookies, authorization headers, or TLS client
            certificates) with requests.
        type: bool
      allowed_headers:
        description:
          - Allowed HTTP request headers.
        type: list
        elements: str
      allowed_methods:
        description:
          - Allowed HTTP request methods.
        type: list
        elements: str
        choices:
          - GET
          - POST
          - HEAD
          - PUT
          - DELETE
          - CONNECT
          - OPTIONS
          - TRACE
          - PATCH
      allowed_origins:
        description:
          - Allowed origins.
        type: list
        elements: str
      max_age:
        description:
          - The maximum number of seconds the results of a preflight request can be cached.
          - Between -1 and 86400.
        type: float
  custom_deny_message:
    description:
      - The custom error message shown to a user when they are denied access to the application.
    type: str
  custom_deny_url:
    description:
      - The custom URL a user is redirected to when they are denied access to the application when failing
        identity-based rules.
    type: str
  custom_non_identity_deny_url:
    description:
      - The custom URL a user is redirected to when they are denied access to the application when failing
        non-identity rules.
    type: str
  custom_pages:
    description:
      - The custom pages that will be displayed when applicable for this application.
      - You can use a name in place of an ID.
    type: list
    elements: str
  destinations:
    description:
      - List of destinations secured by Access. This supersedes O(self_hosted_domains) to allow for more
        flexibility in defining different types of domains. If O(destinations) are provided, then
        O(self_hosted_domains) will be ignored.
    type: list
    elements: dict
    suboptions:
      cidr:
        description:
          - The CIDR range of the destination. Single IPs will be computed as /32.
        type: str
      hostname:
        description:
          - The hostname of the destination. Matches a valid SNI served by an HTTPS origin.
        type: str
      l4_protocol:
        description:
          - The L4 protocol of the destination. When omitted, both UDP and TCP traffic will match.
        type: str
        choices:
          - tcp
          - udp
      mcp_server_id:
        description:
          - A MCP server id configured in ai-controls. Access will secure the MCP server if accessed through a
            MCP portal.
        type: str
      overrides:
        description:
          - Rules that override how Access handles requests to this destination. Each rule can make a matching
            path public, bypassing Access authentication. Overrides are supported for public destinations and
            Worker destinations.
          - At most 25 items.
        type: list
        elements: dict
        suboptions:
          behavior:
            description:
              - 'The behavior to apply to matching requests. Available value: "public".'
            type: str
            choices:
              - public
            required: true
          path_pattern:
            description:
              - The request path pattern to match. Wildcards (V(*)) are supported, but each path segment may
                have at most one wildcard. Unlike the V(uri) in public destinations, override path patterns do
                not implicitly cover subpaths; to do that, use a wildcard.
              - Between 1 and 512 characters.
            type: str
            required: true
      port_range:
        description:
          - The port range of the destination. Can be a single port or a range of ports. When omitted, all
            ports will match.
        type: str
      type:
        description:
          - The type.
          - Cloudflare uses V(public) if you never set it.
        type: str
        choices:
          - public
          - private
          - via_mcp_server_portal
          - worker
          - preview_worker
          - all_workers
          - all_preview_workers
      uri:
        description:
          - The URI of the destination. Public destinations' URIs can include a domain and path with
            L(wildcards, https://developers.cloudflare.com/cloudflare-one/policies/access/app-paths/).
        type: str
      vnet_id:
        description:
          - The VNET ID to match the destination. When omitted, all VNETs will match.
          - You can use a name in place of an ID.
        type: str
      worker_id:
        description:
          - The ID of the Cloudflare Worker to protect with Access. Required when type is V(worker) or
            V(preview_worker).
        type: str
  domain:
    description:
      - The address of the application, such as V(intranet.example.com/admin).
    type: str
  enable_binding_cookie:
    description:
      - Enables the binding cookie, which increases security against compromised authorization tokens and CSRF
        attacks.
    type: bool
  footer_links:
    description:
      - The links in the App Launcher footer.
    type: list
    elements: dict
    suboptions:
      name:
        description:
          - The hypertext in the footer link.
        type: str
        required: true
      url:
        description:
          - The hyperlink in the footer link.
        type: str
        required: true
  header_bg_color:
    description:
      - The background color of the App Launcher header.
    type: str
  http_only_cookie_attribute:
    description:
      - Enables the HttpOnly cookie attribute, which increases security against XSS attacks.
    type: bool
  landing_page_design:
    description:
      - The design of the App Launcher landing page shown to users when they log in.
    type: dict
    suboptions:
      button_color:
        description:
          - The background color of the log in button on the landing page.
        type: str
      button_text_color:
        description:
          - The color of the text in the log in button on the landing page.
        type: str
      image_url:
        description:
          - The URL of the image shown on the landing page.
        type: str
      message:
        description:
          - The message shown on the landing page.
        type: str
      title:
        description:
          - The title shown on the landing page.
          - Cloudflare uses V(Welcome!) if you never set it.
        type: str
  logo_url:
    description:
      - The image URL for the logo shown in the App Launcher dashboard.
    type: str
  mfa_config:
    description:
      - Configures multi-factor authentication (MFA) settings for the application. Only valid for self_hosted,
        ssh, vnc, rdp, and infrastructure application types. For infrastructure applications, supported
        authenticators are V(piv_key) and V(ssh_fido2_key); for other application types use V(totp),
        V(biometrics), or V(security_key).
    type: dict
    suboptions:
      allowed_authenticators:
        description:
          - The authenticators allowed for MFA.
        type: list
        elements: str
        choices:
          - totp
          - biometrics
          - security_key
          - piv_key
          - ssh_fido2_key
      mfa_disabled:
        description:
          - Whether MFA is disabled for this application.
        type: bool
      session_duration:
        description:
          - How often a user will be forced to re-authenticate with MFA.
        type: str
  name:
    description:
      - The name of the application.
    type: str
  oauth_configuration:
    description:
      - Optional configuration for managing an OAuth authorization flow controlled by Access. When set, Access
        will act as the OAuth authorization server for this application. This feature is currently in beta.
    type: dict
    suboptions:
      dynamic_client_registration:
        description:
          - Settings for OAuth dynamic client registration.
        type: dict
        suboptions:
          allow_any_on_localhost:
            description:
              - Allows any client with redirect URIs on localhost.
            type: bool
          allow_any_on_loopback:
            description:
              - Allows any client with redirect URIs on 127.0.0.1.
            type: bool
          allowed_uris:
            description:
              - The URIs that are allowed as redirect URIs for dynamically registered clients. Must use the
                V(https) protocol. Paths may end in V(/*) to match all sub-paths.
            type: list
            elements: str
          enabled:
            description:
              - Whether dynamic client registration is enabled.
            type: bool
      enabled:
        description:
          - Whether the OAuth configuration is enabled for this application. When set to V(false), Access will
            not handle OAuth for this application. Defaults to V(true) if omitted.
        type: bool
      grant:
        description:
          - Settings for OAuth grant behavior.
        type: dict
        suboptions:
          access_token_lifetime:
            description:
              - The lifetime of the access token. Must be in the format V(300ms) or V(2h45m). Valid time units
                are ns, us (or µs), ms, s, m, h.
            type: str
          session_duration:
            description:
              - The duration of the OAuth session. Must be in the format V(300ms) or V(2h45m). Valid time
                units are ns, us (or µs), ms, s, m, h.
            type: str
  options_preflight_bypass:
    description:
      - Allows options preflight requests to bypass Access authentication and go directly to the origin.
        Cannot turn on if cors_headers is set.
    type: bool
  path_cookie_attribute:
    description:
      - Enables cookie paths to scope an application's JWT to the application path. If disabled, the JWT will
        scope to the hostname by default.
    type: bool
  policies:
    description:
      - The policies of the application, in the order they are checked. To use a policy from
        V(talorh.cloudflare.zero_trust_access_policy), set only its O(id). The complete list replaces the
        current one.
    type: list
    elements: dict
    suboptions:
      connection_rules:
        description:
          - The rules that define how users may connect to the targets secured by your application.
        type: dict
        suboptions:
          rdp:
            description:
              - The RDP-specific rules that define clipboard behavior for RDP connections.
            type: dict
            suboptions:
              allowed_clipboard_local_to_remote_formats:
                description:
                  - Clipboard formats allowed when copying from local machine to remote RDP session.
                type: list
                elements: str
                choices:
                  - text
                  - file
              allowed_clipboard_remote_to_local_formats:
                description:
                  - Clipboard formats allowed when copying from remote RDP session to local machine.
                type: list
                elements: str
                choices:
                  - text
                  - file
          ssh:
            description:
              - The SSH-specific rules that define how users may connect to the targets secured by your
                application.
            type: dict
            suboptions:
              allow_email_alias:
                description:
                  - Enables using Identity Provider email alias as SSH username.
                type: bool
              usernames:
                description:
                  - Contains the Unix usernames that may be used when connecting over SSH.
                type: list
                elements: str
                required: true
      decision:
        description:
          - The action Access will take if a user matches this policy. Infrastructure application policies can
            only use the Allow action.
        type: str
        choices:
          - allow
          - deny
          - non_identity
          - bypass
      exclude:
        description:
          - Rules evaluated with a NOT logical operator. To match the policy, a user cannot meet any of the
            Exclude rules.
        type: list
        elements: dict
        suboptions:
          any_valid_service_token:
            description:
              - An empty object which matches on all service tokens.
            type: dict
          auth_context:
            description:
              - The auth context.
            type: dict
            suboptions:
              ac_id:
                description:
                  - The ACID of an Authentication context.
                type: str
                required: true
              id:
                description:
                  - The ID of an Authentication context.
                type: str
                required: true
              identity_provider_id:
                description:
                  - The ID or name of your Azure identity provider.
                type: str
                required: true
          auth_method:
            description:
              - The auth method.
            type: dict
            suboptions:
              auth_method:
                description:
                  - The type of authentication method
                    U(https://datatracker.ietf.org/doc/html/rfc8176#section-2).
                type: str
                required: true
          azure_ad:
            description:
              - The azure ad.
            type: dict
            suboptions:
              id:
                description:
                  - The ID of an Azure group.
                type: str
                required: true
              identity_provider_id:
                description:
                  - The ID or name of your Azure identity provider.
                type: str
                required: true
          certificate:
            description:
              - The certificate.
            type: dict
          common_name:
            description:
              - The common name.
            type: dict
            suboptions:
              common_name:
                description:
                  - The common name to match.
                type: str
                required: true
          device_posture:
            description:
              - The device posture.
            type: dict
            suboptions:
              integration_uid:
                description:
                  - The ID or name of a device posture integration.
                type: str
                required: true
          email:
            description:
              - The email.
            type: dict
            suboptions:
              email:
                description:
                  - The email of the user.
                type: str
                required: true
          email_domain:
            description:
              - The email domain.
            type: dict
            suboptions:
              domain:
                description:
                  - The email domain to match.
                type: str
                required: true
          email_list:
            description:
              - The email list.
            type: dict
            suboptions:
              id:
                description:
                  - The ID or name of a previously created email list.
                type: str
                required: true
          everyone:
            description:
              - An empty object which matches on all users.
            type: dict
          external_evaluation:
            description:
              - The external evaluation.
            type: dict
            suboptions:
              evaluate_url:
                description:
                  - The API endpoint containing your business logic.
                type: str
                required: true
              keys_url:
                description:
                  - The API endpoint containing the key that Access uses to verify that the response came from
                    your API.
                type: str
                required: true
          geo:
            description:
              - The geo.
            type: dict
            suboptions:
              country_code:
                description:
                  - The country code that should be matched.
                type: str
                required: true
          github_organization:
            description:
              - The github organization.
            type: dict
            suboptions:
              identity_provider_id:
                description:
                  - The ID or name of your Github identity provider.
                type: str
                required: true
              name:
                description:
                  - The name of the organization.
                type: str
                required: true
              team:
                description:
                  - The name of the team.
                type: str
          group:
            description:
              - The group.
            type: dict
            suboptions:
              id:
                description:
                  - The ID or name of a previously created Access group.
                type: str
                required: true
          gsuite:
            description:
              - The gsuite.
            type: dict
            suboptions:
              email:
                description:
                  - The email of the Google Workspace group.
                type: str
                required: true
              identity_provider_id:
                description:
                  - The ID or name of your Google Workspace identity provider.
                type: str
                required: true
          ip:
            description:
              - The IP.
            type: dict
            suboptions:
              ip:
                description:
                  - An IPv4 or IPv6 CIDR block.
                type: str
                required: true
          ip_list:
            description:
              - The IP list.
            type: dict
            suboptions:
              id:
                description:
                  - The ID or name of a previously created IP list.
                type: str
                required: true
          linked_app_token:
            description:
              - The linked app token.
            type: dict
            suboptions:
              app_uid:
                description:
                  - The ID or name of an Access OIDC SaaS application.
                type: str
                required: true
          login_method:
            description:
              - The login method.
            type: dict
            suboptions:
              id:
                description:
                  - The ID or name of an identity provider.
                type: str
                required: true
          oidc:
            description:
              - The OIDC.
            type: dict
            suboptions:
              claim_name:
                description:
                  - The name of the OIDC claim.
                type: str
                required: true
              claim_value:
                description:
                  - The OIDC claim value to look for.
                type: str
                required: true
              identity_provider_id:
                description:
                  - The ID or name of your OIDC identity provider.
                type: str
                required: true
          okta:
            description:
              - The okta.
            type: dict
            suboptions:
              identity_provider_id:
                description:
                  - The ID or name of your Okta identity provider.
                type: str
                required: true
              name:
                description:
                  - The name of the Okta group.
                type: str
                required: true
          saml:
            description:
              - The SAML.
            type: dict
            suboptions:
              attribute_name:
                description:
                  - The name of the SAML attribute.
                type: str
                required: true
              attribute_value:
                description:
                  - The SAML attribute value to look for.
                type: str
                required: true
              identity_provider_id:
                description:
                  - The ID or name of your SAML identity provider.
                type: str
                required: true
          service_token:
            description:
              - The service token.
            type: dict
            suboptions:
              token_id:
                description:
                  - The ID or name of a Service Token.
                type: str
                required: true
      id:
        description:
          - The ID or name of a reusable policy.
        type: str
      include:
        description:
          - Rules evaluated with an OR logical operator. A user needs to meet only one of the Include rules.
        type: list
        elements: dict
        suboptions:
          any_valid_service_token:
            description:
              - An empty object which matches on all service tokens.
            type: dict
          auth_context:
            description:
              - The auth context.
            type: dict
            suboptions:
              ac_id:
                description:
                  - The ACID of an Authentication context.
                type: str
                required: true
              id:
                description:
                  - The ID of an Authentication context.
                type: str
                required: true
              identity_provider_id:
                description:
                  - The ID or name of your Azure identity provider.
                type: str
                required: true
          auth_method:
            description:
              - The auth method.
            type: dict
            suboptions:
              auth_method:
                description:
                  - The type of authentication method
                    U(https://datatracker.ietf.org/doc/html/rfc8176#section-2).
                type: str
                required: true
          azure_ad:
            description:
              - The azure ad.
            type: dict
            suboptions:
              id:
                description:
                  - The ID of an Azure group.
                type: str
                required: true
              identity_provider_id:
                description:
                  - The ID or name of your Azure identity provider.
                type: str
                required: true
          certificate:
            description:
              - The certificate.
            type: dict
          common_name:
            description:
              - The common name.
            type: dict
            suboptions:
              common_name:
                description:
                  - The common name to match.
                type: str
                required: true
          device_posture:
            description:
              - The device posture.
            type: dict
            suboptions:
              integration_uid:
                description:
                  - The ID or name of a device posture integration.
                type: str
                required: true
          email:
            description:
              - The email.
            type: dict
            suboptions:
              email:
                description:
                  - The email of the user.
                type: str
                required: true
          email_domain:
            description:
              - The email domain.
            type: dict
            suboptions:
              domain:
                description:
                  - The email domain to match.
                type: str
                required: true
          email_list:
            description:
              - The email list.
            type: dict
            suboptions:
              id:
                description:
                  - The ID or name of a previously created email list.
                type: str
                required: true
          everyone:
            description:
              - An empty object which matches on all users.
            type: dict
          external_evaluation:
            description:
              - The external evaluation.
            type: dict
            suboptions:
              evaluate_url:
                description:
                  - The API endpoint containing your business logic.
                type: str
                required: true
              keys_url:
                description:
                  - The API endpoint containing the key that Access uses to verify that the response came from
                    your API.
                type: str
                required: true
          geo:
            description:
              - The geo.
            type: dict
            suboptions:
              country_code:
                description:
                  - The country code that should be matched.
                type: str
                required: true
          github_organization:
            description:
              - The github organization.
            type: dict
            suboptions:
              identity_provider_id:
                description:
                  - The ID or name of your Github identity provider.
                type: str
                required: true
              name:
                description:
                  - The name of the organization.
                type: str
                required: true
              team:
                description:
                  - The name of the team.
                type: str
          group:
            description:
              - The group.
            type: dict
            suboptions:
              id:
                description:
                  - The ID or name of a previously created Access group.
                type: str
                required: true
          gsuite:
            description:
              - The gsuite.
            type: dict
            suboptions:
              email:
                description:
                  - The email of the Google Workspace group.
                type: str
                required: true
              identity_provider_id:
                description:
                  - The ID or name of your Google Workspace identity provider.
                type: str
                required: true
          ip:
            description:
              - The IP.
            type: dict
            suboptions:
              ip:
                description:
                  - An IPv4 or IPv6 CIDR block.
                type: str
                required: true
          ip_list:
            description:
              - The IP list.
            type: dict
            suboptions:
              id:
                description:
                  - The ID or name of a previously created IP list.
                type: str
                required: true
          linked_app_token:
            description:
              - The linked app token.
            type: dict
            suboptions:
              app_uid:
                description:
                  - The ID or name of an Access OIDC SaaS application.
                type: str
                required: true
          login_method:
            description:
              - The login method.
            type: dict
            suboptions:
              id:
                description:
                  - The ID or name of an identity provider.
                type: str
                required: true
          oidc:
            description:
              - The OIDC.
            type: dict
            suboptions:
              claim_name:
                description:
                  - The name of the OIDC claim.
                type: str
                required: true
              claim_value:
                description:
                  - The OIDC claim value to look for.
                type: str
                required: true
              identity_provider_id:
                description:
                  - The ID or name of your OIDC identity provider.
                type: str
                required: true
          okta:
            description:
              - The okta.
            type: dict
            suboptions:
              identity_provider_id:
                description:
                  - The ID or name of your Okta identity provider.
                type: str
                required: true
              name:
                description:
                  - The name of the Okta group.
                type: str
                required: true
          saml:
            description:
              - The SAML.
            type: dict
            suboptions:
              attribute_name:
                description:
                  - The name of the SAML attribute.
                type: str
                required: true
              attribute_value:
                description:
                  - The SAML attribute value to look for.
                type: str
                required: true
              identity_provider_id:
                description:
                  - The ID or name of your SAML identity provider.
                type: str
                required: true
          service_token:
            description:
              - The service token.
            type: dict
            suboptions:
              token_id:
                description:
                  - The ID or name of a Service Token.
                type: str
                required: true
      mfa_config:
        description:
          - Configures multi-factor authentication (MFA) settings for this policy. For infrastructure
            applications, supported authenticators are V(piv_key) and V(ssh_fido2_key); for other application
            types use V(totp), V(biometrics), or V(security_key).
        type: dict
        suboptions:
          allowed_authenticators:
            description:
              - The authenticators allowed for MFA.
            type: list
            elements: str
            choices:
              - totp
              - biometrics
              - security_key
              - piv_key
              - ssh_fido2_key
          mfa_disabled:
            description:
              - Whether MFA is disabled for this policy.
            type: bool
          session_duration:
            description:
              - How often a user will be forced to re-authenticate with MFA.
            type: str
      name:
        description:
          - The name of the Access policy.
        type: str
      precedence:
        description:
          - The place of the policy in the order. The default is its place in the list.
        type: int
      require:
        description:
          - Rules evaluated with an AND logical operator. To match the policy, a user must meet all of the
            Require rules.
        type: list
        elements: dict
        suboptions:
          any_valid_service_token:
            description:
              - An empty object which matches on all service tokens.
            type: dict
          auth_context:
            description:
              - The auth context.
            type: dict
            suboptions:
              ac_id:
                description:
                  - The ACID of an Authentication context.
                type: str
                required: true
              id:
                description:
                  - The ID of an Authentication context.
                type: str
                required: true
              identity_provider_id:
                description:
                  - The ID or name of your Azure identity provider.
                type: str
                required: true
          auth_method:
            description:
              - The auth method.
            type: dict
            suboptions:
              auth_method:
                description:
                  - The type of authentication method
                    U(https://datatracker.ietf.org/doc/html/rfc8176#section-2).
                type: str
                required: true
          azure_ad:
            description:
              - The azure ad.
            type: dict
            suboptions:
              id:
                description:
                  - The ID of an Azure group.
                type: str
                required: true
              identity_provider_id:
                description:
                  - The ID or name of your Azure identity provider.
                type: str
                required: true
          certificate:
            description:
              - The certificate.
            type: dict
          common_name:
            description:
              - The common name.
            type: dict
            suboptions:
              common_name:
                description:
                  - The common name to match.
                type: str
                required: true
          device_posture:
            description:
              - The device posture.
            type: dict
            suboptions:
              integration_uid:
                description:
                  - The ID or name of a device posture integration.
                type: str
                required: true
          email:
            description:
              - The email.
            type: dict
            suboptions:
              email:
                description:
                  - The email of the user.
                type: str
                required: true
          email_domain:
            description:
              - The email domain.
            type: dict
            suboptions:
              domain:
                description:
                  - The email domain to match.
                type: str
                required: true
          email_list:
            description:
              - The email list.
            type: dict
            suboptions:
              id:
                description:
                  - The ID or name of a previously created email list.
                type: str
                required: true
          everyone:
            description:
              - An empty object which matches on all users.
            type: dict
          external_evaluation:
            description:
              - The external evaluation.
            type: dict
            suboptions:
              evaluate_url:
                description:
                  - The API endpoint containing your business logic.
                type: str
                required: true
              keys_url:
                description:
                  - The API endpoint containing the key that Access uses to verify that the response came from
                    your API.
                type: str
                required: true
          geo:
            description:
              - The geo.
            type: dict
            suboptions:
              country_code:
                description:
                  - The country code that should be matched.
                type: str
                required: true
          github_organization:
            description:
              - The github organization.
            type: dict
            suboptions:
              identity_provider_id:
                description:
                  - The ID or name of your Github identity provider.
                type: str
                required: true
              name:
                description:
                  - The name of the organization.
                type: str
                required: true
              team:
                description:
                  - The name of the team.
                type: str
          group:
            description:
              - The group.
            type: dict
            suboptions:
              id:
                description:
                  - The ID or name of a previously created Access group.
                type: str
                required: true
          gsuite:
            description:
              - The gsuite.
            type: dict
            suboptions:
              email:
                description:
                  - The email of the Google Workspace group.
                type: str
                required: true
              identity_provider_id:
                description:
                  - The ID or name of your Google Workspace identity provider.
                type: str
                required: true
          ip:
            description:
              - The IP.
            type: dict
            suboptions:
              ip:
                description:
                  - An IPv4 or IPv6 CIDR block.
                type: str
                required: true
          ip_list:
            description:
              - The IP list.
            type: dict
            suboptions:
              id:
                description:
                  - The ID or name of a previously created IP list.
                type: str
                required: true
          linked_app_token:
            description:
              - The linked app token.
            type: dict
            suboptions:
              app_uid:
                description:
                  - The ID or name of an Access OIDC SaaS application.
                type: str
                required: true
          login_method:
            description:
              - The login method.
            type: dict
            suboptions:
              id:
                description:
                  - The ID or name of an identity provider.
                type: str
                required: true
          oidc:
            description:
              - The OIDC.
            type: dict
            suboptions:
              claim_name:
                description:
                  - The name of the OIDC claim.
                type: str
                required: true
              claim_value:
                description:
                  - The OIDC claim value to look for.
                type: str
                required: true
              identity_provider_id:
                description:
                  - The ID or name of your OIDC identity provider.
                type: str
                required: true
          okta:
            description:
              - The okta.
            type: dict
            suboptions:
              identity_provider_id:
                description:
                  - The ID or name of your Okta identity provider.
                type: str
                required: true
              name:
                description:
                  - The name of the Okta group.
                type: str
                required: true
          saml:
            description:
              - The SAML.
            type: dict
            suboptions:
              attribute_name:
                description:
                  - The name of the SAML attribute.
                type: str
                required: true
              attribute_value:
                description:
                  - The SAML attribute value to look for.
                type: str
                required: true
              identity_provider_id:
                description:
                  - The ID or name of your SAML identity provider.
                type: str
                required: true
          service_token:
            description:
              - The service token.
            type: dict
            suboptions:
              token_id:
                description:
                  - The ID or name of a Service Token.
                type: str
                required: true
      session_duration:
        description:
          - 'The amount of time that tokens issued for the application will be valid. Must be in the format
            V(300ms) or V(2h45m). Valid time units are: ns, us (or µs), ms, s, m, h. Takes precedence over the
            application''s O(policies.session_duration). Only for policies created in the application (with
            O(policies.include)), and not supported by infrastructure applications.'
        type: str
  read_service_tokens_from_header:
    description:
      - 'Allows matching Access Service Tokens passed HTTP in a single header with this name. This works as an
        alternative to the (CF-Access-Client-Id, CF-Access-Client-Secret) pair of headers. The header value
        will be interpreted as a json object similar to: { "cf-access-client-id":
        "88bf3b6d86161464f6509f7219099e57.access.example.com", "cf-access-client-secret":
        "bdd31cbc4dec990953e39163fbbb194c93313ca9f0a6e420346af9d326b1d2a5" }.'
    type: str
  saas_app:
    description:
      - The saas app.
    type: dict
    suboptions:
      access_token_lifetime:
        description:
          - The lifetime of the OIDC Access Token after creation. Valid units are m,h. Must be greater than or
            equal to 1m and less than or equal to 24h.
        type: str
      allow_pkce_without_client_secret:
        description:
          - If client secret should be required on the token endpoint when authorization_code_with_pkce grant
            is used.
        type: bool
      app_launcher_url:
        description:
          - The URL where this applications tile redirects users.
        type: str
      auth_type:
        description:
          - Optional identifier indicating the authentication protocol used for the saas app. Required for
            OIDC. Default if unset is "saml".
        type: str
        choices:
          - saml
          - oidc
      consumer_service_url:
        description:
          - The service provider's endpoint that is responsible for receiving and parsing a SAML assertion.
        type: str
      custom_attributes:
        description:
          - The custom attributes.
        type: list
        elements: dict
        suboptions:
          friendly_name:
            description:
              - The SAML FriendlyName of the attribute.
            type: str
          name:
            description:
              - The name of the attribute.
            type: str
          name_format:
            description:
              - A globally unique name for an identity or service provider.
            type: str
            choices:
              - urn:oasis:names:tc:SAML:2.0:attrname-format:unspecified
              - urn:oasis:names:tc:SAML:2.0:attrname-format:basic
              - urn:oasis:names:tc:SAML:2.0:attrname-format:uri
          required:
            description:
              - If the attribute is required when building a SAML assertion.
            type: bool
          source:
            description:
              - The source.
            type: dict
            suboptions:
              name:
                description:
                  - The name of the IdP attribute.
                type: str
              name_by_idp:
                description:
                  - A mapping from IdP ID to attribute name.
                type: list
                elements: dict
                suboptions:
                  idp_id:
                    description:
                      - The UID of the IdP.
                      - You can use a name in place of an ID.
                    type: str
                  source_name:
                    description:
                      - The name of the IdP provided attribute.
                    type: str
      custom_claims:
        description:
          - The custom claims.
        type: list
        elements: dict
        suboptions:
          name:
            description:
              - The name of the claim.
            type: str
          required:
            description:
              - If the claim is required when building an OIDC token.
            type: bool
          scope:
            description:
              - The scope of the claim.
            type: str
            choices:
              - groups
              - profile
              - email
              - openid
          source:
            description:
              - The source.
            type: dict
            suboptions:
              name:
                description:
                  - The name of the IdP claim.
                type: str
              name_by_idp:
                description:
                  - A mapping from IdP ID to claim name.
                type: dict
      default_relay_state:
        description:
          - The URL that the user will be redirected to after a successful login for IDP initiated logins.
        type: str
      grant_types:
        description:
          - The OIDC flows supported by this application.
        type: list
        elements: str
        choices:
          - authorization_code
          - authorization_code_with_pkce
          - refresh_tokens
          - hybrid
          - implicit
      group_filter_regex:
        description:
          - A regex to filter Cloudflare groups returned in ID token and userinfo endpoint.
        type: str
      hybrid_and_implicit_options:
        description:
          - The hybrid and implicit options.
        type: dict
        suboptions:
          return_access_token_from_authorization_endpoint:
            description:
              - If an Access Token should be returned from the OIDC Authorization endpoint.
            type: bool
          return_id_token_from_authorization_endpoint:
            description:
              - If an ID Token should be returned from the OIDC Authorization endpoint.
            type: bool
      idp_entity_id:
        description:
          - The unique identifier for your SaaS application.
        type: str
      name_id_format:
        description:
          - The format of the name identifier sent to the SaaS application.
        type: str
        choices:
          - id
          - email
      name_id_transform_jsonata:
        description:
          - A L(JSONata, https://jsonata.org/) expression that transforms an application's user identities
            into a NameID value for its SAML assertion. This expression should evaluate to a singular string.
            The output of this expression can override the O(saas_app.name_id_format) setting.
        type: str
      redirect_uris:
        description:
          - The permitted URL's for Cloudflare to return Authorization codes and Access/ID tokens.
        type: list
        elements: str
      refresh_token_options:
        description:
          - The refresh token options.
        type: dict
        suboptions:
          lifetime:
            description:
              - How long a refresh token will be valid for after creation. Valid units are m,h,d. Must be
                longer than 1m.
            type: str
      saml_attribute_transform_jsonata:
        description:
          - A [JSONata] (https://jsonata.org/) expression that transforms an application's user identities
            into attribute assertions in the SAML response. The expression can transform id, email, name, and
            groups values. It can also transform fields listed in the saml_attributes or oidc_fields of the
            identity provider used to authenticate. The output of this expression must be a JSON object.
        type: str
      scopes:
        description:
          - Define the user information shared with access, "offline_access" scope will be automatically
            enabled if refresh tokens are enabled.
        type: list
        elements: str
        choices:
          - openid
          - groups
          - email
          - profile
      sp_entity_id:
        description:
          - A globally unique name for an identity or service provider.
        type: str
      sso_endpoint:
        description:
          - The endpoint where your SaaS application will send login requests.
        type: str
  same_site_cookie_attribute:
    description:
      - Sets the SameSite cookie setting, which provides increased security against CSRF attacks.
    type: str
  scim_config:
    description:
      - Configuration for provisioning to this application via SCIM. This is currently in closed beta.
    type: dict
    suboptions:
      authentication:
        description:
          - Attributes for configuring HTTP Basic authentication scheme for SCIM provisioning to an
            application.
        type: dict
        suboptions:
          authorization_url:
            description:
              - URL used to generate the auth code used during token generation.
            type: str
          client_id:
            description:
              - Client ID used to authenticate when generating a token for authenticating with the remote SCIM
                service.
            type: str
          client_secret:
            description:
              - Secret used to authenticate when generating a token for authenticating with the remove SCIM
                service.
            type: str
          password:
            description:
              - Password used to authenticate with the remote SCIM service.
            type: str
          scheme:
            description:
              - The authentication scheme to use when making SCIM requests to this application.
            type: str
            choices:
              - httpbasic
              - oauthbearertoken
              - oauth2
              - access_service_token
            required: true
          scopes:
            description:
              - The authorization scopes to request when generating the token used to authenticate with the
                remove SCIM service.
            type: list
            elements: str
          token:
            description:
              - Token used to authenticate with the remote SCIM service.
            type: str
          token_url:
            description:
              - URL used to generate the token used to authenticate with the remote SCIM service.
            type: str
          user:
            description:
              - User name used to authenticate with the remote SCIM service.
            type: str
      deactivate_on_delete:
        description:
          - 'If false, propagates DELETE requests to the target application for SCIM resources. If true, sets
            ''active'' to false on the SCIM resource. Note: Some targets do not support DELETE operations.'
        type: bool
      enabled:
        description:
          - Whether SCIM provisioning is turned on for this application.
        type: bool
      idp_uid:
        description:
          - The UID of the IdP to use as the source for SCIM resources to provision to this application.
          - You can use a name in place of an ID.
        type: str
        required: true
      mappings:
        description:
          - A list of mappings to apply to SCIM resources before provisioning them in this application. These
            can transform or filter the resources to be provisioned.
        type: list
        elements: dict
        suboptions:
          enabled:
            description:
              - Whether or not this mapping is enabled.
            type: bool
          filter:
            description:
              - A L(SCIM filter expression, https://datatracker.ietf.org/doc/html/rfc7644#section-3.4.2.2)
                that matches resources that should be provisioned to this application.
            type: str
          operations:
            description:
              - Whether or not this mapping applies to creates, updates, or deletes.
            type: dict
            suboptions:
              create:
                description:
                  - Whether or not this mapping applies to create (POST) operations.
                type: bool
              delete:
                description:
                  - Whether or not this mapping applies to DELETE operations.
                type: bool
              update:
                description:
                  - Whether or not this mapping applies to update (PATCH/PUT) operations.
                type: bool
          schema:
            description:
              - Which SCIM resource type this mapping applies to.
            type: str
            required: true
          strictness:
            description:
              - The level of adherence to outbound resource schemas when provisioning to this mapping.
                'Strict' removes unknown values, while 'passthrough' passes unknown values to the target.
            type: str
            choices:
              - strict
              - passthrough
          transform_jsonata:
            description:
              - A L(JSONata, https://jsonata.org/) expression that transforms the resource before provisioning
                it in the application.
            type: str
      remote_uri:
        description:
          - The base URI for the application's SCIM-compatible API.
        type: str
        required: true
  self_hosted_domains:
    description:
      - List of public domains that Access will secure. This field is deprecated in favor of O(destinations)
        and will be supported until November 21, 2025. If O(destinations) are provided, then
        O(self_hosted_domains) will be ignored.
      - Deprecated by Cloudflare. This attribute is deprecated.
    type: list
    elements: str
  service_auth_401_redirect:
    description:
      - Returns a 401 status code when the request is blocked by a Service Auth policy.
    type: bool
  session_duration:
    description:
      - How long a sign-in lasts, such as V(24h).
    type: str
  skip_app_launcher_login_page:
    description:
      - Determines when to skip the App Launcher landing page.
    type: bool
  skip_interstitial:
    description:
      - Enables automatic authentication through cloudflared.
    type: bool
  tags:
    description:
      - The tags of the application. Create them with V(talorh.cloudflare.zero_trust_access_tag) first.
    type: list
    elements: str
  target_criteria:
    description:
      - Defines targets covered by the application. Use either the legacy top-level target_attributes format
        or the rule format, but not both. The rule format requires include; require and exclude are optional.
        Each rule must contain a non-empty target_attributes or tags selector. Hostname selectors accept
        1-5000 non-empty strings. Tag maps accept 1-50 non-empty keys, each with 1-50 non-empty values.
    type: list
    elements: dict
    suboptions:
      exclude:
        description:
          - Target is excluded when any selector in this rule matches.
        type: dict
        suboptions:
          tags:
            description:
              - Map of target tag keys to values. Values within a key are OR'd.
            type: dict
          target_attributes:
            description:
              - Hostname selector map. Only the hostname key is supported.
            type: dict
            suboptions:
              hostname:
                description:
                  - The hostname.
                type: list
                elements: str
                required: true
      include:
        description:
          - Target matches when any selector in this rule matches.
        type: dict
        suboptions:
          tags:
            description:
              - Map of target tag keys to values. Values within a key are OR'd.
            type: dict
          target_attributes:
            description:
              - Hostname selector map. Only the hostname key is supported.
            type: dict
            suboptions:
              hostname:
                description:
                  - The hostname.
                type: list
                elements: str
                required: true
      port:
        description:
          - The port that the targets use for the chosen communication protocol. A port cannot be assigned to
            multiple protocols.
        type: int
        required: true
      protocol:
        description:
          - The communication protocol your application secures.
        type: str
        choices:
          - SSH
          - RDP
        required: true
      require:
        description:
          - Target matches only when every selector in this rule matches.
        type: dict
        suboptions:
          tags:
            description:
              - Map of target tag keys to values. Values within a key are OR'd.
            type: dict
          target_attributes:
            description:
              - Hostname selector map. Only the hostname key is supported.
            type: dict
            suboptions:
              hostname:
                description:
                  - The hostname.
                type: list
                elements: str
                required: true
      target_attributes:
        description:
          - 'Deprecated: use include.target_attributes for hostname selectors and rule tags for tag-based
            matching. New or changed maps may contain only hostname. The API accepts unchanged legacy maps on
            update, including non-hostname keys.'
        type: dict
  type:
    description:
      - The kind of application. Use V(self_hosted) for your own site.
      - Required when the object doesn't exist yet.
    type: str
    choices:
      - self_hosted
      - saas
      - ssh
      - vnc
      - app_launcher
      - warp
      - biso
      - bookmark
      - dash_sso
      - infrastructure
      - rdp
      - mcp
      - mcp_portal
      - proxy_endpoint
  match_on:
    description:
      - The options that identify an existing Access application when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - app_launcher_logo_url
      - bg_color
      - custom_deny_message
      - custom_deny_url
      - custom_non_identity_deny_url
      - domain
      - header_bg_color
      - logo_url
      - name
      - read_service_tokens_from_header
      - same_site_cookie_attribute
      - session_duration
      - type
    default:
      - name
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
      - Whether the Access application should exist.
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
  - name: Cloudflare documentation for Access applications
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/access-controls/applications/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Protect the intranet
  talorh.cloudflare.zero_trust_access_application:
    account_id: Example Bank
    name: Intranet
    type: self_hosted
    domain: intranet.example.com
    session_duration: 12h
    policies:
      - id: Operations on managed laptops
    state: present
  register: intranet
- name: Protect a private server that people reach with the Cloudflare One Client
  talorh.cloudflare.zero_trust_access_application:
    account_id: Example Bank
    name: Payments database console
    type: self_hosted
    destinations:
      - type: private
        cidr: 10.20.0.15/32
        port_range: '443'
    policies:
      - id: Operations on managed laptops
    state: present
- name: Sign in to a SaaS application with SAML
  talorh.cloudflare.zero_trust_access_application:
    account_id: Example Bank
    name: Example CRM
    type: saas
    saas_app:
      auth_type: saml
      sp_entity_id: https://crm.example.net/saml/metadata
      consumer_service_url: https://crm.example.net/saml/acs
      name_id_format: email
    policies:
      - id: Operations on managed laptops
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
    allow_authenticate_via_warp:
      description:
        - When set to true, users can authenticate to this application using their WARP session. When set to
          false this application will always require direct IdP authentication. This setting always overrides
          the organization setting for WARP authentication.
      returned: when Cloudflare returns it
      type: bool
    allow_iframe:
      description:
        - Enables loading application content in an iFrame.
      returned: when Cloudflare returns it
      type: bool
    allowed_idps:
      description:
        - The IDs of the identity providers people can use. The default is all of them.
      returned: when Cloudflare returns it
      type: list
      elements: str
    app_launcher_logo_url:
      description:
        - The image URL of the logo shown in the App Launcher header.
      returned: when Cloudflare returns it
      type: str
    app_launcher_visible:
      description:
        - Displays the application in the App Launcher.
      returned: when Cloudflare returns it
      type: bool
    aud:
      description:
        - Audience tag.
      returned: when Cloudflare returns it
      type: str
    auto_redirect_to_identity:
      description:
        - When set to V(true), users skip the identity provider selection step during login. You must specify
          only one identity provider in allowed_idps.
      returned: when Cloudflare returns it
      type: bool
    bg_color:
      description:
        - The background color of the App Launcher page.
      returned: when Cloudflare returns it
      type: str
    cors_headers:
      description:
        - The CORS headers.
      returned: when Cloudflare returns it
      type: dict
      contains:
        allow_all_headers:
          description:
            - Allows all HTTP request headers.
          returned: when Cloudflare returns it
          type: bool
        allow_all_methods:
          description:
            - Allows all HTTP request methods.
          returned: when Cloudflare returns it
          type: bool
        allow_all_origins:
          description:
            - Allows all origins.
          returned: when Cloudflare returns it
          type: bool
        allow_credentials:
          description:
            - When set to V(true), includes credentials (cookies, authorization headers, or TLS client
              certificates) with requests.
          returned: when Cloudflare returns it
          type: bool
        allowed_headers:
          description:
            - Allowed HTTP request headers.
          returned: when Cloudflare returns it
          type: list
          elements: str
        allowed_methods:
          description:
            - Allowed HTTP request methods.
          returned: when Cloudflare returns it
          type: list
          elements: str
        allowed_origins:
          description:
            - Allowed origins.
          returned: when Cloudflare returns it
          type: list
          elements: str
        max_age:
          description:
            - The maximum number of seconds the results of a preflight request can be cached.
          returned: when Cloudflare returns it
          type: float
    custom_deny_message:
      description:
        - The custom error message shown to a user when they are denied access to the application.
      returned: when Cloudflare returns it
      type: str
    custom_deny_url:
      description:
        - The custom URL a user is redirected to when they are denied access to the application when failing
          identity-based rules.
      returned: when Cloudflare returns it
      type: str
    custom_non_identity_deny_url:
      description:
        - The custom URL a user is redirected to when they are denied access to the application when failing
          non-identity rules.
      returned: when Cloudflare returns it
      type: str
    custom_pages:
      description:
        - The custom pages that will be displayed when applicable for this application.
      returned: when Cloudflare returns it
      type: list
      elements: str
    destinations:
      description:
        - List of destinations secured by Access. This supersedes V(self_hosted_domains) to allow for more
          flexibility in defining different types of domains. If V(destinations) are provided, then
          V(self_hosted_domains) will be ignored.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        cidr:
          description:
            - The CIDR range of the destination. Single IPs will be computed as /32.
          returned: when Cloudflare returns it
          type: str
        hostname:
          description:
            - The hostname of the destination. Matches a valid SNI served by an HTTPS origin.
          returned: when Cloudflare returns it
          type: str
        l4_protocol:
          description:
            - The L4 protocol of the destination. When omitted, both UDP and TCP traffic will match.
          returned: when Cloudflare returns it
          type: str
        mcp_server_id:
          description:
            - A MCP server id configured in ai-controls. Access will secure the MCP server if accessed through
              a MCP portal.
          returned: when Cloudflare returns it
          type: str
        overrides:
          description:
            - Rules that override how Access handles requests to this destination. Each rule can make a
              matching path public, bypassing Access authentication. Overrides are supported for public
              destinations and Worker destinations.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            behavior:
              description:
                - 'The behavior to apply to matching requests. Available value: "public".'
              returned: when Cloudflare returns it
              type: str
            path_pattern:
              description:
                - The request path pattern to match. Wildcards (V(*)) are supported, but each path segment may
                  have at most one wildcard. Unlike the V(uri) in public destinations, override path patterns
                  do not implicitly cover subpaths; to do that, use a wildcard.
              returned: when Cloudflare returns it
              type: str
        port_range:
          description:
            - The port range of the destination. Can be a single port or a range of ports. When omitted, all
              ports will match.
          returned: when Cloudflare returns it
          type: str
        type:
          description:
            - The type.
          returned: when Cloudflare returns it
          type: str
        uri:
          description:
            - The URI of the destination. Public destinations' URIs can include a domain and path with
              L(wildcards, https://developers.cloudflare.com/cloudflare-one/policies/access/app-paths/).
          returned: when Cloudflare returns it
          type: str
        vnet_id:
          description:
            - The VNET ID to match the destination. When omitted, all VNETs will match.
          returned: when Cloudflare returns it
          type: str
        worker_id:
          description:
            - The ID of the Cloudflare Worker to protect with Access. Required when type is V(worker) or
              V(preview_worker).
          returned: when Cloudflare returns it
          type: str
    domain:
      description:
        - The address of the application, such as V(intranet.example.com/admin).
      returned: when Cloudflare returns it
      type: str
    enable_binding_cookie:
      description:
        - Enables the binding cookie, which increases security against compromised authorization tokens and
          CSRF attacks.
      returned: when Cloudflare returns it
      type: bool
    footer_links:
      description:
        - The links in the App Launcher footer.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        name:
          description:
            - The hypertext in the footer link.
          returned: when Cloudflare returns it
          type: str
        url:
          description:
            - The hyperlink in the footer link.
          returned: when Cloudflare returns it
          type: str
    header_bg_color:
      description:
        - The background color of the App Launcher header.
      returned: when Cloudflare returns it
      type: str
    http_only_cookie_attribute:
      description:
        - Enables the HttpOnly cookie attribute, which increases security against XSS attacks.
      returned: when Cloudflare returns it
      type: bool
    id:
      description:
        - UUID.
      returned: when Cloudflare returns it
      type: str
    landing_page_design:
      description:
        - The design of the App Launcher landing page shown to users when they log in.
      returned: when Cloudflare returns it
      type: dict
      contains:
        button_color:
          description:
            - The background color of the log in button on the landing page.
          returned: when Cloudflare returns it
          type: str
        button_text_color:
          description:
            - The color of the text in the log in button on the landing page.
          returned: when Cloudflare returns it
          type: str
        image_url:
          description:
            - The URL of the image shown on the landing page.
          returned: when Cloudflare returns it
          type: str
        message:
          description:
            - The message shown on the landing page.
          returned: when Cloudflare returns it
          type: str
        title:
          description:
            - The title shown on the landing page.
          returned: when Cloudflare returns it
          type: str
    logo_url:
      description:
        - The image URL for the logo shown in the App Launcher dashboard.
      returned: when Cloudflare returns it
      type: str
    mfa_config:
      description:
        - Configures multi-factor authentication (MFA) settings for the application. Only valid for
          self_hosted, ssh, vnc, rdp, and infrastructure application types. For infrastructure applications,
          supported authenticators are V(piv_key) and V(ssh_fido2_key); for other application types use
          V(totp), V(biometrics), or V(security_key).
      returned: when Cloudflare returns it
      type: dict
      contains:
        allowed_authenticators:
          description:
            - The authenticators allowed for MFA.
          returned: when Cloudflare returns it
          type: list
          elements: str
        mfa_disabled:
          description:
            - Whether MFA is disabled for this application.
          returned: when Cloudflare returns it
          type: bool
        session_duration:
          description:
            - How often a user will be forced to re-authenticate with MFA.
          returned: when Cloudflare returns it
          type: str
    name:
      description:
        - The name of the application.
      returned: when Cloudflare returns it
      type: str
    oauth_configuration:
      description:
        - Optional configuration for managing an OAuth authorization flow controlled by Access. When set,
          Access will act as the OAuth authorization server for this application. This feature is currently in
          beta.
      returned: when Cloudflare returns it
      type: dict
      contains:
        dynamic_client_registration:
          description:
            - Settings for OAuth dynamic client registration.
          returned: when Cloudflare returns it
          type: dict
          contains:
            allow_any_on_localhost:
              description:
                - Allows any client with redirect URIs on localhost.
              returned: when Cloudflare returns it
              type: bool
            allow_any_on_loopback:
              description:
                - Allows any client with redirect URIs on 127.0.0.1.
              returned: when Cloudflare returns it
              type: bool
            allowed_uris:
              description:
                - The URIs that are allowed as redirect URIs for dynamically registered clients. Must use the
                  V(https) protocol. Paths may end in V(/*) to match all sub-paths.
              returned: when Cloudflare returns it
              type: list
              elements: str
            enabled:
              description:
                - Whether dynamic client registration is enabled.
              returned: when Cloudflare returns it
              type: bool
        enabled:
          description:
            - Whether the OAuth configuration is enabled for this application. When set to V(false), Access
              will not handle OAuth for this application. Defaults to V(true) if omitted.
          returned: when Cloudflare returns it
          type: bool
        grant:
          description:
            - Settings for OAuth grant behavior.
          returned: when Cloudflare returns it
          type: dict
          contains:
            access_token_lifetime:
              description:
                - The lifetime of the access token. Must be in the format V(300ms) or V(2h45m). Valid time
                  units are ns, us (or µs), ms, s, m, h.
              returned: when Cloudflare returns it
              type: str
            session_duration:
              description:
                - The duration of the OAuth session. Must be in the format V(300ms) or V(2h45m). Valid time
                  units are ns, us (or µs), ms, s, m, h.
              returned: when Cloudflare returns it
              type: str
    options_preflight_bypass:
      description:
        - Allows options preflight requests to bypass Access authentication and go directly to the origin.
          Cannot turn on if cors_headers is set.
      returned: when Cloudflare returns it
      type: bool
    path_cookie_attribute:
      description:
        - Enables cookie paths to scope an application's JWT to the application path. If disabled, the JWT
          will scope to the hostname by default.
      returned: when Cloudflare returns it
      type: bool
    policies:
      description:
        - The policies of the application, in the order they are checked. To use a policy from
          V(talorh.cloudflare.zero_trust_access_policy), set only its V(id). The complete list replaces the
          current one.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        connection_rules:
          description:
            - The rules that define how users may connect to the targets secured by your application.
          returned: when Cloudflare returns it
          type: dict
          contains:
            rdp:
              description:
                - The RDP-specific rules that define clipboard behavior for RDP connections.
              returned: when Cloudflare returns it
              type: dict
              contains:
                allowed_clipboard_local_to_remote_formats:
                  description:
                    - Clipboard formats allowed when copying from local machine to remote RDP session.
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
                allowed_clipboard_remote_to_local_formats:
                  description:
                    - Clipboard formats allowed when copying from remote RDP session to local machine.
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
            ssh:
              description:
                - The SSH-specific rules that define how users may connect to the targets secured by your
                  application.
              returned: when Cloudflare returns it
              type: dict
              contains:
                allow_email_alias:
                  description:
                    - Enables using Identity Provider email alias as SSH username.
                  returned: when Cloudflare returns it
                  type: bool
                usernames:
                  description:
                    - Contains the Unix usernames that may be used when connecting over SSH.
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
        decision:
          description:
            - The action Access will take if a user matches this policy. Infrastructure application policies
              can only use the Allow action.
          returned: when Cloudflare returns it
          type: str
        exclude:
          description:
            - Rules evaluated with a NOT logical operator. To match the policy, a user cannot meet any of the
              Exclude rules.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            any_valid_service_token:
              description:
                - An empty object which matches on all service tokens.
              returned: when Cloudflare returns it
              type: dict
            auth_context:
              description:
                - The auth context.
              returned: when Cloudflare returns it
              type: dict
              contains:
                ac_id:
                  description:
                    - The ACID of an Authentication context.
                  returned: when Cloudflare returns it
                  type: str
                id:
                  description:
                    - The ID of an Authentication context.
                  returned: when Cloudflare returns it
                  type: str
                identity_provider_id:
                  description:
                    - The ID of your Azure identity provider.
                  returned: when Cloudflare returns it
                  type: str
            auth_method:
              description:
                - The auth method.
              returned: when Cloudflare returns it
              type: dict
              contains:
                auth_method:
                  description:
                    - The type of authentication method
                      U(https://datatracker.ietf.org/doc/html/rfc8176#section-2).
                  returned: when Cloudflare returns it
                  type: str
            azure_ad:
              description:
                - The azure ad.
              returned: when Cloudflare returns it
              type: dict
              contains:
                id:
                  description:
                    - The ID of an Azure group.
                  returned: when Cloudflare returns it
                  type: str
                identity_provider_id:
                  description:
                    - The ID of your Azure identity provider.
                  returned: when Cloudflare returns it
                  type: str
            certificate:
              description:
                - The certificate.
              returned: when Cloudflare returns it
              type: dict
            common_name:
              description:
                - The common name.
              returned: when Cloudflare returns it
              type: dict
              contains:
                common_name:
                  description:
                    - The common name to match.
                  returned: when Cloudflare returns it
                  type: str
            device_posture:
              description:
                - The device posture.
              returned: when Cloudflare returns it
              type: dict
              contains:
                integration_uid:
                  description:
                    - The ID of a device posture integration.
                  returned: when Cloudflare returns it
                  type: str
            email:
              description:
                - The email.
              returned: when Cloudflare returns it
              type: dict
              contains:
                email:
                  description:
                    - The email of the user.
                  returned: when Cloudflare returns it
                  type: str
            email_domain:
              description:
                - The email domain.
              returned: when Cloudflare returns it
              type: dict
              contains:
                domain:
                  description:
                    - The email domain to match.
                  returned: when Cloudflare returns it
                  type: str
            email_list:
              description:
                - The email list.
              returned: when Cloudflare returns it
              type: dict
              contains:
                id:
                  description:
                    - The ID of a previously created email list.
                  returned: when Cloudflare returns it
                  type: str
            everyone:
              description:
                - An empty object which matches on all users.
              returned: when Cloudflare returns it
              type: dict
            external_evaluation:
              description:
                - The external evaluation.
              returned: when Cloudflare returns it
              type: dict
              contains:
                evaluate_url:
                  description:
                    - The API endpoint containing your business logic.
                  returned: when Cloudflare returns it
                  type: str
                keys_url:
                  description:
                    - The API endpoint containing the key that Access uses to verify that the response came
                      from your API.
                  returned: when Cloudflare returns it
                  type: str
            geo:
              description:
                - The geo.
              returned: when Cloudflare returns it
              type: dict
              contains:
                country_code:
                  description:
                    - The country code that should be matched.
                  returned: when Cloudflare returns it
                  type: str
            github_organization:
              description:
                - The github organization.
              returned: when Cloudflare returns it
              type: dict
              contains:
                identity_provider_id:
                  description:
                    - The ID of your Github identity provider.
                  returned: when Cloudflare returns it
                  type: str
                name:
                  description:
                    - The name of the organization.
                  returned: when Cloudflare returns it
                  type: str
                team:
                  description:
                    - The name of the team.
                  returned: when Cloudflare returns it
                  type: str
            group:
              description:
                - The group.
              returned: when Cloudflare returns it
              type: dict
              contains:
                id:
                  description:
                    - The ID of a previously created Access group.
                  returned: when Cloudflare returns it
                  type: str
            gsuite:
              description:
                - The gsuite.
              returned: when Cloudflare returns it
              type: dict
              contains:
                email:
                  description:
                    - The email of the Google Workspace group.
                  returned: when Cloudflare returns it
                  type: str
                identity_provider_id:
                  description:
                    - The ID of your Google Workspace identity provider.
                  returned: when Cloudflare returns it
                  type: str
            ip:
              description:
                - The IP.
              returned: when Cloudflare returns it
              type: dict
              contains:
                ip:
                  description:
                    - An IPv4 or IPv6 CIDR block.
                  returned: when Cloudflare returns it
                  type: str
            ip_list:
              description:
                - The IP list.
              returned: when Cloudflare returns it
              type: dict
              contains:
                id:
                  description:
                    - The ID of a previously created IP list.
                  returned: when Cloudflare returns it
                  type: str
            linked_app_token:
              description:
                - The linked app token.
              returned: when Cloudflare returns it
              type: dict
              contains:
                app_uid:
                  description:
                    - The ID of an Access OIDC SaaS application.
                  returned: when Cloudflare returns it
                  type: str
            login_method:
              description:
                - The login method.
              returned: when Cloudflare returns it
              type: dict
              contains:
                id:
                  description:
                    - The ID of an identity provider.
                  returned: when Cloudflare returns it
                  type: str
            oidc:
              description:
                - The OIDC.
              returned: when Cloudflare returns it
              type: dict
              contains:
                claim_name:
                  description:
                    - The name of the OIDC claim.
                  returned: when Cloudflare returns it
                  type: str
                claim_value:
                  description:
                    - The OIDC claim value to look for.
                  returned: when Cloudflare returns it
                  type: str
                identity_provider_id:
                  description:
                    - The ID of your OIDC identity provider.
                  returned: when Cloudflare returns it
                  type: str
            okta:
              description:
                - The okta.
              returned: when Cloudflare returns it
              type: dict
              contains:
                identity_provider_id:
                  description:
                    - The ID of your Okta identity provider.
                  returned: when Cloudflare returns it
                  type: str
                name:
                  description:
                    - The name of the Okta group.
                  returned: when Cloudflare returns it
                  type: str
            saml:
              description:
                - The SAML.
              returned: when Cloudflare returns it
              type: dict
              contains:
                attribute_name:
                  description:
                    - The name of the SAML attribute.
                  returned: when Cloudflare returns it
                  type: str
                attribute_value:
                  description:
                    - The SAML attribute value to look for.
                  returned: when Cloudflare returns it
                  type: str
                identity_provider_id:
                  description:
                    - The ID of your SAML identity provider.
                  returned: when Cloudflare returns it
                  type: str
            service_token:
              description:
                - The service token.
              returned: when Cloudflare returns it
              type: dict
              contains:
                token_id:
                  description:
                    - The ID of a Service Token.
                  returned: when Cloudflare returns it
                  type: str
        id:
          description:
            - The ID of a reusable policy.
          returned: when Cloudflare returns it
          type: str
        include:
          description:
            - Rules evaluated with an OR logical operator. A user needs to meet only one of the Include rules.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            any_valid_service_token:
              description:
                - An empty object which matches on all service tokens.
              returned: when Cloudflare returns it
              type: dict
            auth_context:
              description:
                - The auth context.
              returned: when Cloudflare returns it
              type: dict
              contains:
                ac_id:
                  description:
                    - The ACID of an Authentication context.
                  returned: when Cloudflare returns it
                  type: str
                id:
                  description:
                    - The ID of an Authentication context.
                  returned: when Cloudflare returns it
                  type: str
                identity_provider_id:
                  description:
                    - The ID of your Azure identity provider.
                  returned: when Cloudflare returns it
                  type: str
            auth_method:
              description:
                - The auth method.
              returned: when Cloudflare returns it
              type: dict
              contains:
                auth_method:
                  description:
                    - The type of authentication method
                      U(https://datatracker.ietf.org/doc/html/rfc8176#section-2).
                  returned: when Cloudflare returns it
                  type: str
            azure_ad:
              description:
                - The azure ad.
              returned: when Cloudflare returns it
              type: dict
              contains:
                id:
                  description:
                    - The ID of an Azure group.
                  returned: when Cloudflare returns it
                  type: str
                identity_provider_id:
                  description:
                    - The ID of your Azure identity provider.
                  returned: when Cloudflare returns it
                  type: str
            certificate:
              description:
                - The certificate.
              returned: when Cloudflare returns it
              type: dict
            common_name:
              description:
                - The common name.
              returned: when Cloudflare returns it
              type: dict
              contains:
                common_name:
                  description:
                    - The common name to match.
                  returned: when Cloudflare returns it
                  type: str
            device_posture:
              description:
                - The device posture.
              returned: when Cloudflare returns it
              type: dict
              contains:
                integration_uid:
                  description:
                    - The ID of a device posture integration.
                  returned: when Cloudflare returns it
                  type: str
            email:
              description:
                - The email.
              returned: when Cloudflare returns it
              type: dict
              contains:
                email:
                  description:
                    - The email of the user.
                  returned: when Cloudflare returns it
                  type: str
            email_domain:
              description:
                - The email domain.
              returned: when Cloudflare returns it
              type: dict
              contains:
                domain:
                  description:
                    - The email domain to match.
                  returned: when Cloudflare returns it
                  type: str
            email_list:
              description:
                - The email list.
              returned: when Cloudflare returns it
              type: dict
              contains:
                id:
                  description:
                    - The ID of a previously created email list.
                  returned: when Cloudflare returns it
                  type: str
            everyone:
              description:
                - An empty object which matches on all users.
              returned: when Cloudflare returns it
              type: dict
            external_evaluation:
              description:
                - The external evaluation.
              returned: when Cloudflare returns it
              type: dict
              contains:
                evaluate_url:
                  description:
                    - The API endpoint containing your business logic.
                  returned: when Cloudflare returns it
                  type: str
                keys_url:
                  description:
                    - The API endpoint containing the key that Access uses to verify that the response came
                      from your API.
                  returned: when Cloudflare returns it
                  type: str
            geo:
              description:
                - The geo.
              returned: when Cloudflare returns it
              type: dict
              contains:
                country_code:
                  description:
                    - The country code that should be matched.
                  returned: when Cloudflare returns it
                  type: str
            github_organization:
              description:
                - The github organization.
              returned: when Cloudflare returns it
              type: dict
              contains:
                identity_provider_id:
                  description:
                    - The ID of your Github identity provider.
                  returned: when Cloudflare returns it
                  type: str
                name:
                  description:
                    - The name of the organization.
                  returned: when Cloudflare returns it
                  type: str
                team:
                  description:
                    - The name of the team.
                  returned: when Cloudflare returns it
                  type: str
            group:
              description:
                - The group.
              returned: when Cloudflare returns it
              type: dict
              contains:
                id:
                  description:
                    - The ID of a previously created Access group.
                  returned: when Cloudflare returns it
                  type: str
            gsuite:
              description:
                - The gsuite.
              returned: when Cloudflare returns it
              type: dict
              contains:
                email:
                  description:
                    - The email of the Google Workspace group.
                  returned: when Cloudflare returns it
                  type: str
                identity_provider_id:
                  description:
                    - The ID of your Google Workspace identity provider.
                  returned: when Cloudflare returns it
                  type: str
            ip:
              description:
                - The IP.
              returned: when Cloudflare returns it
              type: dict
              contains:
                ip:
                  description:
                    - An IPv4 or IPv6 CIDR block.
                  returned: when Cloudflare returns it
                  type: str
            ip_list:
              description:
                - The IP list.
              returned: when Cloudflare returns it
              type: dict
              contains:
                id:
                  description:
                    - The ID of a previously created IP list.
                  returned: when Cloudflare returns it
                  type: str
            linked_app_token:
              description:
                - The linked app token.
              returned: when Cloudflare returns it
              type: dict
              contains:
                app_uid:
                  description:
                    - The ID of an Access OIDC SaaS application.
                  returned: when Cloudflare returns it
                  type: str
            login_method:
              description:
                - The login method.
              returned: when Cloudflare returns it
              type: dict
              contains:
                id:
                  description:
                    - The ID of an identity provider.
                  returned: when Cloudflare returns it
                  type: str
            oidc:
              description:
                - The OIDC.
              returned: when Cloudflare returns it
              type: dict
              contains:
                claim_name:
                  description:
                    - The name of the OIDC claim.
                  returned: when Cloudflare returns it
                  type: str
                claim_value:
                  description:
                    - The OIDC claim value to look for.
                  returned: when Cloudflare returns it
                  type: str
                identity_provider_id:
                  description:
                    - The ID of your OIDC identity provider.
                  returned: when Cloudflare returns it
                  type: str
            okta:
              description:
                - The okta.
              returned: when Cloudflare returns it
              type: dict
              contains:
                identity_provider_id:
                  description:
                    - The ID of your Okta identity provider.
                  returned: when Cloudflare returns it
                  type: str
                name:
                  description:
                    - The name of the Okta group.
                  returned: when Cloudflare returns it
                  type: str
            saml:
              description:
                - The SAML.
              returned: when Cloudflare returns it
              type: dict
              contains:
                attribute_name:
                  description:
                    - The name of the SAML attribute.
                  returned: when Cloudflare returns it
                  type: str
                attribute_value:
                  description:
                    - The SAML attribute value to look for.
                  returned: when Cloudflare returns it
                  type: str
                identity_provider_id:
                  description:
                    - The ID of your SAML identity provider.
                  returned: when Cloudflare returns it
                  type: str
            service_token:
              description:
                - The service token.
              returned: when Cloudflare returns it
              type: dict
              contains:
                token_id:
                  description:
                    - The ID of a Service Token.
                  returned: when Cloudflare returns it
                  type: str
        mfa_config:
          description:
            - Configures multi-factor authentication (MFA) settings for this policy. For infrastructure
              applications, supported authenticators are V(piv_key) and V(ssh_fido2_key); for other
              application types use V(totp), V(biometrics), or V(security_key).
          returned: when Cloudflare returns it
          type: dict
          contains:
            allowed_authenticators:
              description:
                - The authenticators allowed for MFA.
              returned: when Cloudflare returns it
              type: list
              elements: str
            mfa_disabled:
              description:
                - Whether MFA is disabled for this policy.
              returned: when Cloudflare returns it
              type: bool
            session_duration:
              description:
                - How often a user will be forced to re-authenticate with MFA.
              returned: when Cloudflare returns it
              type: str
        name:
          description:
            - The name of the Access policy.
          returned: when Cloudflare returns it
          type: str
        precedence:
          description:
            - The place of the policy in the order. The default is its place in the list.
          returned: when Cloudflare returns it
          type: int
        require:
          description:
            - Rules evaluated with an AND logical operator. To match the policy, a user must meet all of the
              Require rules.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            any_valid_service_token:
              description:
                - An empty object which matches on all service tokens.
              returned: when Cloudflare returns it
              type: dict
            auth_context:
              description:
                - The auth context.
              returned: when Cloudflare returns it
              type: dict
              contains:
                ac_id:
                  description:
                    - The ACID of an Authentication context.
                  returned: when Cloudflare returns it
                  type: str
                id:
                  description:
                    - The ID of an Authentication context.
                  returned: when Cloudflare returns it
                  type: str
                identity_provider_id:
                  description:
                    - The ID of your Azure identity provider.
                  returned: when Cloudflare returns it
                  type: str
            auth_method:
              description:
                - The auth method.
              returned: when Cloudflare returns it
              type: dict
              contains:
                auth_method:
                  description:
                    - The type of authentication method
                      U(https://datatracker.ietf.org/doc/html/rfc8176#section-2).
                  returned: when Cloudflare returns it
                  type: str
            azure_ad:
              description:
                - The azure ad.
              returned: when Cloudflare returns it
              type: dict
              contains:
                id:
                  description:
                    - The ID of an Azure group.
                  returned: when Cloudflare returns it
                  type: str
                identity_provider_id:
                  description:
                    - The ID of your Azure identity provider.
                  returned: when Cloudflare returns it
                  type: str
            certificate:
              description:
                - The certificate.
              returned: when Cloudflare returns it
              type: dict
            common_name:
              description:
                - The common name.
              returned: when Cloudflare returns it
              type: dict
              contains:
                common_name:
                  description:
                    - The common name to match.
                  returned: when Cloudflare returns it
                  type: str
            device_posture:
              description:
                - The device posture.
              returned: when Cloudflare returns it
              type: dict
              contains:
                integration_uid:
                  description:
                    - The ID of a device posture integration.
                  returned: when Cloudflare returns it
                  type: str
            email:
              description:
                - The email.
              returned: when Cloudflare returns it
              type: dict
              contains:
                email:
                  description:
                    - The email of the user.
                  returned: when Cloudflare returns it
                  type: str
            email_domain:
              description:
                - The email domain.
              returned: when Cloudflare returns it
              type: dict
              contains:
                domain:
                  description:
                    - The email domain to match.
                  returned: when Cloudflare returns it
                  type: str
            email_list:
              description:
                - The email list.
              returned: when Cloudflare returns it
              type: dict
              contains:
                id:
                  description:
                    - The ID of a previously created email list.
                  returned: when Cloudflare returns it
                  type: str
            everyone:
              description:
                - An empty object which matches on all users.
              returned: when Cloudflare returns it
              type: dict
            external_evaluation:
              description:
                - The external evaluation.
              returned: when Cloudflare returns it
              type: dict
              contains:
                evaluate_url:
                  description:
                    - The API endpoint containing your business logic.
                  returned: when Cloudflare returns it
                  type: str
                keys_url:
                  description:
                    - The API endpoint containing the key that Access uses to verify that the response came
                      from your API.
                  returned: when Cloudflare returns it
                  type: str
            geo:
              description:
                - The geo.
              returned: when Cloudflare returns it
              type: dict
              contains:
                country_code:
                  description:
                    - The country code that should be matched.
                  returned: when Cloudflare returns it
                  type: str
            github_organization:
              description:
                - The github organization.
              returned: when Cloudflare returns it
              type: dict
              contains:
                identity_provider_id:
                  description:
                    - The ID of your Github identity provider.
                  returned: when Cloudflare returns it
                  type: str
                name:
                  description:
                    - The name of the organization.
                  returned: when Cloudflare returns it
                  type: str
                team:
                  description:
                    - The name of the team.
                  returned: when Cloudflare returns it
                  type: str
            group:
              description:
                - The group.
              returned: when Cloudflare returns it
              type: dict
              contains:
                id:
                  description:
                    - The ID of a previously created Access group.
                  returned: when Cloudflare returns it
                  type: str
            gsuite:
              description:
                - The gsuite.
              returned: when Cloudflare returns it
              type: dict
              contains:
                email:
                  description:
                    - The email of the Google Workspace group.
                  returned: when Cloudflare returns it
                  type: str
                identity_provider_id:
                  description:
                    - The ID of your Google Workspace identity provider.
                  returned: when Cloudflare returns it
                  type: str
            ip:
              description:
                - The IP.
              returned: when Cloudflare returns it
              type: dict
              contains:
                ip:
                  description:
                    - An IPv4 or IPv6 CIDR block.
                  returned: when Cloudflare returns it
                  type: str
            ip_list:
              description:
                - The IP list.
              returned: when Cloudflare returns it
              type: dict
              contains:
                id:
                  description:
                    - The ID of a previously created IP list.
                  returned: when Cloudflare returns it
                  type: str
            linked_app_token:
              description:
                - The linked app token.
              returned: when Cloudflare returns it
              type: dict
              contains:
                app_uid:
                  description:
                    - The ID of an Access OIDC SaaS application.
                  returned: when Cloudflare returns it
                  type: str
            login_method:
              description:
                - The login method.
              returned: when Cloudflare returns it
              type: dict
              contains:
                id:
                  description:
                    - The ID of an identity provider.
                  returned: when Cloudflare returns it
                  type: str
            oidc:
              description:
                - The OIDC.
              returned: when Cloudflare returns it
              type: dict
              contains:
                claim_name:
                  description:
                    - The name of the OIDC claim.
                  returned: when Cloudflare returns it
                  type: str
                claim_value:
                  description:
                    - The OIDC claim value to look for.
                  returned: when Cloudflare returns it
                  type: str
                identity_provider_id:
                  description:
                    - The ID of your OIDC identity provider.
                  returned: when Cloudflare returns it
                  type: str
            okta:
              description:
                - The okta.
              returned: when Cloudflare returns it
              type: dict
              contains:
                identity_provider_id:
                  description:
                    - The ID of your Okta identity provider.
                  returned: when Cloudflare returns it
                  type: str
                name:
                  description:
                    - The name of the Okta group.
                  returned: when Cloudflare returns it
                  type: str
            saml:
              description:
                - The SAML.
              returned: when Cloudflare returns it
              type: dict
              contains:
                attribute_name:
                  description:
                    - The name of the SAML attribute.
                  returned: when Cloudflare returns it
                  type: str
                attribute_value:
                  description:
                    - The SAML attribute value to look for.
                  returned: when Cloudflare returns it
                  type: str
                identity_provider_id:
                  description:
                    - The ID of your SAML identity provider.
                  returned: when Cloudflare returns it
                  type: str
            service_token:
              description:
                - The service token.
              returned: when Cloudflare returns it
              type: dict
              contains:
                token_id:
                  description:
                    - The ID of a Service Token.
                  returned: when Cloudflare returns it
                  type: str
        session_duration:
          description:
            - 'The amount of time that tokens issued for the application will be valid. Must be in the format
              V(300ms) or V(2h45m). Valid time units are: ns, us (or µs), ms, s, m, h. Takes precedence over
              the application''s V(session_duration). Only for policies created in the application (with
              V(include)), and not supported by infrastructure applications.'
          returned: when Cloudflare returns it
          type: str
    read_service_tokens_from_header:
      description:
        - 'Allows matching Access Service Tokens passed HTTP in a single header with this name. This works as
          an alternative to the (CF-Access-Client-Id, CF-Access-Client-Secret) pair of headers. The header
          value will be interpreted as a json object similar to: { "cf-access-client-id":
          "88bf3b6d86161464f6509f7219099e57.access.example.com", "cf-access-client-secret":
          "bdd31cbc4dec990953e39163fbbb194c93313ca9f0a6e420346af9d326b1d2a5" }.'
      returned: when Cloudflare returns it
      type: str
    saas_app:
      description:
        - The saas app.
      returned: when Cloudflare returns it
      type: dict
      contains:
        access_token_lifetime:
          description:
            - The lifetime of the OIDC Access Token after creation. Valid units are m,h. Must be greater than
              or equal to 1m and less than or equal to 24h.
          returned: when Cloudflare returns it
          type: str
        allow_pkce_without_client_secret:
          description:
            - If client secret should be required on the token endpoint when authorization_code_with_pkce
              grant is used.
          returned: when Cloudflare returns it
          type: bool
        app_launcher_url:
          description:
            - The URL where this applications tile redirects users.
          returned: when Cloudflare returns it
          type: str
        auth_type:
          description:
            - Optional identifier indicating the authentication protocol used for the saas app. Required for
              OIDC. Default if unset is "saml".
          returned: when Cloudflare returns it
          type: str
        client_id:
          description:
            - The application client id.
          returned: when Cloudflare returns it
          type: str
        client_secret:
          description:
            - The application client secret, only returned on POST request.
          returned: when Cloudflare returns it
          type: str
        consumer_service_url:
          description:
            - The service provider's endpoint that is responsible for receiving and parsing a SAML assertion.
          returned: when Cloudflare returns it
          type: str
        custom_attributes:
          description:
            - The custom attributes.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            friendly_name:
              description:
                - The SAML FriendlyName of the attribute.
              returned: when Cloudflare returns it
              type: str
            name:
              description:
                - The name of the attribute.
              returned: when Cloudflare returns it
              type: str
            name_format:
              description:
                - A globally unique name for an identity or service provider.
              returned: when Cloudflare returns it
              type: str
            required:
              description:
                - If the attribute is required when building a SAML assertion.
              returned: when Cloudflare returns it
              type: bool
            source:
              description:
                - The source.
              returned: when Cloudflare returns it
              type: dict
              contains:
                name:
                  description:
                    - The name of the IdP attribute.
                  returned: when Cloudflare returns it
                  type: str
                name_by_idp:
                  description:
                    - A mapping from IdP ID to attribute name.
                  returned: when Cloudflare returns it
                  type: list
                  elements: dict
                  contains:
                    idp_id:
                      description:
                        - The UID of the IdP.
                      returned: when Cloudflare returns it
                      type: str
                    source_name:
                      description:
                        - The name of the IdP provided attribute.
                      returned: when Cloudflare returns it
                      type: str
        custom_claims:
          description:
            - The custom claims.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            name:
              description:
                - The name of the claim.
              returned: when Cloudflare returns it
              type: str
            required:
              description:
                - If the claim is required when building an OIDC token.
              returned: when Cloudflare returns it
              type: bool
            scope:
              description:
                - The scope of the claim.
              returned: when Cloudflare returns it
              type: str
            source:
              description:
                - The source.
              returned: when Cloudflare returns it
              type: dict
              contains:
                name:
                  description:
                    - The name of the IdP claim.
                  returned: when Cloudflare returns it
                  type: str
                name_by_idp:
                  description:
                    - A mapping from IdP ID to claim name.
                  returned: when Cloudflare returns it
                  type: dict
        default_relay_state:
          description:
            - The URL that the user will be redirected to after a successful login for IDP initiated logins.
          returned: when Cloudflare returns it
          type: str
        grant_types:
          description:
            - The OIDC flows supported by this application.
          returned: when Cloudflare returns it
          type: list
          elements: str
        group_filter_regex:
          description:
            - A regex to filter Cloudflare groups returned in ID token and userinfo endpoint.
          returned: when Cloudflare returns it
          type: str
        hybrid_and_implicit_options:
          description:
            - The hybrid and implicit options.
          returned: when Cloudflare returns it
          type: dict
          contains:
            return_access_token_from_authorization_endpoint:
              description:
                - If an Access Token should be returned from the OIDC Authorization endpoint.
              returned: when Cloudflare returns it
              type: bool
            return_id_token_from_authorization_endpoint:
              description:
                - If an ID Token should be returned from the OIDC Authorization endpoint.
              returned: when Cloudflare returns it
              type: bool
        idp_entity_id:
          description:
            - The unique identifier for your SaaS application.
          returned: when Cloudflare returns it
          type: str
        name_id_format:
          description:
            - The format of the name identifier sent to the SaaS application.
          returned: when Cloudflare returns it
          type: str
        name_id_transform_jsonata:
          description:
            - A L(JSONata, https://jsonata.org/) expression that transforms an application's user identities
              into a NameID value for its SAML assertion. This expression should evaluate to a singular
              string. The output of this expression can override the V(name_id_format) setting.
          returned: when Cloudflare returns it
          type: str
        public_key:
          description:
            - The Access public certificate that will be used to verify your identity.
          returned: when Cloudflare returns it
          type: str
        redirect_uris:
          description:
            - The permitted URL's for Cloudflare to return Authorization codes and Access/ID tokens.
          returned: when Cloudflare returns it
          type: list
          elements: str
        refresh_token_options:
          description:
            - The refresh token options.
          returned: when Cloudflare returns it
          type: dict
          contains:
            lifetime:
              description:
                - How long a refresh token will be valid for after creation. Valid units are m,h,d. Must be
                  longer than 1m.
              returned: when Cloudflare returns it
              type: str
        saml_attribute_transform_jsonata:
          description:
            - A [JSONata] (https://jsonata.org/) expression that transforms an application's user identities
              into attribute assertions in the SAML response. The expression can transform id, email, name,
              and groups values. It can also transform fields listed in the saml_attributes or oidc_fields of
              the identity provider used to authenticate. The output of this expression must be a JSON object.
          returned: when Cloudflare returns it
          type: str
        scopes:
          description:
            - Define the user information shared with access, "offline_access" scope will be automatically
              enabled if refresh tokens are enabled.
          returned: when Cloudflare returns it
          type: list
          elements: str
        sp_entity_id:
          description:
            - A globally unique name for an identity or service provider.
          returned: when Cloudflare returns it
          type: str
        sso_endpoint:
          description:
            - The endpoint where your SaaS application will send login requests.
          returned: when Cloudflare returns it
          type: str
    same_site_cookie_attribute:
      description:
        - Sets the SameSite cookie setting, which provides increased security against CSRF attacks.
      returned: when Cloudflare returns it
      type: str
    scim_config:
      description:
        - Configuration for provisioning to this application via SCIM. This is currently in closed beta.
      returned: when Cloudflare returns it
      type: dict
      contains:
        authentication:
          description:
            - Attributes for configuring HTTP Basic authentication scheme for SCIM provisioning to an
              application.
          returned: when Cloudflare returns it
          type: dict
          contains:
            authorization_url:
              description:
                - URL used to generate the auth code used during token generation.
              returned: when Cloudflare returns it
              type: str
            client_id:
              description:
                - Client ID used to authenticate when generating a token for authenticating with the remote
                  SCIM service.
              returned: when Cloudflare returns it
              type: str
            client_secret:
              description:
                - Secret used to authenticate when generating a token for authenticating with the remove SCIM
                  service.
              returned: when Cloudflare returns it
              type: str
            password:
              description:
                - Password used to authenticate with the remote SCIM service.
              returned: when Cloudflare returns it
              type: str
            scheme:
              description:
                - The authentication scheme to use when making SCIM requests to this application.
              returned: when Cloudflare returns it
              type: str
            scopes:
              description:
                - The authorization scopes to request when generating the token used to authenticate with the
                  remove SCIM service.
              returned: when Cloudflare returns it
              type: list
              elements: str
            token:
              description:
                - Token used to authenticate with the remote SCIM service.
              returned: when Cloudflare returns it
              type: str
            token_url:
              description:
                - URL used to generate the token used to authenticate with the remote SCIM service.
              returned: when Cloudflare returns it
              type: str
            user:
              description:
                - User name used to authenticate with the remote SCIM service.
              returned: when Cloudflare returns it
              type: str
        deactivate_on_delete:
          description:
            - 'If false, propagates DELETE requests to the target application for SCIM resources. If true,
              sets ''active'' to false on the SCIM resource. Note: Some targets do not support DELETE
              operations.'
          returned: when Cloudflare returns it
          type: bool
        enabled:
          description:
            - Whether SCIM provisioning is turned on for this application.
          returned: when Cloudflare returns it
          type: bool
        idp_uid:
          description:
            - The UID of the IdP to use as the source for SCIM resources to provision to this application.
          returned: when Cloudflare returns it
          type: str
        mappings:
          description:
            - A list of mappings to apply to SCIM resources before provisioning them in this application.
              These can transform or filter the resources to be provisioned.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            enabled:
              description:
                - Whether or not this mapping is enabled.
              returned: when Cloudflare returns it
              type: bool
            filter:
              description:
                - A L(SCIM filter expression, https://datatracker.ietf.org/doc/html/rfc7644#section-3.4.2.2)
                  that matches resources that should be provisioned to this application.
              returned: when Cloudflare returns it
              type: str
            operations:
              description:
                - Whether or not this mapping applies to creates, updates, or deletes.
              returned: when Cloudflare returns it
              type: dict
              contains:
                create:
                  description:
                    - Whether or not this mapping applies to create (POST) operations.
                  returned: when Cloudflare returns it
                  type: bool
                delete:
                  description:
                    - Whether or not this mapping applies to DELETE operations.
                  returned: when Cloudflare returns it
                  type: bool
                update:
                  description:
                    - Whether or not this mapping applies to update (PATCH/PUT) operations.
                  returned: when Cloudflare returns it
                  type: bool
            schema:
              description:
                - Which SCIM resource type this mapping applies to.
              returned: when Cloudflare returns it
              type: str
            strictness:
              description:
                - The level of adherence to outbound resource schemas when provisioning to this mapping.
                  'Strict' removes unknown values, while 'passthrough' passes unknown values to the target.
              returned: when Cloudflare returns it
              type: str
            transform_jsonata:
              description:
                - A L(JSONata, https://jsonata.org/) expression that transforms the resource before
                  provisioning it in the application.
              returned: when Cloudflare returns it
              type: str
        remote_uri:
          description:
            - The base URI for the application's SCIM-compatible API.
          returned: when Cloudflare returns it
          type: str
    self_hosted_domains:
      description:
        - List of public domains that Access will secure. This field is deprecated in favor of V(destinations)
          and will be supported until November 21, 2025. If V(destinations) are provided, then
          V(self_hosted_domains) will be ignored.
      returned: when Cloudflare returns it
      type: list
      elements: str
    service_auth_401_redirect:
      description:
        - Returns a 401 status code when the request is blocked by a Service Auth policy.
      returned: when Cloudflare returns it
      type: bool
    session_duration:
      description:
        - How long a sign-in lasts, such as V(24h).
      returned: when Cloudflare returns it
      type: str
    skip_app_launcher_login_page:
      description:
        - Determines when to skip the App Launcher landing page.
      returned: when Cloudflare returns it
      type: bool
    skip_interstitial:
      description:
        - Enables automatic authentication through cloudflared.
      returned: when Cloudflare returns it
      type: bool
    tags:
      description:
        - The tags of the application. Create them with V(talorh.cloudflare.zero_trust_access_tag) first.
      returned: when Cloudflare returns it
      type: list
      elements: str
    target_criteria:
      description:
        - Defines targets covered by the application. Use either the legacy top-level target_attributes format
          or the rule format, but not both. The rule format requires include; require and exclude are
          optional. Each rule must contain a non-empty target_attributes or tags selector. Hostname selectors
          accept 1-5000 non-empty strings. Tag maps accept 1-50 non-empty keys, each with 1-50 non-empty
          values.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        exclude:
          description:
            - Target is excluded when any selector in this rule matches.
          returned: when Cloudflare returns it
          type: dict
          contains:
            tags:
              description:
                - Map of target tag keys to values. Values within a key are OR'd.
              returned: when Cloudflare returns it
              type: dict
            target_attributes:
              description:
                - Hostname selector map. Only the hostname key is supported.
              returned: when Cloudflare returns it
              type: dict
              contains:
                hostname:
                  description:
                    - The hostname.
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
        include:
          description:
            - Target matches when any selector in this rule matches.
          returned: when Cloudflare returns it
          type: dict
          contains:
            tags:
              description:
                - Map of target tag keys to values. Values within a key are OR'd.
              returned: when Cloudflare returns it
              type: dict
            target_attributes:
              description:
                - Hostname selector map. Only the hostname key is supported.
              returned: when Cloudflare returns it
              type: dict
              contains:
                hostname:
                  description:
                    - The hostname.
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
        port:
          description:
            - The port that the targets use for the chosen communication protocol. A port cannot be assigned
              to multiple protocols.
          returned: when Cloudflare returns it
          type: int
        protocol:
          description:
            - The communication protocol your application secures.
          returned: when Cloudflare returns it
          type: str
        require:
          description:
            - Target matches only when every selector in this rule matches.
          returned: when Cloudflare returns it
          type: dict
          contains:
            tags:
              description:
                - Map of target tag keys to values. Values within a key are OR'd.
              returned: when Cloudflare returns it
              type: dict
            target_attributes:
              description:
                - Hostname selector map. Only the hostname key is supported.
              returned: when Cloudflare returns it
              type: dict
              contains:
                hostname:
                  description:
                    - The hostname.
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
        target_attributes:
          description:
            - 'Deprecated: use include.target_attributes for hostname selectors and rule tags for tag-based
              matching. New or changed maps may contain only hostname. The API accepts unchanged legacy maps
              on update, including non-hostname keys.'
          returned: when Cloudflare returns it
          type: dict
    type:
      description:
        - The kind of application. Use V(self_hosted) for your own site.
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

from ansible_collections.talorh.cloudflare.plugins.module_utils.access import Application
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
)

DEFINITION = {
    "name": "zero_trust_access_application",
    "fields": {
        "allow_authenticate_via_warp": {},
        "allow_iframe": {},
        "allowed_idps": {"unordered": True, "ref": "identity_provider"},
        "app_launcher_logo_url": {},
        "app_launcher_visible": {},
        "auto_redirect_to_identity": {},
        "bg_color": {},
        "cors_headers": {
            "fields": {
                "allow_all_headers": {},
                "allow_all_methods": {},
                "allow_all_origins": {},
                "allow_credentials": {},
                "allowed_headers": {"unordered": True},
                "allowed_methods": {"unordered": True, "nocase": True},
                "allowed_origins": {"unordered": True},
                "max_age": {},
            }
        },
        "custom_deny_message": {},
        "custom_deny_url": {},
        "custom_non_identity_deny_url": {},
        "custom_pages": {"unordered": True, "ref": "access_custom_page"},
        "destinations": {
            "unordered": True,
            "fields": {
                "cidr": {},
                "hostname": {},
                "l4_protocol": {"nocase": True},
                "mcp_server_id": {},
                "overrides": {"fields": {"behavior": {"nocase": True}, "path_pattern": {}}},
                "port_range": {},
                "type": {"nocase": True, "default": "public"},
                "uri": {},
                "vnet_id": {"ref": "virtual_network"},
                "worker_id": {},
            },
        },
        "domain": {},
        "enable_binding_cookie": {},
        "footer_links": {"fields": {"name": {}, "url": {}}},
        "header_bg_color": {},
        "http_only_cookie_attribute": {},
        "landing_page_design": {
            "fields": {"button_color": {}, "button_text_color": {}, "image_url": {}, "message": {}, "title": {}}
        },
        "logo_url": {},
        "mfa_config": {
            "fields": {
                "allowed_authenticators": {"unordered": True, "nocase": True},
                "mfa_disabled": {},
                "session_duration": {"duration": True},
            }
        },
        "name": {},
        "oauth_configuration": {
            "fields": {
                "dynamic_client_registration": {
                    "fields": {
                        "allow_any_on_localhost": {},
                        "allow_any_on_loopback": {},
                        "allowed_uris": {},
                        "enabled": {},
                    }
                },
                "enabled": {},
                "grant": {
                    "fields": {"access_token_lifetime": {"duration": True}, "session_duration": {"duration": True}}
                },
            }
        },
        "options_preflight_bypass": {},
        "path_cookie_attribute": {},
        "policies": {
            "unordered": True,
            "fields": {
                "connection_rules": {
                    "fields": {
                        "rdp": {
                            "fields": {
                                "allowed_clipboard_local_to_remote_formats": {"nocase": True},
                                "allowed_clipboard_remote_to_local_formats": {"nocase": True},
                            }
                        },
                        "ssh": {"fields": {"allow_email_alias": {}, "usernames": {}}},
                    }
                },
                "decision": {"nocase": True},
                "exclude": {
                    "unordered": True,
                    "fields": {
                        "any_valid_service_token": {},
                        "auth_context": {
                            "fields": {"ac_id": {}, "id": {}, "identity_provider_id": {"ref": "identity_provider"}}
                        },
                        "auth_method": {"fields": {"auth_method": {}}},
                        "azure_ad": {
                            "wire": "azureAD",
                            "fields": {"id": {}, "identity_provider_id": {"ref": "identity_provider"}},
                        },
                        "certificate": {},
                        "common_name": {"fields": {"common_name": {}}},
                        "device_posture": {"fields": {"integration_uid": {"ref": "posture_rule"}}},
                        "email": {"fields": {"email": {}}},
                        "email_domain": {"fields": {"domain": {}}},
                        "email_list": {"fields": {"id": {"ref": "gateway_list"}}},
                        "everyone": {},
                        "external_evaluation": {"fields": {"evaluate_url": {}, "keys_url": {}}},
                        "geo": {"fields": {"country_code": {}}},
                        "github_organization": {
                            "wire": "github-organization",
                            "fields": {"identity_provider_id": {"ref": "identity_provider"}, "name": {}, "team": {}},
                        },
                        "group": {"fields": {"id": {"ref": "access_group"}}},
                        "gsuite": {"fields": {"email": {}, "identity_provider_id": {"ref": "identity_provider"}}},
                        "ip": {"fields": {"ip": {}}},
                        "ip_list": {"fields": {"id": {"ref": "gateway_list"}}},
                        "linked_app_token": {"fields": {"app_uid": {"ref": "access_application"}}},
                        "login_method": {"fields": {"id": {"ref": "identity_provider"}}},
                        "oidc": {
                            "fields": {
                                "claim_name": {},
                                "claim_value": {},
                                "identity_provider_id": {"ref": "identity_provider"},
                            }
                        },
                        "okta": {"fields": {"identity_provider_id": {"ref": "identity_provider"}, "name": {}}},
                        "saml": {
                            "fields": {
                                "attribute_name": {},
                                "attribute_value": {},
                                "identity_provider_id": {"ref": "identity_provider"},
                            }
                        },
                        "service_token": {"fields": {"token_id": {"ref": "service_token"}}},
                    },
                },
                "id": {"ref": "access_policy"},
                "include": {
                    "unordered": True,
                    "fields": {
                        "any_valid_service_token": {},
                        "auth_context": {
                            "fields": {"ac_id": {}, "id": {}, "identity_provider_id": {"ref": "identity_provider"}}
                        },
                        "auth_method": {"fields": {"auth_method": {}}},
                        "azure_ad": {
                            "wire": "azureAD",
                            "fields": {"id": {}, "identity_provider_id": {"ref": "identity_provider"}},
                        },
                        "certificate": {},
                        "common_name": {"fields": {"common_name": {}}},
                        "device_posture": {"fields": {"integration_uid": {"ref": "posture_rule"}}},
                        "email": {"fields": {"email": {}}},
                        "email_domain": {"fields": {"domain": {}}},
                        "email_list": {"fields": {"id": {"ref": "gateway_list"}}},
                        "everyone": {},
                        "external_evaluation": {"fields": {"evaluate_url": {}, "keys_url": {}}},
                        "geo": {"fields": {"country_code": {}}},
                        "github_organization": {
                            "wire": "github-organization",
                            "fields": {"identity_provider_id": {"ref": "identity_provider"}, "name": {}, "team": {}},
                        },
                        "group": {"fields": {"id": {"ref": "access_group"}}},
                        "gsuite": {"fields": {"email": {}, "identity_provider_id": {"ref": "identity_provider"}}},
                        "ip": {"fields": {"ip": {}}},
                        "ip_list": {"fields": {"id": {"ref": "gateway_list"}}},
                        "linked_app_token": {"fields": {"app_uid": {"ref": "access_application"}}},
                        "login_method": {"fields": {"id": {"ref": "identity_provider"}}},
                        "oidc": {
                            "fields": {
                                "claim_name": {},
                                "claim_value": {},
                                "identity_provider_id": {"ref": "identity_provider"},
                            }
                        },
                        "okta": {"fields": {"identity_provider_id": {"ref": "identity_provider"}, "name": {}}},
                        "saml": {
                            "fields": {
                                "attribute_name": {},
                                "attribute_value": {},
                                "identity_provider_id": {"ref": "identity_provider"},
                            }
                        },
                        "service_token": {"fields": {"token_id": {"ref": "service_token"}}},
                    },
                },
                "mfa_config": {
                    "fields": {
                        "allowed_authenticators": {"unordered": True, "nocase": True},
                        "mfa_disabled": {},
                        "session_duration": {"duration": True},
                    }
                },
                "name": {},
                "precedence": {"kept": True},
                "require": {
                    "unordered": True,
                    "fields": {
                        "any_valid_service_token": {},
                        "auth_context": {
                            "fields": {"ac_id": {}, "id": {}, "identity_provider_id": {"ref": "identity_provider"}}
                        },
                        "auth_method": {"fields": {"auth_method": {}}},
                        "azure_ad": {
                            "wire": "azureAD",
                            "fields": {"id": {}, "identity_provider_id": {"ref": "identity_provider"}},
                        },
                        "certificate": {},
                        "common_name": {"fields": {"common_name": {}}},
                        "device_posture": {"fields": {"integration_uid": {"ref": "posture_rule"}}},
                        "email": {"fields": {"email": {}}},
                        "email_domain": {"fields": {"domain": {}}},
                        "email_list": {"fields": {"id": {"ref": "gateway_list"}}},
                        "everyone": {},
                        "external_evaluation": {"fields": {"evaluate_url": {}, "keys_url": {}}},
                        "geo": {"fields": {"country_code": {}}},
                        "github_organization": {
                            "wire": "github-organization",
                            "fields": {"identity_provider_id": {"ref": "identity_provider"}, "name": {}, "team": {}},
                        },
                        "group": {"fields": {"id": {"ref": "access_group"}}},
                        "gsuite": {"fields": {"email": {}, "identity_provider_id": {"ref": "identity_provider"}}},
                        "ip": {"fields": {"ip": {}}},
                        "ip_list": {"fields": {"id": {"ref": "gateway_list"}}},
                        "linked_app_token": {"fields": {"app_uid": {"ref": "access_application"}}},
                        "login_method": {"fields": {"id": {"ref": "identity_provider"}}},
                        "oidc": {
                            "fields": {
                                "claim_name": {},
                                "claim_value": {},
                                "identity_provider_id": {"ref": "identity_provider"},
                            }
                        },
                        "okta": {"fields": {"identity_provider_id": {"ref": "identity_provider"}, "name": {}}},
                        "saml": {
                            "fields": {
                                "attribute_name": {},
                                "attribute_value": {},
                                "identity_provider_id": {"ref": "identity_provider"},
                            }
                        },
                        "service_token": {"fields": {"token_id": {"ref": "service_token"}}},
                    },
                },
                "session_duration": {"duration": True},
            },
        },
        "read_service_tokens_from_header": {},
        "saas_app": {
            "fields": {
                "access_token_lifetime": {"duration": True},
                "allow_pkce_without_client_secret": {},
                "app_launcher_url": {},
                "auth_type": {"nocase": True},
                "consumer_service_url": {},
                "custom_attributes": {
                    "fields": {
                        "friendly_name": {},
                        "name": {},
                        "name_format": {"nocase": True},
                        "required": {},
                        "source": {
                            "fields": {
                                "name": {},
                                "name_by_idp": {"fields": {"idp_id": {"ref": "identity_provider"}, "source_name": {}}},
                            }
                        },
                    }
                },
                "custom_claims": {
                    "fields": {
                        "name": {},
                        "required": {},
                        "scope": {"nocase": True},
                        "source": {"fields": {"name": {}, "name_by_idp": {"map": True}}},
                    }
                },
                "default_relay_state": {},
                "grant_types": {"unordered": True, "nocase": True},
                "group_filter_regex": {},
                "hybrid_and_implicit_options": {
                    "fields": {
                        "return_access_token_from_authorization_endpoint": {},
                        "return_id_token_from_authorization_endpoint": {},
                    }
                },
                "idp_entity_id": {},
                "name_id_format": {"nocase": True},
                "name_id_transform_jsonata": {},
                "redirect_uris": {"unordered": True},
                "refresh_token_options": {"fields": {"lifetime": {"duration": True}}},
                "saml_attribute_transform_jsonata": {},
                "scopes": {"unordered": True, "nocase": True},
                "sp_entity_id": {},
                "sso_endpoint": {},
            }
        },
        "same_site_cookie_attribute": {},
        "scim_config": {
            "fields": {
                "authentication": {
                    "fields": {
                        "authorization_url": {},
                        "client_id": {},
                        "client_secret": {"secret": True},
                        "password": {"secret": True},
                        "scheme": {"nocase": True},
                        "scopes": {},
                        "token": {"secret": True},
                        "token_url": {},
                        "user": {},
                    }
                },
                "deactivate_on_delete": {},
                "enabled": {},
                "idp_uid": {"ref": "identity_provider"},
                "mappings": {
                    "fields": {
                        "enabled": {},
                        "filter": {},
                        "operations": {"fields": {"create": {}, "delete": {}, "update": {}}},
                        "schema": {},
                        "strictness": {"nocase": True},
                        "transform_jsonata": {},
                    }
                },
                "remote_uri": {},
            }
        },
        "self_hosted_domains": {"unordered": True},
        "service_auth_401_redirect": {},
        "session_duration": {"duration": True},
        "skip_app_launcher_login_page": {},
        "skip_interstitial": {},
        "tags": {"unordered": True},
        "target_criteria": {
            "fields": {
                "exclude": {"fields": {"tags": {"map": True}, "target_attributes": {"fields": {"hostname": {}}}}},
                "include": {"fields": {"tags": {"map": True}, "target_attributes": {"fields": {"hostname": {}}}}},
                "port": {},
                "protocol": {"nocase": True},
                "require": {"fields": {"tags": {"map": True}, "target_attributes": {"fields": {"hostname": {}}}}},
                "target_attributes": {"map": True},
            }
        },
        "type": {"nocase": True},
    },
    "create": ["POST", "/{scope}/access/apps"],
    "read": ["GET", "/{scope}/access/apps/{id}"],
    "update": ["PUT", "/{scope}/access/apps/{id}"],
    "delete": ["DELETE", "/{scope}/access/apps/{id}"],
    "list": "/{scope}/access/apps",
    "match": ["name"],
    "required": ["type"],
    "targets": {
        "access_application": {
            "label": "Access application",
            "list": "/{scope}/access/apps",
            "name": "name",
            "id": "id",
        },
        "access_custom_page": {
            "label": "Access page",
            "list": "/accounts/{account_id}/access/custom_pages",
            "name": "name",
            "id": "uid",
        },
        "access_group": {"label": "Access group", "list": "/{scope}/access/groups", "name": "name", "id": "id"},
        "access_policy": {
            "label": "Access policy",
            "list": "/accounts/{account_id}/access/policies",
            "name": "name",
            "id": "id",
        },
        "gateway_list": {"label": "list", "list": "/accounts/{account_id}/gateway/lists", "name": "name", "id": "id"},
        "identity_provider": {
            "label": "identity provider",
            "list": "/{scope}/access/identity_providers",
            "name": "name",
            "id": "id",
        },
        "posture_rule": {
            "label": "posture check",
            "list": "/accounts/{account_id}/devices/posture",
            "name": "name",
            "id": "id",
        },
        "service_token": {
            "label": "service token",
            "list": "/{scope}/access/service_tokens",
            "name": "name",
            "id": "id",
        },
        "virtual_network": {
            "label": "virtual network",
            "list": "/accounts/{account_id}/teamnet/virtual_networks",
            "name": "name",
            "id": "id",
            "list_query": {"is_deleted": False},
            "dead": {"deleted_at": ["*"]},
        },
    },
}

ARGUMENT_SPEC = {
    "account_id": dict(type="str"),
    "zone_id": dict(type="str"),
    "id": dict(type="str"),
    "allow_authenticate_via_warp": dict(type="bool"),
    "allow_iframe": dict(type="bool"),
    "allowed_idps": dict(type="list", elements="str"),
    "app_launcher_logo_url": dict(type="str"),
    "app_launcher_visible": dict(type="bool"),
    "auto_redirect_to_identity": dict(type="bool"),
    "bg_color": dict(type="str"),
    "cors_headers": dict(
        type="dict",
        options={
            "allow_all_headers": dict(type="bool"),
            "allow_all_methods": dict(type="bool"),
            "allow_all_origins": dict(type="bool"),
            "allow_credentials": dict(type="bool"),
            "allowed_headers": dict(type="list", elements="str"),
            "allowed_methods": dict(
                type="list",
                elements="str",
                choices=["GET", "POST", "HEAD", "PUT", "DELETE", "CONNECT", "OPTIONS", "TRACE", "PATCH"],
            ),
            "allowed_origins": dict(type="list", elements="str"),
            "max_age": dict(type="float"),
        },
    ),
    "custom_deny_message": dict(type="str"),
    "custom_deny_url": dict(type="str"),
    "custom_non_identity_deny_url": dict(type="str"),
    "custom_pages": dict(type="list", elements="str"),
    "destinations": dict(
        type="list",
        elements="dict",
        options={
            "cidr": dict(type="str"),
            "hostname": dict(type="str"),
            "l4_protocol": dict(type="str", choices=["tcp", "udp"]),
            "mcp_server_id": dict(type="str"),
            "overrides": dict(
                type="list",
                elements="dict",
                options={
                    "behavior": dict(type="str", choices=["public"], required=True),
                    "path_pattern": dict(type="str", required=True),
                },
            ),
            "port_range": dict(type="str"),
            "type": dict(
                type="str",
                choices=[
                    "public",
                    "private",
                    "via_mcp_server_portal",
                    "worker",
                    "preview_worker",
                    "all_workers",
                    "all_preview_workers",
                ],
            ),
            "uri": dict(type="str"),
            "vnet_id": dict(type="str"),
            "worker_id": dict(type="str"),
        },
    ),
    "domain": dict(type="str"),
    "enable_binding_cookie": dict(type="bool"),
    "footer_links": dict(
        type="list",
        elements="dict",
        options={
            "name": dict(type="str", required=True),
            "url": dict(type="str", required=True),
        },
    ),
    "header_bg_color": dict(type="str"),
    "http_only_cookie_attribute": dict(type="bool"),
    "landing_page_design": dict(
        type="dict",
        options={
            "button_color": dict(type="str"),
            "button_text_color": dict(type="str"),
            "image_url": dict(type="str"),
            "message": dict(type="str"),
            "title": dict(type="str"),
        },
    ),
    "logo_url": dict(type="str"),
    "mfa_config": dict(
        type="dict",
        options={
            "allowed_authenticators": dict(
                type="list", elements="str", choices=["totp", "biometrics", "security_key", "piv_key", "ssh_fido2_key"]
            ),
            "mfa_disabled": dict(type="bool"),
            "session_duration": dict(type="str"),
        },
    ),
    "name": dict(type="str"),
    "oauth_configuration": dict(
        type="dict",
        options={
            "dynamic_client_registration": dict(
                type="dict",
                options={
                    "allow_any_on_localhost": dict(type="bool"),
                    "allow_any_on_loopback": dict(type="bool"),
                    "allowed_uris": dict(type="list", elements="str"),
                    "enabled": dict(type="bool"),
                },
            ),
            "enabled": dict(type="bool"),
            "grant": dict(
                type="dict",
                options={
                    "access_token_lifetime": dict(type="str", no_log=False),
                    "session_duration": dict(type="str"),
                },
            ),
        },
    ),
    "options_preflight_bypass": dict(type="bool"),
    "path_cookie_attribute": dict(type="bool"),
    "policies": dict(
        type="list",
        elements="dict",
        options={
            "connection_rules": dict(
                type="dict",
                options={
                    "rdp": dict(
                        type="dict",
                        options={
                            "allowed_clipboard_local_to_remote_formats": dict(
                                type="list", elements="str", choices=["text", "file"]
                            ),
                            "allowed_clipboard_remote_to_local_formats": dict(
                                type="list", elements="str", choices=["text", "file"]
                            ),
                        },
                    ),
                    "ssh": dict(
                        type="dict",
                        options={
                            "allow_email_alias": dict(type="bool"),
                            "usernames": dict(type="list", elements="str", required=True),
                        },
                    ),
                },
            ),
            "decision": dict(type="str", choices=["allow", "deny", "non_identity", "bypass"]),
            "exclude": dict(
                type="list",
                elements="dict",
                options={
                    "any_valid_service_token": dict(type="dict", no_log=False),
                    "auth_context": dict(
                        type="dict",
                        options={
                            "ac_id": dict(type="str", required=True),
                            "id": dict(type="str", required=True),
                            "identity_provider_id": dict(type="str", required=True),
                        },
                    ),
                    "auth_method": dict(
                        type="dict",
                        options={
                            "auth_method": dict(type="str", required=True),
                        },
                    ),
                    "azure_ad": dict(
                        type="dict",
                        options={
                            "id": dict(type="str", required=True),
                            "identity_provider_id": dict(type="str", required=True),
                        },
                    ),
                    "certificate": dict(type="dict"),
                    "common_name": dict(
                        type="dict",
                        options={
                            "common_name": dict(type="str", required=True),
                        },
                    ),
                    "device_posture": dict(
                        type="dict",
                        options={
                            "integration_uid": dict(type="str", required=True),
                        },
                    ),
                    "email": dict(
                        type="dict",
                        options={
                            "email": dict(type="str", required=True),
                        },
                    ),
                    "email_domain": dict(
                        type="dict",
                        options={
                            "domain": dict(type="str", required=True),
                        },
                    ),
                    "email_list": dict(
                        type="dict",
                        options={
                            "id": dict(type="str", required=True),
                        },
                    ),
                    "everyone": dict(type="dict"),
                    "external_evaluation": dict(
                        type="dict",
                        options={
                            "evaluate_url": dict(type="str", required=True),
                            "keys_url": dict(type="str", required=True, no_log=False),
                        },
                    ),
                    "geo": dict(
                        type="dict",
                        options={
                            "country_code": dict(type="str", required=True),
                        },
                    ),
                    "github_organization": dict(
                        type="dict",
                        options={
                            "identity_provider_id": dict(type="str", required=True),
                            "name": dict(type="str", required=True),
                            "team": dict(type="str"),
                        },
                    ),
                    "group": dict(
                        type="dict",
                        options={
                            "id": dict(type="str", required=True),
                        },
                    ),
                    "gsuite": dict(
                        type="dict",
                        options={
                            "email": dict(type="str", required=True),
                            "identity_provider_id": dict(type="str", required=True),
                        },
                    ),
                    "ip": dict(
                        type="dict",
                        options={
                            "ip": dict(type="str", required=True),
                        },
                    ),
                    "ip_list": dict(
                        type="dict",
                        options={
                            "id": dict(type="str", required=True),
                        },
                    ),
                    "linked_app_token": dict(
                        type="dict",
                        options={
                            "app_uid": dict(type="str", required=True),
                        },
                        no_log=False,
                    ),
                    "login_method": dict(
                        type="dict",
                        options={
                            "id": dict(type="str", required=True),
                        },
                    ),
                    "oidc": dict(
                        type="dict",
                        options={
                            "claim_name": dict(type="str", required=True),
                            "claim_value": dict(type="str", required=True),
                            "identity_provider_id": dict(type="str", required=True),
                        },
                    ),
                    "okta": dict(
                        type="dict",
                        options={
                            "identity_provider_id": dict(type="str", required=True),
                            "name": dict(type="str", required=True),
                        },
                    ),
                    "saml": dict(
                        type="dict",
                        options={
                            "attribute_name": dict(type="str", required=True),
                            "attribute_value": dict(type="str", required=True),
                            "identity_provider_id": dict(type="str", required=True),
                        },
                    ),
                    "service_token": dict(
                        type="dict",
                        options={
                            "token_id": dict(type="str", required=True, no_log=False),
                        },
                        no_log=False,
                    ),
                },
            ),
            "id": dict(type="str"),
            "include": dict(
                type="list",
                elements="dict",
                options={
                    "any_valid_service_token": dict(type="dict", no_log=False),
                    "auth_context": dict(
                        type="dict",
                        options={
                            "ac_id": dict(type="str", required=True),
                            "id": dict(type="str", required=True),
                            "identity_provider_id": dict(type="str", required=True),
                        },
                    ),
                    "auth_method": dict(
                        type="dict",
                        options={
                            "auth_method": dict(type="str", required=True),
                        },
                    ),
                    "azure_ad": dict(
                        type="dict",
                        options={
                            "id": dict(type="str", required=True),
                            "identity_provider_id": dict(type="str", required=True),
                        },
                    ),
                    "certificate": dict(type="dict"),
                    "common_name": dict(
                        type="dict",
                        options={
                            "common_name": dict(type="str", required=True),
                        },
                    ),
                    "device_posture": dict(
                        type="dict",
                        options={
                            "integration_uid": dict(type="str", required=True),
                        },
                    ),
                    "email": dict(
                        type="dict",
                        options={
                            "email": dict(type="str", required=True),
                        },
                    ),
                    "email_domain": dict(
                        type="dict",
                        options={
                            "domain": dict(type="str", required=True),
                        },
                    ),
                    "email_list": dict(
                        type="dict",
                        options={
                            "id": dict(type="str", required=True),
                        },
                    ),
                    "everyone": dict(type="dict"),
                    "external_evaluation": dict(
                        type="dict",
                        options={
                            "evaluate_url": dict(type="str", required=True),
                            "keys_url": dict(type="str", required=True, no_log=False),
                        },
                    ),
                    "geo": dict(
                        type="dict",
                        options={
                            "country_code": dict(type="str", required=True),
                        },
                    ),
                    "github_organization": dict(
                        type="dict",
                        options={
                            "identity_provider_id": dict(type="str", required=True),
                            "name": dict(type="str", required=True),
                            "team": dict(type="str"),
                        },
                    ),
                    "group": dict(
                        type="dict",
                        options={
                            "id": dict(type="str", required=True),
                        },
                    ),
                    "gsuite": dict(
                        type="dict",
                        options={
                            "email": dict(type="str", required=True),
                            "identity_provider_id": dict(type="str", required=True),
                        },
                    ),
                    "ip": dict(
                        type="dict",
                        options={
                            "ip": dict(type="str", required=True),
                        },
                    ),
                    "ip_list": dict(
                        type="dict",
                        options={
                            "id": dict(type="str", required=True),
                        },
                    ),
                    "linked_app_token": dict(
                        type="dict",
                        options={
                            "app_uid": dict(type="str", required=True),
                        },
                        no_log=False,
                    ),
                    "login_method": dict(
                        type="dict",
                        options={
                            "id": dict(type="str", required=True),
                        },
                    ),
                    "oidc": dict(
                        type="dict",
                        options={
                            "claim_name": dict(type="str", required=True),
                            "claim_value": dict(type="str", required=True),
                            "identity_provider_id": dict(type="str", required=True),
                        },
                    ),
                    "okta": dict(
                        type="dict",
                        options={
                            "identity_provider_id": dict(type="str", required=True),
                            "name": dict(type="str", required=True),
                        },
                    ),
                    "saml": dict(
                        type="dict",
                        options={
                            "attribute_name": dict(type="str", required=True),
                            "attribute_value": dict(type="str", required=True),
                            "identity_provider_id": dict(type="str", required=True),
                        },
                    ),
                    "service_token": dict(
                        type="dict",
                        options={
                            "token_id": dict(type="str", required=True, no_log=False),
                        },
                        no_log=False,
                    ),
                },
            ),
            "mfa_config": dict(
                type="dict",
                options={
                    "allowed_authenticators": dict(
                        type="list",
                        elements="str",
                        choices=["totp", "biometrics", "security_key", "piv_key", "ssh_fido2_key"],
                    ),
                    "mfa_disabled": dict(type="bool"),
                    "session_duration": dict(type="str"),
                },
            ),
            "name": dict(type="str"),
            "precedence": dict(type="int"),
            "require": dict(
                type="list",
                elements="dict",
                options={
                    "any_valid_service_token": dict(type="dict", no_log=False),
                    "auth_context": dict(
                        type="dict",
                        options={
                            "ac_id": dict(type="str", required=True),
                            "id": dict(type="str", required=True),
                            "identity_provider_id": dict(type="str", required=True),
                        },
                    ),
                    "auth_method": dict(
                        type="dict",
                        options={
                            "auth_method": dict(type="str", required=True),
                        },
                    ),
                    "azure_ad": dict(
                        type="dict",
                        options={
                            "id": dict(type="str", required=True),
                            "identity_provider_id": dict(type="str", required=True),
                        },
                    ),
                    "certificate": dict(type="dict"),
                    "common_name": dict(
                        type="dict",
                        options={
                            "common_name": dict(type="str", required=True),
                        },
                    ),
                    "device_posture": dict(
                        type="dict",
                        options={
                            "integration_uid": dict(type="str", required=True),
                        },
                    ),
                    "email": dict(
                        type="dict",
                        options={
                            "email": dict(type="str", required=True),
                        },
                    ),
                    "email_domain": dict(
                        type="dict",
                        options={
                            "domain": dict(type="str", required=True),
                        },
                    ),
                    "email_list": dict(
                        type="dict",
                        options={
                            "id": dict(type="str", required=True),
                        },
                    ),
                    "everyone": dict(type="dict"),
                    "external_evaluation": dict(
                        type="dict",
                        options={
                            "evaluate_url": dict(type="str", required=True),
                            "keys_url": dict(type="str", required=True, no_log=False),
                        },
                    ),
                    "geo": dict(
                        type="dict",
                        options={
                            "country_code": dict(type="str", required=True),
                        },
                    ),
                    "github_organization": dict(
                        type="dict",
                        options={
                            "identity_provider_id": dict(type="str", required=True),
                            "name": dict(type="str", required=True),
                            "team": dict(type="str"),
                        },
                    ),
                    "group": dict(
                        type="dict",
                        options={
                            "id": dict(type="str", required=True),
                        },
                    ),
                    "gsuite": dict(
                        type="dict",
                        options={
                            "email": dict(type="str", required=True),
                            "identity_provider_id": dict(type="str", required=True),
                        },
                    ),
                    "ip": dict(
                        type="dict",
                        options={
                            "ip": dict(type="str", required=True),
                        },
                    ),
                    "ip_list": dict(
                        type="dict",
                        options={
                            "id": dict(type="str", required=True),
                        },
                    ),
                    "linked_app_token": dict(
                        type="dict",
                        options={
                            "app_uid": dict(type="str", required=True),
                        },
                        no_log=False,
                    ),
                    "login_method": dict(
                        type="dict",
                        options={
                            "id": dict(type="str", required=True),
                        },
                    ),
                    "oidc": dict(
                        type="dict",
                        options={
                            "claim_name": dict(type="str", required=True),
                            "claim_value": dict(type="str", required=True),
                            "identity_provider_id": dict(type="str", required=True),
                        },
                    ),
                    "okta": dict(
                        type="dict",
                        options={
                            "identity_provider_id": dict(type="str", required=True),
                            "name": dict(type="str", required=True),
                        },
                    ),
                    "saml": dict(
                        type="dict",
                        options={
                            "attribute_name": dict(type="str", required=True),
                            "attribute_value": dict(type="str", required=True),
                            "identity_provider_id": dict(type="str", required=True),
                        },
                    ),
                    "service_token": dict(
                        type="dict",
                        options={
                            "token_id": dict(type="str", required=True, no_log=False),
                        },
                        no_log=False,
                    ),
                },
            ),
            "session_duration": dict(type="str"),
        },
    ),
    "read_service_tokens_from_header": dict(type="str", no_log=False),
    "saas_app": dict(
        type="dict",
        options={
            "access_token_lifetime": dict(type="str", no_log=False),
            "allow_pkce_without_client_secret": dict(type="bool"),
            "app_launcher_url": dict(type="str"),
            "auth_type": dict(type="str", choices=["saml", "oidc"]),
            "consumer_service_url": dict(type="str"),
            "custom_attributes": dict(
                type="list",
                elements="dict",
                options={
                    "friendly_name": dict(type="str"),
                    "name": dict(type="str"),
                    "name_format": dict(
                        type="str",
                        choices=[
                            "urn:oasis:names:tc:SAML:2.0:attrname-format:unspecified",
                            "urn:oasis:names:tc:SAML:2.0:attrname-format:basic",
                            "urn:oasis:names:tc:SAML:2.0:attrname-format:uri",
                        ],
                    ),
                    "required": dict(type="bool"),
                    "source": dict(
                        type="dict",
                        options={
                            "name": dict(type="str"),
                            "name_by_idp": dict(
                                type="list",
                                elements="dict",
                                options={
                                    "idp_id": dict(type="str"),
                                    "source_name": dict(type="str"),
                                },
                            ),
                        },
                    ),
                },
            ),
            "custom_claims": dict(
                type="list",
                elements="dict",
                options={
                    "name": dict(type="str"),
                    "required": dict(type="bool"),
                    "scope": dict(type="str", choices=["groups", "profile", "email", "openid"]),
                    "source": dict(
                        type="dict",
                        options={
                            "name": dict(type="str"),
                            "name_by_idp": dict(type="dict"),
                        },
                    ),
                },
            ),
            "default_relay_state": dict(type="str"),
            "grant_types": dict(
                type="list",
                elements="str",
                choices=["authorization_code", "authorization_code_with_pkce", "refresh_tokens", "hybrid", "implicit"],
            ),
            "group_filter_regex": dict(type="str"),
            "hybrid_and_implicit_options": dict(
                type="dict",
                options={
                    "return_access_token_from_authorization_endpoint": dict(type="bool"),
                    "return_id_token_from_authorization_endpoint": dict(type="bool"),
                },
            ),
            "idp_entity_id": dict(type="str"),
            "name_id_format": dict(type="str", choices=["id", "email"]),
            "name_id_transform_jsonata": dict(type="str"),
            "redirect_uris": dict(type="list", elements="str"),
            "refresh_token_options": dict(
                type="dict",
                options={
                    "lifetime": dict(type="str"),
                },
                no_log=False,
            ),
            "saml_attribute_transform_jsonata": dict(type="str"),
            "scopes": dict(type="list", elements="str", choices=["openid", "groups", "email", "profile"]),
            "sp_entity_id": dict(type="str"),
            "sso_endpoint": dict(type="str"),
        },
    ),
    "same_site_cookie_attribute": dict(type="str"),
    "scim_config": dict(
        type="dict",
        options={
            "authentication": dict(
                type="dict",
                options={
                    "authorization_url": dict(type="str"),
                    "client_id": dict(type="str"),
                    "client_secret": dict(type="str", no_log=True),
                    "password": dict(type="str", no_log=True),
                    "scheme": dict(
                        type="str",
                        choices=["httpbasic", "oauthbearertoken", "oauth2", "access_service_token"],
                        required=True,
                    ),
                    "scopes": dict(type="list", elements="str"),
                    "token": dict(type="str", no_log=True),
                    "token_url": dict(type="str", no_log=False),
                    "user": dict(type="str"),
                },
            ),
            "deactivate_on_delete": dict(type="bool"),
            "enabled": dict(type="bool"),
            "idp_uid": dict(type="str", required=True),
            "mappings": dict(
                type="list",
                elements="dict",
                options={
                    "enabled": dict(type="bool"),
                    "filter": dict(type="str"),
                    "operations": dict(
                        type="dict",
                        options={
                            "create": dict(type="bool"),
                            "delete": dict(type="bool"),
                            "update": dict(type="bool"),
                        },
                    ),
                    "schema": dict(type="str", required=True),
                    "strictness": dict(type="str", choices=["strict", "passthrough"]),
                    "transform_jsonata": dict(type="str"),
                },
            ),
            "remote_uri": dict(type="str", required=True),
        },
    ),
    "self_hosted_domains": dict(type="list", elements="str"),
    "service_auth_401_redirect": dict(type="bool"),
    "session_duration": dict(type="str"),
    "skip_app_launcher_login_page": dict(type="bool"),
    "skip_interstitial": dict(type="bool"),
    "tags": dict(type="list", elements="str"),
    "target_criteria": dict(
        type="list",
        elements="dict",
        options={
            "exclude": dict(
                type="dict",
                options={
                    "tags": dict(type="dict"),
                    "target_attributes": dict(
                        type="dict",
                        options={
                            "hostname": dict(type="list", elements="str", required=True),
                        },
                    ),
                },
            ),
            "include": dict(
                type="dict",
                options={
                    "tags": dict(type="dict"),
                    "target_attributes": dict(
                        type="dict",
                        options={
                            "hostname": dict(type="list", elements="str", required=True),
                        },
                    ),
                },
            ),
            "port": dict(type="int", required=True),
            "protocol": dict(type="str", choices=["SSH", "RDP"], required=True),
            "require": dict(
                type="dict",
                options={
                    "tags": dict(type="dict"),
                    "target_attributes": dict(
                        type="dict",
                        options={
                            "hostname": dict(type="list", elements="str", required=True),
                        },
                    ),
                },
            ),
            "target_attributes": dict(type="dict"),
        },
    ),
    "type": dict(
        type="str",
        choices=[
            "self_hosted",
            "saas",
            "ssh",
            "vnc",
            "app_launcher",
            "warp",
            "biso",
            "bookmark",
            "dash_sso",
            "infrastructure",
            "rdp",
            "mcp",
            "mcp_portal",
            "proxy_endpoint",
        ],
    ),
    "match_on": dict(
        type="list",
        elements="str",
        choices=[
            "app_launcher_logo_url",
            "bg_color",
            "custom_deny_message",
            "custom_deny_url",
            "custom_non_identity_deny_url",
            "domain",
            "header_bg_color",
            "logo_url",
            "name",
            "read_service_tokens_from_header",
            "same_site_cookie_attribute",
            "session_duration",
            "type",
        ],
        default=["name"],
    ),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(
        DEFINITION,
        ARGUMENT_SPEC,
        resource_class=Application,
        mutually_exclusive=[("account_id", "zone_id")],
        required_one_of=[("account_id", "zone_id")],
    )


if __name__ == "__main__":
    main()
