#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_organization
short_description: Configure Cloudflare the Zero Trust organisation
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Changes the settings of your Zero Trust organisation, such as its name, sign-in page and session length.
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
  allow_authenticate_via_warp:
    description:
      - When set to true, users can authenticate via WARP for any application in your organization.
        Application settings will take precedence over this value.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  auth_domain:
    description:
      - Your team domain, such as V(example.cloudflareaccess.com). A change breaks every sign-in link and
        identity provider that uses the old name.
    type: str
  auto_redirect_to_identity:
    description:
      - When set to V(true), users skip the identity provider selection step during login.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  custom_pages:
    description:
      - The custom pages.
    type: dict
    suboptions:
      forbidden:
        description:
          - The uid of the custom page to use when a user is denied access after failing a non-identity rule.
        type: str
      identity_denied:
        description:
          - The uid of the custom page to use when a user is denied access.
        type: str
  deny_unmatched_requests:
    description:
      - Determines whether to deny all requests to Cloudflare-protected resources that lack an associated
        Access application. If enabled, you must explicitly configure an Access application and policy to
        allow traffic to your Cloudflare-protected resources. For domains you want to be public across all
        subdomains, add the domain to the O(deny_unmatched_requests_exempted_zone_names) array.
    type: bool
  deny_unmatched_requests_exempted_zone_names:
    description:
      - Contains zone names to exempt from the O(deny_unmatched_requests) feature. Requests to a subdomain in
        an exempted zone will block unauthenticated traffic by default if there is a configured Access
        application and policy that matches the request.
    type: list
    elements: str
  disable_end_user_app_creation:
    description:
      - Whether creation of end user applications is disabled for this organization.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  is_ui_read_only:
    description:
      - Lock all settings as Read-Only in the Dashboard, regardless of user permission.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  login_design:
    description:
      - The login design.
    type: dict
    suboptions:
      background_color:
        description:
          - The background color on your login page.
        type: str
      footer_text:
        description:
          - The text at the bottom of your login page.
        type: str
      header_text:
        description:
          - The text at the top of your login page.
        type: str
      logo_path:
        description:
          - The URL of the logo on your login page.
        type: str
      text_color:
        description:
          - The text color on your login page.
        type: str
  mfa_config:
    description:
      - Configures multi-factor authentication (MFA) settings for an organization.
    type: dict
    suboptions:
      allowed_authenticators:
        description:
          - Lists the MFA methods that users can authenticate with. The V(piv_key) and V(ssh_fido2_key) values
            are supported only for infrastructure applications.
        type: list
        elements: str
        choices:
          - totp
          - biometrics
          - security_key
          - piv_key
          - ssh_fido2_key
      amr_matching_session_duration:
        description:
          - 'Allows a user to skip MFA via Authentication Method Reference (AMR) matching when the AMR claim
            provided by the IdP the user used to authenticate contains "mfa". Must be in minutes (m) or hours
            (h). Minimum: 0m. Maximum: 720h (30 days).'
        type: str
      required_aaguids:
        description:
          - Specifies a Cloudflare List of required FIDO2 authenticator device AAGUIDs.
        type: str
      session_duration:
        description:
          - 'Defines the duration of an MFA session. Must be in minutes (m) or hours (h). Minimum: 0m.
            Maximum: 720h (30 days). Examples:V(5m) or V(24h).'
        type: str
  mfa_configuration_allowed:
    description:
      - Indicates if this organization can enforce multi-factor authentication (MFA) requirements at the
        application and policy level.
    type: bool
  mfa_piv_key_requirements:
    description:
      - Configures PIV key requirements for MFA using hardware security keys.
    type: dict
    suboptions:
      pin_policy:
        description:
          - 'Defines when a PIN is required to use the SSH key. Valid values: V(never) (no PIN required),
            V(once) (PIN required once per session), V(always) (PIN required for each use).'
        type: str
        choices:
          - never
          - once
          - always
      require_fips_device:
        description:
          - Requires the PIV key to be stored on a FIPS 140-2 Level 1 or higher validated device.
        type: bool
      ssh_key_size:
        description:
          - Specifies the allowed SSH key sizes in bits. Valid sizes depend on key type. Ed25519 has a fixed
            key size and does not accept this parameter.
        type: list
        elements: int
        choices:
          - 256
          - 384
          - 521
          - 2048
          - 3072
          - 4096
      ssh_key_type:
        description:
          - Specifies the allowed SSH key types. Valid values are V(ecdsa), V(ed25519), and V(rsa).
        type: list
        elements: str
        choices:
          - ecdsa
          - ed25519
          - rsa
      touch_policy:
        description:
          - 'Defines when physical touch is required to use the SSH key. Valid values: V(never) (no touch
            required), V(always) (touch required for each use), V(cached) (touch cached for 15 seconds).'
        type: str
        choices:
          - never
          - always
          - cached
  mfa_required_for_all_apps:
    description:
      - 'Determines whether global MFA settings apply to applications by default. The organization must have
        MFA enabled with at least one authentication method and a session duration configured. Note:
        ''allowed_authenticators'' cannot contain only the infrastructure SSH authenticators (''piv_key'' and
        ''ssh_fido2_key'') if the organization has any non-infrastructure applications.'
      - Cloudflare uses V(false) if you never set it.
    type: bool
  name:
    description:
      - The name of your Zero Trust organization. When omitted on creation, defaults to the provided
        auth_domain; when both are omitted, defaults to the auto-generated subdomain slug (e.g.
        frosty-moon-7a3b).
    type: str
  service_token_inactivity:
    description:
      - Configures automatic enforcement for inactive service tokens. A service token is inactive if no policy
        references it, and it has not successfully authenticated with an Access application during the
        selected inactivity period. This setting applies to every service token in your Zero Trust account.
    type: dict
    suboptions:
      action:
        description:
          - The action applied to an inactive service token.
        type: str
        choices:
          - disable
          - delete
        required: true
      enabled:
        description:
          - Whether automatic enforcement for inactive service tokens is enabled.
        type: bool
        required: true
      inactivity_threshold_days:
        description:
          - The number of days a service token must be inactive before the configured action is applied.
          - Between 30 and 365.
        type: int
        required: true
  session_duration:
    description:
      - How long people stay signed in, such as V(24h).
    type: str
  strict_service_token_auth:
    description:
      - Enables new behaviors for requests made with Access service tokens. Unauthorized requests emit audit
        logs, and return a 401 or 403 status code in the response instead of redirecting to the login page.
        Successful requests no longer receive a CF_Authorization cookie in the response. Zero Trust
        organizations created on or after October 5, 2026 will have this setting enabled by default, and
        cannot disable it.
    type: bool
  ui_read_only_toggle_reason:
    description:
      - A description of the reason why the UI read only field is being toggled.
    type: str
  user_seat_expiration_inactive_time:
    description:
      - How long a user can be inactive before they lose their seat, such as V(730h). The shortest is V(730h).
    type: str
  warp_auth_non_browser_401:
    description:
      - When enabled, unsuccessful WARP authentication requests with a non-HTML Accept header return a 401
        response instead of redirecting to the login page.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  warp_auth_session_duration:
    description:
      - How long a sign-in with the Cloudflare One Client lasts, such as V(24h).
    type: str
