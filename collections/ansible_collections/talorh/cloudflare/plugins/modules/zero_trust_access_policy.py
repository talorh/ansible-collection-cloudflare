#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_access_policy
short_description: Manage Cloudflare Access policies
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates policies that say who can reach an application.
  - You can use a policy in many applications.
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
      - The ID of an existing Access policy.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  approval_groups:
    description:
      - Administrators who can approve a temporary authentication request.
    type: list
    elements: dict
    suboptions:
      approvals_needed:
        description:
          - The number of approvals needed to obtain access.
        type: float
        required: true
      email_addresses:
        description:
          - A list of emails that can approve the access request.
        type: list
        elements: str
      email_list_uuid:
        description:
          - The UUID of an re-usable email list.
          - You can use a name in place of an ID.
        type: str
  approval_required:
    description:
      - Requires the user to request access from an administrator at the start of each session.
    type: bool
  connection_rules:
    description:
      - The rules that define how users may connect to targets secured by your application.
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
  decision:
    description:
      - What to do with the people and services that match.
      - Required when the object doesn't exist yet.
    type: str
    choices:
      - allow
      - deny
      - non_identity
      - bypass
  exclude:
    description:
      - The rules that keep somebody out, even when they match O(include).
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
              - The type of authentication method U(https://datatracker.ietf.org/doc/html/rfc8176#section-2).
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
      cloudflare_account_member:
        description:
          - The cloudflare account member.
        type: dict
        suboptions:
          account_id:
            description:
              - Identifier.
            type: str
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
          account_id:
            description:
              - The ID of the account that owns the device posture integration.
            type: str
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
      service_token_tag:
        description:
          - The service token tag.
        type: dict
        suboptions:
          key:
            description:
              - The tag key to match. Keys are case-sensitive and may contain Unicode letters and digits,
                underscores, periods, and hyphens.
            type: str
            required: true
          value:
            description:
              - The tag value to match. Values are case-sensitive, preserve whitespace, and must not contain
                NUL characters.
            type: str
            required: true
      user_risk_score:
        description:
          - The user risk score.
        type: dict
        suboptions:
          user_risk_score:
            description:
              - A list of risk score levels to match. Values can be low, medium, high, or unscored.
            type: list
            elements: str
            choices:
              - low
              - medium
              - high
              - unscored
            required: true
  include:
    description:
      - The rules that let somebody through. One match is enough.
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
              - The type of authentication method U(https://datatracker.ietf.org/doc/html/rfc8176#section-2).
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
      cloudflare_account_member:
        description:
          - The cloudflare account member.
        type: dict
        suboptions:
          account_id:
            description:
              - Identifier.
            type: str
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
          account_id:
            description:
              - The ID of the account that owns the device posture integration.
            type: str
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
      service_token_tag:
        description:
          - The service token tag.
        type: dict
        suboptions:
          key:
            description:
              - The tag key to match. Keys are case-sensitive and may contain Unicode letters and digits,
                underscores, periods, and hyphens.
            type: str
            required: true
          value:
            description:
              - The tag value to match. Values are case-sensitive, preserve whitespace, and must not contain
                NUL characters.
            type: str
            required: true
      user_risk_score:
        description:
          - The user risk score.
        type: dict
        suboptions:
          user_risk_score:
            description:
              - A list of risk score levels to match. Values can be low, medium, high, or unscored.
            type: list
            elements: str
            choices:
              - low
              - medium
              - high
              - unscored
            required: true
  isolation_required:
    description:
      - Require this application to be served in an isolated browser for users matching this policy. 'Client
        Web Isolation' must be on for the account in order to use this feature.
    type: bool
  mfa_config:
    description:
      - Configures multi-factor authentication (MFA) settings.
    type: dict
    suboptions:
      allowed_authenticators:
        description:
          - Lists the MFA methods that users can authenticate with.
        type: list
        elements: str
        choices:
          - totp
          - biometrics
          - security_key
      mfa_disabled:
        description:
          - Indicates whether to disable MFA for this resource. This option is available at the application
            and policy level.
        type: bool
      session_duration:
        description:
          - 'Defines the duration of an MFA session. Must be in minutes (m) or hours (h). Minimum: 0m.
            Maximum: 720h (30 days). Examples:V(5m) or V(24h).'
        type: str
  name:
    description:
      - The name of the policy.
      - Required when the object doesn't exist yet.
    type: str
  policy_resolution_account_id:
    description:
      - The account ID used to resolve policy resources and identity for cross-account WARP authentication.
        The account must be trusted by the account that owns this policy.
    type: str
  purpose_justification_prompt:
    description:
      - A custom message that will appear on the purpose justification screen.
    type: str
  purpose_justification_required:
    description:
      - Require users to enter a justification when they log in to the application.
    type: bool
  require:
    description:
      - The rules that must all match.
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
              - The type of authentication method U(https://datatracker.ietf.org/doc/html/rfc8176#section-2).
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
      cloudflare_account_member:
        description:
          - The cloudflare account member.
        type: dict
        suboptions:
          account_id:
            description:
              - Identifier.
            type: str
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
          account_id:
            description:
              - The ID of the account that owns the device posture integration.
            type: str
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
      service_token_tag:
        description:
          - The service token tag.
        type: dict
        suboptions:
          key:
            description:
              - The tag key to match. Keys are case-sensitive and may contain Unicode letters and digits,
                underscores, periods, and hyphens.
            type: str
            required: true
          value:
            description:
              - The tag value to match. Values are case-sensitive, preserve whitespace, and must not contain
                NUL characters.
            type: str
            required: true
      user_risk_score:
        description:
          - The user risk score.
        type: dict
        suboptions:
          user_risk_score:
            description:
              - A list of risk score levels to match. Values can be low, medium, high, or unscored.
            type: list
            elements: str
            choices:
              - low
              - medium
              - high
              - unscored
            required: true
  session_duration:
    description:
      - 'The amount of time that tokens issued for the application will be valid. Must be in the format
        V(300ms) or V(2h45m). Valid time units are: ns, us (or µs), ms, s, m, h.'
    type: str
  match_on:
    description:
      - The options that identify an existing Access policy when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - decision
      - name
      - purpose_justification_prompt
      - session_duration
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
      - Whether the Access policy should exist.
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
  - name: Cloudflare documentation for Access policies
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/access-controls/policies/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Let the operations team in from managed laptops
  talorh.cloudflare.zero_trust_access_policy:
    account_id: Example Bank
    name: Operations on managed laptops
    decision: allow
    include:
      - group:
          id: '{{ operations.id }}'
    require:
      - device_posture:
          integration_uid: '{{ managed_laptop.id }}'
    session_duration: 8h
    state: present
- name: Let the monitoring service in with its token
  talorh.cloudflare.zero_trust_access_policy:
    account_id: Example Bank
    name: Monitoring
    decision: non_identity
    include:
      - service_token:
          token_id: '{{ monitoring_token.id }}'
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
        - Identifier.
      returned: when Cloudflare returns it
      type: str
      sample: 023e105f4ecef8ad9ca31a8372d0c353
    approval_groups:
      description:
        - Administrators who can approve a temporary authentication request.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        approvals_needed:
          description:
            - The number of approvals needed to obtain access.
          returned: when Cloudflare returns it
          type: float
        email_addresses:
          description:
            - A list of emails that can approve the access request.
          returned: when Cloudflare returns it
          type: list
          elements: str
        email_list_uuid:
          description:
            - The UUID of an re-usable email list.
          returned: when Cloudflare returns it
          type: str
    approval_required:
      description:
        - Requires the user to request access from an administrator at the start of each session.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    connection_rules:
      description:
        - The rules that define how users may connect to targets secured by your application.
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
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    decision:
      description:
        - What to do with the people and services that match.
      returned: when Cloudflare returns it
      type: str
      sample: allow
    exclude:
      description:
        - The rules that keep somebody out, even when they match V(include).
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
        cloudflare_account_member:
          description:
            - The cloudflare account member.
          returned: when Cloudflare returns it
          type: dict
          contains:
            account_id:
              description:
                - Identifier.
              returned: when Cloudflare returns it
              type: str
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
            account_id:
              description:
                - The ID of the account that owns the device posture integration.
              returned: when Cloudflare returns it
              type: str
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
                - The API endpoint containing the key that Access uses to verify that the response came from
                  your API.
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
        service_token_tag:
          description:
            - The service token tag.
          returned: when Cloudflare returns it
          type: dict
          contains:
            key:
              description:
                - The tag key to match. Keys are case-sensitive and may contain Unicode letters and digits,
                  underscores, periods, and hyphens.
              returned: when Cloudflare returns it
              type: str
            value:
              description:
                - The tag value to match. Values are case-sensitive, preserve whitespace, and must not contain
                  NUL characters.
              returned: when Cloudflare returns it
              type: str
        user_risk_score:
          description:
            - The user risk score.
          returned: when Cloudflare returns it
          type: dict
          contains:
            user_risk_score:
              description:
                - A list of risk score levels to match. Values can be low, medium, high, or unscored.
              returned: when Cloudflare returns it
              type: list
              elements: str
    id:
      description:
        - The UUID of the policy.
      returned: when Cloudflare returns it
      type: str
      sample: f174e90a-fafe-4643-bbbc-4a0ed4fc8415
    include:
      description:
        - The rules that let somebody through. One match is enough.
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
        cloudflare_account_member:
          description:
            - The cloudflare account member.
          returned: when Cloudflare returns it
          type: dict
          contains:
            account_id:
              description:
                - Identifier.
              returned: when Cloudflare returns it
              type: str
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
            account_id:
              description:
                - The ID of the account that owns the device posture integration.
              returned: when Cloudflare returns it
              type: str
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
                - The API endpoint containing the key that Access uses to verify that the response came from
                  your API.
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
        service_token_tag:
          description:
            - The service token tag.
          returned: when Cloudflare returns it
          type: dict
          contains:
            key:
              description:
                - The tag key to match. Keys are case-sensitive and may contain Unicode letters and digits,
                  underscores, periods, and hyphens.
              returned: when Cloudflare returns it
              type: str
            value:
              description:
                - The tag value to match. Values are case-sensitive, preserve whitespace, and must not contain
                  NUL characters.
              returned: when Cloudflare returns it
              type: str
        user_risk_score:
          description:
            - The user risk score.
          returned: when Cloudflare returns it
          type: dict
          contains:
            user_risk_score:
              description:
                - A list of risk score levels to match. Values can be low, medium, high, or unscored.
              returned: when Cloudflare returns it
              type: list
              elements: str
    isolation_required:
      description:
        - Require this application to be served in an isolated browser for users matching this policy. 'Client
          Web Isolation' must be on for the account in order to use this feature.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    mfa_config:
      description:
        - Configures multi-factor authentication (MFA) settings.
      returned: when Cloudflare returns it
      type: dict
      contains:
        allowed_authenticators:
          description:
            - Lists the MFA methods that users can authenticate with.
          returned: when Cloudflare returns it
          type: list
          elements: str
        mfa_disabled:
          description:
            - Indicates whether to disable MFA for this resource. This option is available at the application
              and policy level.
          returned: when Cloudflare returns it
          type: bool
        session_duration:
          description:
            - 'Defines the duration of an MFA session. Must be in minutes (m) or hours (h). Minimum: 0m.
              Maximum: 720h (30 days). Examples:V(5m) or V(24h).'
          returned: when Cloudflare returns it
          type: str
    name:
      description:
        - The name of the policy.
      returned: when Cloudflare returns it
      type: str
      sample: Allow devs
    policy_resolution_account_id:
      description:
        - The account ID used to resolve policy resources and identity for cross-account WARP authentication.
          The account must be trusted by the account that owns this policy.
      returned: when Cloudflare returns it
      type: str
    purpose_justification_prompt:
      description:
        - A custom message that will appear on the purpose justification screen.
      returned: when Cloudflare returns it
      type: str
      sample: Please enter a justification for entering this protected domain.
    purpose_justification_required:
      description:
        - Require users to enter a justification when they log in to the application.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    require:
      description:
        - The rules that must all match.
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
        cloudflare_account_member:
          description:
            - The cloudflare account member.
          returned: when Cloudflare returns it
          type: dict
          contains:
            account_id:
              description:
                - Identifier.
              returned: when Cloudflare returns it
              type: str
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
            account_id:
              description:
                - The ID of the account that owns the device posture integration.
              returned: when Cloudflare returns it
              type: str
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
                - The API endpoint containing the key that Access uses to verify that the response came from
                  your API.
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
        service_token_tag:
          description:
            - The service token tag.
          returned: when Cloudflare returns it
          type: dict
          contains:
            key:
              description:
                - The tag key to match. Keys are case-sensitive and may contain Unicode letters and digits,
                  underscores, periods, and hyphens.
              returned: when Cloudflare returns it
              type: str
            value:
              description:
                - The tag value to match. Values are case-sensitive, preserve whitespace, and must not contain
                  NUL characters.
              returned: when Cloudflare returns it
              type: str
        user_risk_score:
          description:
            - The user risk score.
          returned: when Cloudflare returns it
          type: dict
          contains:
            user_risk_score:
              description:
                - A list of risk score levels to match. Values can be low, medium, high, or unscored.
              returned: when Cloudflare returns it
              type: list
              elements: str
    reusable:
      description:
        - The reusable.
      returned: when Cloudflare returns it
      type: bool
    session_duration:
      description:
        - 'The amount of time that tokens issued for the application will be valid. Must be in the format
          V(300ms) or V(2h45m). Valid time units are: ns, us (or µs), ms, s, m, h.'
      returned: when Cloudflare returns it
      type: str
      sample: 24h
    updated_at:
      description:
        - The updated at.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_access_policy",
    "fields": {
        "approval_groups": {
            "unordered": True,
            "fields": {"approvals_needed": {}, "email_addresses": {}, "email_list_uuid": {"ref": "gateway_list"}},
        },
        "approval_required": {},
        "connection_rules": {
            "fields": {
                "rdp": {
                    "fields": {
                        "allowed_clipboard_local_to_remote_formats": {"unordered": True, "nocase": True},
                        "allowed_clipboard_remote_to_local_formats": {"unordered": True, "nocase": True},
                    }
                }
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
                "cloudflare_account_member": {"fields": {"account_id": {}}},
                "common_name": {"fields": {"common_name": {}}},
                "device_posture": {"fields": {"account_id": {}, "integration_uid": {"ref": "posture_rule"}}},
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
                "service_token_tag": {"fields": {"key": {}, "value": {}}},
                "user_risk_score": {"fields": {"user_risk_score": {"nocase": True}}},
            },
        },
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
                "cloudflare_account_member": {"fields": {"account_id": {}}},
                "common_name": {"fields": {"common_name": {}}},
                "device_posture": {"fields": {"account_id": {}, "integration_uid": {"ref": "posture_rule"}}},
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
                "service_token_tag": {"fields": {"key": {}, "value": {}}},
                "user_risk_score": {"fields": {"user_risk_score": {"nocase": True}}},
            },
        },
        "isolation_required": {},
        "mfa_config": {
            "fields": {
                "allowed_authenticators": {"unordered": True, "nocase": True},
                "mfa_disabled": {},
                "session_duration": {"duration": True},
            }
        },
        "name": {},
        "policy_resolution_account_id": {"hidden": True},
        "purpose_justification_prompt": {},
        "purpose_justification_required": {},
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
                "cloudflare_account_member": {"fields": {"account_id": {}}},
                "common_name": {"fields": {"common_name": {}}},
                "device_posture": {"fields": {"account_id": {}, "integration_uid": {"ref": "posture_rule"}}},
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
                "service_token_tag": {"fields": {"key": {}, "value": {}}},
                "user_risk_score": {"fields": {"user_risk_score": {"nocase": True}}},
            },
        },
        "session_duration": {"duration": True},
    },
    "create": ["POST", "/accounts/{account_id}/access/policies"],
    "read": ["GET", "/accounts/{account_id}/access/policies/{id}"],
    "update": ["PUT", "/accounts/{account_id}/access/policies/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/access/policies/{id}"],
    "list": "/accounts/{account_id}/access/policies",
    "match": ["name"],
    "required": ["decision", "name"],
    "targets": {
        "access_application": {
            "label": "Access application",
            "list": "/{scope}/access/apps",
            "name": "name",
            "id": "id",
        },
        "access_group": {"label": "Access group", "list": "/{scope}/access/groups", "name": "name", "id": "id"},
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
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "approval_groups": dict(
        type="list",
        elements="dict",
        options={
            "approvals_needed": dict(type="float", required=True),
            "email_addresses": dict(type="list", elements="str"),
            "email_list_uuid": dict(type="str"),
        },
    ),
    "approval_required": dict(type="bool"),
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
            "cloudflare_account_member": dict(
                type="dict",
                options={
                    "account_id": dict(type="str"),
                },
            ),
            "common_name": dict(
                type="dict",
                options={
                    "common_name": dict(type="str", required=True),
                },
            ),
            "device_posture": dict(
                type="dict",
                options={
                    "account_id": dict(type="str"),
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
            "service_token_tag": dict(
                type="dict",
                options={
                    "key": dict(type="str", required=True, no_log=False),
                    "value": dict(type="str", required=True),
                },
                no_log=False,
            ),
            "user_risk_score": dict(
                type="dict",
                options={
                    "user_risk_score": dict(
                        type="list", elements="str", choices=["low", "medium", "high", "unscored"], required=True
                    ),
                },
            ),
        },
    ),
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
            "cloudflare_account_member": dict(
                type="dict",
                options={
                    "account_id": dict(type="str"),
                },
            ),
            "common_name": dict(
                type="dict",
                options={
                    "common_name": dict(type="str", required=True),
                },
            ),
            "device_posture": dict(
                type="dict",
                options={
                    "account_id": dict(type="str"),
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
            "service_token_tag": dict(
                type="dict",
                options={
                    "key": dict(type="str", required=True, no_log=False),
                    "value": dict(type="str", required=True),
                },
                no_log=False,
            ),
            "user_risk_score": dict(
                type="dict",
                options={
                    "user_risk_score": dict(
                        type="list", elements="str", choices=["low", "medium", "high", "unscored"], required=True
                    ),
                },
            ),
        },
    ),
    "isolation_required": dict(type="bool"),
    "mfa_config": dict(
        type="dict",
        options={
            "allowed_authenticators": dict(type="list", elements="str", choices=["totp", "biometrics", "security_key"]),
            "mfa_disabled": dict(type="bool"),
            "session_duration": dict(type="str"),
        },
    ),
    "name": dict(type="str"),
    "policy_resolution_account_id": dict(type="str"),
    "purpose_justification_prompt": dict(type="str"),
    "purpose_justification_required": dict(type="bool"),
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
            "cloudflare_account_member": dict(
                type="dict",
                options={
                    "account_id": dict(type="str"),
                },
            ),
            "common_name": dict(
                type="dict",
                options={
                    "common_name": dict(type="str", required=True),
                },
            ),
            "device_posture": dict(
                type="dict",
                options={
                    "account_id": dict(type="str"),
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
            "service_token_tag": dict(
                type="dict",
                options={
                    "key": dict(type="str", required=True, no_log=False),
                    "value": dict(type="str", required=True),
                },
                no_log=False,
            ),
            "user_risk_score": dict(
                type="dict",
                options={
                    "user_risk_score": dict(
                        type="list", elements="str", choices=["low", "medium", "high", "unscored"], required=True
                    ),
                },
            ),
        },
    ),
    "session_duration": dict(type="str"),
    "match_on": dict(
        type="list",
        elements="str",
        choices=["decision", "name", "purpose_justification_prompt", "session_duration"],
        default=["name"],
    ),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
