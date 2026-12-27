#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_access_identity_provider
short_description: Manage Cloudflare Access identity providers
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Connects Access to the service your people sign in with, such as Microsoft Entra ID or Okta.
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
      - The ID of an existing identity provider.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  config:
    description:
      - The settings of the identity provider.
      - Required when the object doesn't exist yet.
    type: dict
    suboptions:
      apps_domain:
        description:
          - Your companies TLD.
        type: str
      attributes:
        description:
          - A list of SAML attribute names that will be added to your signed JWT token and can be used in SAML
            policy rules.
        type: list
        elements: str
      auth_url:
        description:
          - The authorization_endpoint URL of your IdP.
        type: str
      authorization_server_id:
        description:
          - Your okta authorization server id.
        type: str
      centrify_account:
        description:
          - Your centrify account url.
        type: str
      centrify_app_id:
        description:
          - Your centrify app id.
        type: str
      certs_url:
        description:
          - The jwks_uri endpoint of your IdP to allow the IdP keys to sign the tokens.
        type: str
      claims:
        description:
          - Custom claims.
        type: list
        elements: str
      client_id:
        description:
          - Your OAuth Client ID.
          - The client ID from the Duo Generic OIDC Relying Party metadata.
        type: str
      client_secret:
        description:
          - The client secret. Cloudflare never returns it.
        type: str
      conditional_access_enabled:
        description:
          - Should Cloudflare try to load authentication contexts from your account.
        type: bool
      directory_id:
        description:
          - Your Azure directory uuid.
        type: str
      email_attribute_name:
        description:
          - The attribute name for email in the SAML response.
        type: str
      email_claim_name:
        description:
          - The claim name for email in the id_token response.
        type: str
      enable_encryption:
        description:
          - Enable SAML assertion encryption. When enabled, the Identity Provider will encrypt SAML assertions
            using the certificate from the assigned certificate set.
          - 'To enable encryption:'
          - 1. Create a certificate set via POST to V(/identity_providers/{id}/saml_certificate).
          - 2. Set this field to V(true) and include O(saml_certificate_set_id) in the PUT request.
          - 3. Configure the public certificate in your external Identity Provider.
          - 'Note: Requires O(saml_certificate_set_id) to be set when V(true).'
        type: bool
      force_authn:
        description:
          - Asks the IdP to reauthenticate the user for each SAML authentication request.
        type: bool
      header_attributes:
        description:
          - Add a list of attribute names that will be returned in the response header from the Access
            callback.
        type: list
        elements: dict
        suboptions:
          attribute_name:
            description:
              - Attribute name from the IDP.
            type: str
          header_name:
            description:
              - Header that will be added on the request to the origin.
            type: str
      idp_public_certs:
        description:
          - X509 certificate to verify the signature in the SAML authentication response. Mutually exclusive
            with O(config.metadata_url).
        type: list
        elements: str
      issuer_url:
        description:
          - The issuer URL from the Duo Generic OIDC Relying Party metadata.
          - IdP Entity ID or Issuer URL.
        type: str
      login_page_auto_prompt:
        description:
          - When enabled, the Access login page automatically prompts the user to authenticate with a passkey.
          - Cloudflare uses V(false) if you never set it.
        type: bool
      max_sso_url_length:
        description:
          - The maximum URL length the IdP accepts for the SSO redirect URL. When the constructed SSO URL
            would exceed this length, the RelayState is stored server-side and a short nonce is passed to the
            IdP instead. Set this if your IdP enforces a URL length limit.
          - Between 512 and 100000.
        type: int
      metadata_url:
        description:
          - HTTPS URL of the IdP's SAML metadata document from which Access reads the signing certificates
            used to verify SAML authentication responses. Mutually exclusive with O(config.idp_public_certs).
        type: str
      okta_account:
        description:
          - Your okta account url.
        type: str
      onelogin_account:
        description:
          - Your OneLogin account url.
        type: str
      ping_env_id:
        description:
          - Your PingOne environment identifier.
        type: str
      pkce_enabled:
        description:
          - Enable Proof Key for Code Exchange (PKCE).
        type: bool
      prompt:
        description:
          - Indicates the type of user interaction that is required. prompt=login forces the user to enter
            their credentials on that request, negating single-sign on. prompt=none is the opposite. It
            ensures that the user isn't presented with any interactive prompt. If the request can't be
            completed silently by using single-sign on, the Microsoft identity platform returns an
            interaction_required error. prompt=select_account interrupts single sign-on providing account
            selection experience listing all the accounts either in session or any remembered account or an
            option to choose to use a different account altogether.
          - Configures the prompt behavior for Google authentication.
        type: str
        choices:
          - login
          - select_account
          - none
          - consent
      restrict_to_account_members:
        description:
          - When enabled, only users who are members of your Cloudflare account can authenticate through this
            identity provider. When disabled, any user with a Cloudflare account can authenticate, subject to
            your Access policies.
        type: bool
      scopes:
        description:
          - OAuth scopes.
        type: list
        elements: str
      sign_request:
        description:
          - Sign the SAML authentication request with Access credentials. To verify the signature, use the
            public key from the Access certs endpoints.
        type: bool
      sso_target_url:
        description:
          - URL to send the SAML authentication requests to.
        type: str
      support_groups:
        description:
          - Should Cloudflare try to load groups from your account.
        type: bool
      token_url:
        description:
          - The token_endpoint URL of your IdP. Updates that change its origin (scheme, host, or port) require
            client_secret in the request. Path-only changes do not require client_secret.
        type: str
      use_login_hint:
        description:
          - Whether to use a previously authenticated Access email as a Google login hint when exactly one
            email matches the Workspace domain.
        type: bool
  name:
    description:
      - The name people see on the sign-in page.
      - Required when the object doesn't exist yet.
    type: str
  read_only:
    description:
      - Indicates that the identity provider is immutable and cannot be updated or deleted via the API.
    type: bool
  saml_certificate_set_id:
    description:
      - The UID of the SAML encryption certificate set assigned to this Identity Provider. Only present for
        SAML identity providers with encryption configured. Create a certificate set via POST to
        V(/identity_providers/{id}/saml_certificate).
    type: str
  scim_config:
    description:
      - The configuration settings for enabling a System for Cross-Domain Identity Management (SCIM) with the
        identity provider.
    type: dict
    suboptions:
      enabled:
        description:
          - A flag to enable or disable SCIM for the identity provider.
          - Cloudflare uses V(false) if you never set it.
        type: bool
      identity_update_behavior:
        description:
          - Indicates how a SCIM event updates a user identity used for policy evaluation. Use "automatic" to
            automatically update a user's identity and augment it with fields from the SCIM user resource. Use
            "reauth" to force re-authentication on group membership updates, user identity update will only
            occur after successful re-authentication. With "reauth" identities will not contain fields from
            the SCIM user resource. With "no_action" identities will not be changed by SCIM updates in any way
            and users will not be prompted to reauthenticate.
        type: str
        choices:
          - automatic
          - reauth
          - no_action
      seat_deprovision:
        description:
          - A flag to remove a user's seat in Zero Trust when they have been deprovisioned in the Identity
            Provider. This cannot be enabled unless user_deprovision is also enabled.
          - Cloudflare uses V(false) if you never set it.
        type: bool
      user_deprovision:
        description:
          - A flag to enable revoking a user's session in Access and Gateway when they have been deprovisioned
            in the Identity Provider.
          - Cloudflare uses V(false) if you never set it.
        type: bool
  type:
    description:
      - The kind of identity provider, which decides the settings you need in O(config).
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - onetimepin
      - azureAD
      - saml
      - centrify
      - facebook
      - github
      - google-apps
      - google
      - linkedin
      - oidc
      - duo
      - okta
      - onelogin
      - pingone
      - yandex
      - cloudflare
      - passkeys
  match_on:
    description:
      - The options that identify an existing identity provider when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
      - saml_certificate_set_id
      - type
    default:
      - name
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
      - Whether the identity provider should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - 'The API token needs the C(Access: Organizations, Identity Providers, and Groups Write) permission.'