notes:
  - 'The API token needs the C(Access: Organizations, Identity Providers, and Groups Write) permission.'
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for the Zero Trust organisation
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/access-controls/access-settings/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Set the name, the session length and the colours of the sign-in page
  talorh.cloudflare.zero_trust_organization:
    account_id: Example Bank
    name: Example Bank
    session_duration: 12h
    user_seat_expiration_inactive_time: 1460h
    login_design:
      background_color: '#ffffff'
      text_color: '#111111'
      header_text: Example Bank
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - The settings after the module ran.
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
        - When set to true, users can authenticate via WARP for any application in your organization.
          Application settings will take precedence over this value.
      returned: when Cloudflare returns it
      type: bool
    auth_domain:
      description:
        - Your team domain, such as V(example.cloudflareaccess.com). A change breaks every sign-in link and
          identity provider that uses the old name.
      returned: when Cloudflare returns it
      type: str
      sample: test.cloudflareaccess.com
    auto_redirect_to_identity:
      description:
        - When set to V(true), users skip the identity provider selection step during login.
      returned: when Cloudflare returns it
      type: bool
    custom_pages:
      description:
        - The custom pages.
      returned: when Cloudflare returns it
      type: dict
      contains:
        forbidden:
          description:
            - The uid of the custom page to use when a user is denied access after failing a non-identity
              rule.
          returned: when Cloudflare returns it
          type: str
        identity_denied:
          description:
            - The uid of the custom page to use when a user is denied access.
          returned: when Cloudflare returns it
          type: str
    deny_unmatched_requests:
      description:
        - Determines whether to deny all requests to Cloudflare-protected resources that lack an associated
          Access application. If enabled, you must explicitly configure an Access application and policy to
          allow traffic to your Cloudflare-protected resources. For domains you want to be public across all
          subdomains, add the domain to the V(deny_unmatched_requests_exempted_zone_names) array.
      returned: when Cloudflare returns it
      type: bool
    deny_unmatched_requests_exempted_zone_names:
      description:
        - Contains zone names to exempt from the V(deny_unmatched_requests) feature. Requests to a subdomain
          in an exempted zone will block unauthenticated traffic by default if there is a configured Access
          application and policy that matches the request.
      returned: when Cloudflare returns it
      type: list
      elements: str
    disable_end_user_app_creation:
      description:
        - Whether creation of end user applications is disabled for this organization.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    is_ui_read_only:
      description:
        - Lock all settings as Read-Only in the Dashboard, regardless of user permission.
      returned: when Cloudflare returns it
      type: bool
    login_design:
      description:
        - The login design.
      returned: when Cloudflare returns it
      type: dict
      contains:
        background_color:
          description:
            - The background color on your login page.
          returned: when Cloudflare returns it
          type: str
        footer_text:
          description:
            - The text at the bottom of your login page.
          returned: when Cloudflare returns it
          type: str
        header_text:
          description:
            - The text at the top of your login page.
          returned: when Cloudflare returns it
          type: str
        logo_path:
          description:
            - The URL of the logo on your login page.
          returned: when Cloudflare returns it
          type: str
        text_color:
          description:
            - The text color on your login page.
          returned: when Cloudflare returns it
          type: str
    mfa_config:
      description:
        - Configures multi-factor authentication (MFA) settings for an organization.
      returned: when Cloudflare returns it
      type: dict
      contains:
        allowed_authenticators:
          description:
            - Lists the MFA methods that users can authenticate with. The V(piv_key) and V(ssh_fido2_key)
              values are supported only for infrastructure applications.
          returned: when Cloudflare returns it
          type: list
          elements: str
        amr_matching_session_duration:
          description:
            - 'Allows a user to skip MFA via Authentication Method Reference (AMR) matching when the AMR claim
              provided by the IdP the user used to authenticate contains "mfa". Must be in minutes (m) or
              hours (h). Minimum: 0m. Maximum: 720h (30 days).'
          returned: when Cloudflare returns it
          type: str
        required_aaguids:
          description:
            - Specifies a Cloudflare List of required FIDO2 authenticator device AAGUIDs.
          returned: when Cloudflare returns it
          type: str
        session_duration:
          description:
            - 'Defines the duration of an MFA session. Must be in minutes (m) or hours (h). Minimum: 0m.
              Maximum: 720h (30 days). Examples:V(5m) or V(24h).'
          returned: when Cloudflare returns it
          type: str
    mfa_configuration_allowed:
      description:
        - Indicates if this organization can enforce multi-factor authentication (MFA) requirements at the
          application and policy level.
      returned: when Cloudflare returns it
      type: bool
    mfa_piv_key_requirements:
      description:
        - Configures PIV key requirements for MFA using hardware security keys.
      returned: when Cloudflare returns it
      type: dict
      contains:
        pin_policy:
          description:
            - 'Defines when a PIN is required to use the SSH key. Valid values: V(never) (no PIN required),
              V(once) (PIN required once per session), V(always) (PIN required for each use).'
          returned: when Cloudflare returns it
          type: str
        require_fips_device:
          description:
            - Requires the PIV key to be stored on a FIPS 140-2 Level 1 or higher validated device.
          returned: when Cloudflare returns it
          type: bool
        ssh_key_size:
          description:
            - Specifies the allowed SSH key sizes in bits. Valid sizes depend on key type. Ed25519 has a fixed
              key size and does not accept this parameter.
          returned: when Cloudflare returns it
          type: list
          elements: int
        ssh_key_type:
          description:
            - Specifies the allowed SSH key types. Valid values are V(ecdsa), V(ed25519), and V(rsa).
          returned: when Cloudflare returns it
          type: list
          elements: str
        touch_policy:
          description:
            - 'Defines when physical touch is required to use the SSH key. Valid values: V(never) (no touch
              required), V(always) (touch required for each use), V(cached) (touch cached for 15 seconds).'
          returned: when Cloudflare returns it
          type: str
    mfa_required_for_all_apps:
      description:
        - 'Determines whether global MFA settings apply to applications by default. The organization must have
          MFA enabled with at least one authentication method and a session duration configured. Note:
          ''allowed_authenticators'' cannot contain only the infrastructure SSH authenticators (''piv_key''
          and ''ssh_fido2_key'') if the organization has any non-infrastructure applications.'
      returned: when Cloudflare returns it
      type: bool
      sample: false
    name:
      description:
        - The name of your Zero Trust organization. When omitted on creation, defaults to the provided
          auth_domain; when both are omitted, defaults to the auto-generated subdomain slug (e.g.
          frosty-moon-7a3b).
      returned: when Cloudflare returns it
      type: str
      sample: Widget Corps Internal Applications
    service_token_inactivity:
      description:
        - Configures automatic enforcement for inactive service tokens. A service token is inactive if no
          policy references it, and it has not successfully authenticated with an Access application during
          the selected inactivity period. This setting applies to every service token in your Zero Trust
          account.
      returned: when Cloudflare returns it
      type: dict
      contains:
        action:
          description:
            - The action applied to an inactive service token.
          returned: when Cloudflare returns it
          type: str
        enabled:
          description:
            - Whether automatic enforcement for inactive service tokens is enabled.
          returned: when Cloudflare returns it
          type: bool
        inactivity_threshold_days:
          description:
            - The number of days a service token must be inactive before the configured action is applied.
          returned: when Cloudflare returns it
          type: int
    session_duration:
      description:
        - How long people stay signed in, such as V(24h).
      returned: when Cloudflare returns it
      type: str
      sample: 24h
    strict_service_token_auth:
      description:
        - Enables new behaviors for requests made with Access service tokens. Unauthorized requests emit audit
          logs, and return a 401 or 403 status code in the response instead of redirecting to the login page.
          Successful requests no longer receive a CF_Authorization cookie in the response. Zero Trust
          organizations created on or after October 5, 2026 will have this setting enabled by default, and
          cannot disable it.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    trusted_accounts:
      description:
        - The account tags of organizations trusted by this organization for policy and device posture
          sharing.
      returned: when Cloudflare returns it
      type: list
      elements: str
    ui_read_only_toggle_reason:
      description:
        - A description of the reason why the UI read only field is being toggled.
      returned: when Cloudflare returns it
      type: str
      sample: Temporarily turn off the UI read only lock to make a change via the UI
    user_seat_expiration_inactive_time:
      description:
        - How long a user can be inactive before they lose their seat, such as V(730h). The shortest is
          V(730h).
      returned: when Cloudflare returns it
      type: str
      sample: 730h
    warp_auth_non_browser_401:
      description:
        - When enabled, unsuccessful WARP authentication requests with a non-HTML Accept header return a 401
          response instead of redirecting to the login page.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    warp_auth_session_duration:
      description:
        - How long a sign-in with the Cloudflare One Client lasts, such as V(24h).
      returned: when Cloudflare returns it
      type: str
      sample: 24h
    zone_id:
      description:
        - The Zone ID to use for this endpoint. Mutually exclusive with the Account ID.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module