seealso:
  - name: Cloudflare documentation for Access identity providers
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/integrations/identity-providers/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Sign in with Microsoft Entra ID
  talorh.cloudflare.zero_trust_access_identity_provider:
    account_id: Example Bank
    name: Entra ID
    type: azureAD
    config:
      client_id: 5e0f1d0c-3c55-4e16-9ee1-2b1d8f8b9c51
      client_secret: '{{ vault_entra_client_secret }}'
      directory_id: 0d2a1f0a-7a7c-4b5e-a7d0-4e0d5a0c1f11
      support_groups: true
    scim_config:
      enabled: true
      user_deprovision: true
      identity_update_behavior: automatic
    state: present
- name: Sign in with Okta
  talorh.cloudflare.zero_trust_access_identity_provider:
    account_id: Example Bank
    name: Okta
    type: okta
    config:
      client_id: 0oa1example2client3id
      client_secret: '{{ vault_okta_client_secret }}'
      okta_account: https://example.okta.com
    state: present
- name: Let people sign in with a code sent by email
  talorh.cloudflare.zero_trust_access_identity_provider:
    account_id: Example Bank
    name: Email code
    type: onetimepin
    config: {}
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
    config:
      description:
        - The settings of the identity provider.
      returned: when Cloudflare returns it
      type: dict
      contains:
        apps_domain:
          description:
            - Your companies TLD.
          returned: when Cloudflare returns it
          type: str
        attributes:
          description:
            - A list of SAML attribute names that will be added to your signed JWT token and can be used in
              SAML policy rules.
          returned: when Cloudflare returns it
          type: list
          elements: str
        auth_url:
          description:
            - The authorization_endpoint URL of your IdP.
          returned: when Cloudflare returns it
          type: str
        authorization_server_id:
          description:
            - Your okta authorization server id.
          returned: when Cloudflare returns it
          type: str
        centrify_account:
          description:
            - Your centrify account url.
          returned: when Cloudflare returns it
          type: str
        centrify_app_id:
          description:
            - Your centrify app id.
          returned: when Cloudflare returns it
          type: str
        certs_url:
          description:
            - The jwks_uri endpoint of your IdP to allow the IdP keys to sign the tokens.
          returned: when Cloudflare returns it
          type: str
        claims:
          description:
            - Custom claims.
          returned: when Cloudflare returns it
          type: list
          elements: str
        client_id:
          description:
            - Your OAuth Client ID.
            - The client ID from the Duo Generic OIDC Relying Party metadata.
          returned: when Cloudflare returns it
          type: str
        client_secret:
          description:
            - The client secret. Cloudflare never returns it.
          returned: when Cloudflare returns it
          type: str
        conditional_access_enabled:
          description:
            - Should Cloudflare try to load authentication contexts from your account.
          returned: when Cloudflare returns it
          type: bool
        directory_id:
          description:
            - Your Azure directory uuid.
          returned: when Cloudflare returns it
          type: str
        email_attribute_name:
          description:
            - The attribute name for email in the SAML response.
          returned: when Cloudflare returns it
          type: str
        email_claim_name:
          description:
            - The claim name for email in the id_token response.
          returned: when Cloudflare returns it
          type: str
        enable_encryption:
          description:
            - Enable SAML assertion encryption. When enabled, the Identity Provider will encrypt SAML
              assertions using the certificate from the assigned certificate set.
            - 'To enable encryption:'
          returned: when Cloudflare returns it
          type: bool
        force_authn:
          description:
            - Asks the IdP to reauthenticate the user for each SAML authentication request.
          returned: when Cloudflare returns it
          type: bool
        header_attributes:
          description:
            - Add a list of attribute names that will be returned in the response header from the Access
              callback.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            attribute_name:
              description:
                - Attribute name from the IDP.
              returned: when Cloudflare returns it
              type: str
            header_name:
              description:
                - Header that will be added on the request to the origin.
              returned: when Cloudflare returns it
              type: str
        idp_public_certs:
          description:
            - X509 certificate to verify the signature in the SAML authentication response. Mutually exclusive
              with V(metadata_url).
          returned: when Cloudflare returns it
          type: list
          elements: str
        issuer_url:
          description:
            - The issuer URL from the Duo Generic OIDC Relying Party metadata.
            - IdP Entity ID or Issuer URL.
          returned: when Cloudflare returns it
          type: str
        login_page_auto_prompt:
          description:
            - When enabled, the Access login page automatically prompts the user to authenticate with a
              passkey.
          returned: when Cloudflare returns it
          type: bool
        max_sso_url_length:
          description:
            - The maximum URL length the IdP accepts for the SSO redirect URL. When the constructed SSO URL
              would exceed this length, the RelayState is stored server-side and a short nonce is passed to
              the IdP instead. Set this if your IdP enforces a URL length limit.
          returned: when Cloudflare returns it
          type: int
        metadata_url:
          description:
            - HTTPS URL of the IdP's SAML metadata document from which Access reads the signing certificates
              used to verify SAML authentication responses. Mutually exclusive with V(idp_public_certs).
          returned: when Cloudflare returns it
          type: str
        okta_account:
          description:
            - Your okta account url.
          returned: when Cloudflare returns it
          type: str
        onelogin_account:
          description:
            - Your OneLogin account url.
          returned: when Cloudflare returns it
          type: str
        ping_env_id:
          description:
            - Your PingOne environment identifier.
          returned: when Cloudflare returns it
          type: str
        pkce_enabled:
          description:
            - Enable Proof Key for Code Exchange (PKCE).
          returned: when Cloudflare returns it
          type: bool
        prompt:
          description:
            - Indicates the type of user interaction that is required. prompt=login forces the user to enter
              their credentials on that request, negating single-sign on. prompt=none is the opposite. It
              ensures that the user isn't presented with any interactive prompt. If the request can't be
              completed silently by using single-sign on, the Microsoft identity platform returns an
              interaction_required error. prompt=select_account interrupts single sign-on providing account
              selection experience listing all the accounts either in session or any remembered account or an
              option to choose to use a different account altogether.
            - Configures the prompt behavior for Google authentication.
          returned: when Cloudflare returns it
          type: str
        redirect_url:
          description:
            - The redirect URL.
          returned: when Cloudflare returns it
          type: str
        restrict_to_account_members:
          description:
            - When enabled, only users who are members of your Cloudflare account can authenticate through
              this identity provider. When disabled, any user with a Cloudflare account can authenticate,
              subject to your Access policies.
          returned: when Cloudflare returns it
          type: bool
        scopes:
          description:
            - OAuth scopes.
          returned: when Cloudflare returns it
          type: list
          elements: str
        sign_request:
          description:
            - Sign the SAML authentication request with Access credentials. To verify the signature, use the
              public key from the Access certs endpoints.
          returned: when Cloudflare returns it
          type: bool
        sso_target_url:
          description:
            - URL to send the SAML authentication requests to.
          returned: when Cloudflare returns it
          type: str
        support_groups:
          description:
            - Should Cloudflare try to load groups from your account.
          returned: when Cloudflare returns it
          type: bool
        token_url:
          description:
            - The token_endpoint URL of your IdP. Updates that change its origin (scheme, host, or port)
              require client_secret in the request. Path-only changes do not require client_secret.
          returned: when Cloudflare returns it
          type: str
        use_login_hint:
          description:
            - Whether to use a previously authenticated Access email as a Google login hint when exactly one
              email matches the Workspace domain.
          returned: when Cloudflare returns it
          type: bool
    id:
      description:
        - UUID.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name people see on the sign-in page.
      returned: when Cloudflare returns it
      type: str
    read_only:
      description:
        - Indicates that the identity provider is immutable and cannot be updated or deleted via the API.
      returned: when Cloudflare returns it
      type: bool
    saml_certificate_set:
      description:
        - The SAML encryption certificate set details, including current and previous certificates. Only
          present for SAML identity providers with a certificate set assigned.
      returned: when Cloudflare returns it
      type: dict
      contains:
        created_at:
          description:
            - Timestamp when the certificate set was created.
          returned: when Cloudflare returns it
          type: str
        current_certificate:
          description:
            - The currently active certificate used for encrypting SAML assertions.
          returned: when Cloudflare returns it
          type: dict
          contains:
            is_current:
              description:
                - Indicates whether this is the currently active certificate.
              returned: when Cloudflare returns it
              type: bool
            not_after:
              description:
                - Certificate expiration date. Certificates are automatically rotated 30 days before
                  expiration.
              returned: when Cloudflare returns it
              type: str
            public_certificate:
              description:
                - PEM-encoded X.509 certificate containing the public key. Configure this certificate in your
                  external SAML Identity Provider to enable encryption.
              returned: when Cloudflare returns it
              type: str
            uid:
              description:
                - Unique identifier for the certificate.
              returned: when Cloudflare returns it
              type: str
        previous_certificate:
          description:
            - The previous certificate, maintained during rotation to ensure continuity. Null if no rotation
              has occurred. Mirrors the structure of V(saml_certificate).
          returned: when Cloudflare returns it
          type: str
        uid:
          description:
            - Unique identifier for the certificate set.
          returned: when Cloudflare returns it
          type: str
        updated_at:
          description:
            - Timestamp when the certificate set was last updated (e.g., during rotation).
          returned: when Cloudflare returns it
          type: str
    saml_certificate_set_id:
      description:
        - The UID of the SAML encryption certificate set assigned to this Identity Provider. Only present for
          SAML identity providers with encryption configured. Create a certificate set via POST to
          V(/identity_providers/{id}/saml_certificate).
      returned: when Cloudflare returns it
      type: str
    scim_config:
      description:
        - The configuration settings for enabling a System for Cross-Domain Identity Management (SCIM) with
          the identity provider.
      returned: when Cloudflare returns it
      type: dict
      contains:
        enabled:
          description:
            - A flag to enable or disable SCIM for the identity provider.
          returned: when Cloudflare returns it
          type: bool
        identity_update_behavior:
          description:
            - Indicates how a SCIM event updates a user identity used for policy evaluation. Use "automatic"
              to automatically update a user's identity and augment it with fields from the SCIM user
              resource. Use "reauth" to force re-authentication on group membership updates, user identity
              update will only occur after successful re-authentication. With "reauth" identities will not
              contain fields from the SCIM user resource. With "no_action" identities will not be changed by
              SCIM updates in any way and users will not be prompted to reauthenticate.
          returned: when Cloudflare returns it
          type: str
        scim_base_url:
          description:
            - The base URL of Cloudflare's SCIM V2.0 API endpoint.
          returned: when Cloudflare returns it
          type: str
        seat_deprovision:
          description:
            - A flag to remove a user's seat in Zero Trust when they have been deprovisioned in the Identity
              Provider. This cannot be enabled unless user_deprovision is also enabled.
          returned: when Cloudflare returns it
          type: bool
        secret:
          description:
            - A read-only token generated when the SCIM integration is enabled for the first time. It is
              redacted on subsequent requests. If you lose this you will need to refresh it at
              /access/identity_providers/:idpID/refresh_scim_secret.
          returned: when Cloudflare returns it
          type: str
        user_deprovision:
          description:
            - A flag to enable revoking a user's session in Access and Gateway when they have been
              deprovisioned in the Identity Provider.
          returned: when Cloudflare returns it
          type: bool
    type:
      description:
        - The kind of identity provider, which decides the settings you need in V(config).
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

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module