DEFINITION = {
    "name": "zero_trust_organization",
    "fields": {
        "allow_authenticate_via_warp": {},
        "auth_domain": {},
        "auto_redirect_to_identity": {},
        "custom_pages": {"fields": {"forbidden": {}, "identity_denied": {}}},
        "deny_unmatched_requests": {},
        "deny_unmatched_requests_exempted_zone_names": {"unordered": True},
        "disable_end_user_app_creation": {},
        "is_ui_read_only": {},
        "login_design": {
            "fields": {"background_color": {}, "footer_text": {}, "header_text": {}, "logo_path": {}, "text_color": {}}
        },
        "mfa_config": {
            "fields": {
                "allowed_authenticators": {"unordered": True, "nocase": True},
                "amr_matching_session_duration": {"duration": True},
                "required_aaguids": {},
                "session_duration": {"duration": True},
            }
        },
        "mfa_configuration_allowed": {},
        "mfa_piv_key_requirements": {
            "fields": {
                "pin_policy": {"nocase": True},
                "require_fips_device": {},
                "ssh_key_size": {},
                "ssh_key_type": {"nocase": True},
                "touch_policy": {"nocase": True},
            }
        },
        "mfa_required_for_all_apps": {},
        "name": {},
        "service_token_inactivity": {
            "fields": {"action": {"nocase": True}, "enabled": {}, "inactivity_threshold_days": {}}
        },
        "session_duration": {"duration": True},
        "strict_service_token_auth": {},
        "ui_read_only_toggle_reason": {},
        "user_seat_expiration_inactive_time": {},
        "warp_auth_non_browser_401": {},
        "warp_auth_session_duration": {"duration": True},
    },
    "create": ["PUT", "/{scope}/access/organizations"],
    "read": ["GET", "/{scope}/access/organizations"],
    "update": ["PUT", "/{scope}/access/organizations"],
    "defaults": {
        "allow_authenticate_via_warp": False,
        "auto_redirect_to_identity": False,
        "disable_end_user_app_creation": False,
        "is_ui_read_only": False,
        "mfa_required_for_all_apps": False,
        "warp_auth_non_browser_401": False,
    },
}