DEFINITION = {
    "name": "zero_trust_access_identity_provider",
    "fields": {
        "config": {
            "fields": {
                "apps_domain": {},
                "attributes": {"unordered": True},
                "auth_url": {},
                "authorization_server_id": {},
                "centrify_account": {},
                "centrify_app_id": {},
                "certs_url": {},
                "claims": {"unordered": True},
                "client_id": {},
                "client_secret": {"secret": True},
                "conditional_access_enabled": {},
                "directory_id": {},
                "email_attribute_name": {},
                "email_claim_name": {},
                "enable_encryption": {},
                "force_authn": {},
                "header_attributes": {"fields": {"attribute_name": {}, "header_name": {}}},
                "idp_public_certs": {},
                "issuer_url": {},
                "login_page_auto_prompt": {},
                "max_sso_url_length": {},
                "metadata_url": {},
                "okta_account": {},
                "onelogin_account": {},
                "ping_env_id": {},
                "pkce_enabled": {},
                "prompt": {"nocase": True},
                "restrict_to_account_members": {},
                "scopes": {"unordered": True},
                "sign_request": {},
                "sso_target_url": {},
                "support_groups": {},
                "token_url": {},
                "use_login_hint": {},
            }
        },
        "name": {},
        "read_only": {"hidden": True},
        "saml_certificate_set_id": {},
        "scim_config": {
            "fields": {
                "enabled": {},
                "identity_update_behavior": {"nocase": True},
                "seat_deprovision": {},
                "user_deprovision": {},
            }
        },
        "type": {"nocase": True},
    },
    "create": ["POST", "/{scope}/access/identity_providers"],
    "read": ["GET", "/{scope}/access/identity_providers/{id}"],
    "update": ["PUT", "/{scope}/access/identity_providers/{id}"],
    "delete": ["DELETE", "/{scope}/access/identity_providers/{id}"],
    "list": "/{scope}/access/identity_providers",
    "match": ["name"],
    "required": ["config", "name", "type"],
    "immutable": ["type"],
}