ARGUMENT_SPEC = {
    "account_id": dict(type="str"),
    "zone_id": dict(type="str"),
    "allow_authenticate_via_warp": dict(type="bool"),
    "auth_domain": dict(type="str"),
    "auto_redirect_to_identity": dict(type="bool"),
    "custom_pages": dict(
        type="dict",
        options={
            "forbidden": dict(type="str"),
            "identity_denied": dict(type="str"),
        },
    ),
    "deny_unmatched_requests": dict(type="bool"),
    "deny_unmatched_requests_exempted_zone_names": dict(type="list", elements="str"),
    "disable_end_user_app_creation": dict(type="bool"),
    "is_ui_read_only": dict(type="bool"),
    "login_design": dict(
        type="dict",
        options={
            "background_color": dict(type="str"),
            "footer_text": dict(type="str"),
            "header_text": dict(type="str"),
            "logo_path": dict(type="str"),
            "text_color": dict(type="str"),
        },
    ),
    "mfa_config": dict(
        type="dict",
        options={
            "allowed_authenticators": dict(
                type="list", elements="str", choices=["totp", "biometrics", "security_key", "piv_key", "ssh_fido2_key"]
            ),
            "amr_matching_session_duration": dict(type="str"),
            "required_aaguids": dict(type="str"),
            "session_duration": dict(type="str"),
        },
    ),
    "mfa_configuration_allowed": dict(type="bool"),
    "mfa_piv_key_requirements": dict(
        type="dict",
        options={
            "pin_policy": dict(type="str", choices=["never", "once", "always"]),
            "require_fips_device": dict(type="bool"),
            "ssh_key_size": dict(type="list", elements="int", choices=[256, 384, 521, 2048, 3072, 4096]),
            "ssh_key_type": dict(type="list", elements="str", choices=["ecdsa", "ed25519", "rsa"]),
            "touch_policy": dict(type="str", choices=["never", "always", "cached"]),
        },
        no_log=False,
    ),
    "mfa_required_for_all_apps": dict(type="bool"),
    "name": dict(type="str"),
    "service_token_inactivity": dict(
        type="dict",
        options={
            "action": dict(type="str", choices=["disable", "delete"], required=True),
            "enabled": dict(type="bool", required=True),
            "inactivity_threshold_days": dict(type="int", required=True),
        },
        no_log=False,
    ),
    "session_duration": dict(type="str"),
    "strict_service_token_auth": dict(type="bool"),
    "ui_read_only_toggle_reason": dict(type="str"),
    "user_seat_expiration_inactive_time": dict(type="str"),
    "warp_auth_non_browser_401": dict(type="bool"),
    "warp_auth_session_duration": dict(type="str"),
}


def main():
    run_module(
        DEFINITION,
        ARGUMENT_SPEC,
        mutually_exclusive=[("account_id", "zone_id")],
        required_one_of=[("account_id", "zone_id")],
    )


if __name__ == "__main__":
    main()