ARGUMENT_SPEC = {
    "account_id": dict(type="str"),
    "zone_id": dict(type="str"),
    "id": dict(type="str"),
    "config": dict(
        type="dict",
        options={
            "apps_domain": dict(type="str"),
            "attributes": dict(type="list", elements="str"),
            "auth_url": dict(type="str"),
            "authorization_server_id": dict(type="str"),
            "centrify_account": dict(type="str"),
            "centrify_app_id": dict(type="str"),
            "certs_url": dict(type="str"),
            "claims": dict(type="list", elements="str"),
            "client_id": dict(type="str"),
            "client_secret": dict(type="str", no_log=True),
            "conditional_access_enabled": dict(type="bool"),
            "directory_id": dict(type="str"),
            "email_attribute_name": dict(type="str"),
            "email_claim_name": dict(type="str"),
            "enable_encryption": dict(type="bool"),
            "force_authn": dict(type="bool"),
            "header_attributes": dict(
                type="list",
                elements="dict",
                options={
                    "attribute_name": dict(type="str"),
                    "header_name": dict(type="str"),
                },
            ),
            "idp_public_certs": dict(type="list", elements="str"),
            "issuer_url": dict(type="str"),
            "login_page_auto_prompt": dict(type="bool"),
            "max_sso_url_length": dict(type="int"),
            "metadata_url": dict(type="str"),
            "okta_account": dict(type="str"),
            "onelogin_account": dict(type="str"),
            "ping_env_id": dict(type="str"),
            "pkce_enabled": dict(type="bool"),
            "prompt": dict(type="str", choices=["login", "select_account", "none", "consent"]),
            "restrict_to_account_members": dict(type="bool"),
            "scopes": dict(type="list", elements="str"),
            "sign_request": dict(type="bool"),
            "sso_target_url": dict(type="str"),
            "support_groups": dict(type="bool"),
            "token_url": dict(type="str", no_log=False),
            "use_login_hint": dict(type="bool"),
        },
    ),
    "name": dict(type="str"),
    "read_only": dict(type="bool"),
    "saml_certificate_set_id": dict(type="str"),
    "scim_config": dict(
        type="dict",
        options={
            "enabled": dict(type="bool"),
            "identity_update_behavior": dict(type="str", choices=["automatic", "reauth", "no_action"]),
            "seat_deprovision": dict(type="bool"),
            "user_deprovision": dict(type="bool"),
        },
    ),
    "type": dict(
        type="str",
        choices=[
            "onetimepin",
            "azureAD",
            "saml",
            "centrify",
            "facebook",
            "github",
            "google-apps",
            "google",
            "linkedin",
            "oidc",
            "duo",
            "okta",
            "onelogin",
            "pingone",
            "yandex",
            "cloudflare",
            "passkeys",
        ],
    ),
    "match_on": dict(
        type="list", elements="str", choices=["name", "saml_certificate_set_id", "type"], default=["name"]
    ),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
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
