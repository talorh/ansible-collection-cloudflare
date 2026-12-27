#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_gateway_settings
short_description: Configure Cloudflare Gateway settings
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Changes account-wide Gateway settings, such as TLS inspection, antivirus scanning and the block page.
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
  settings:
    description:
      - The settings to change.
      - Required.
    type: dict
    suboptions:
      activity_log:
        description:
          - Specify activity log settings.
        type: dict
        suboptions:
          enabled:
            description:
              - Specify whether to log activity.
            type: bool
      antivirus:
        description:
          - Specify anti-virus settings.
        type: dict
        suboptions:
          enabled_download_phase:
            description:
              - Specify whether to enable anti-virus scanning on downloads.
            type: bool
          enabled_upload_phase:
            description:
              - Specify whether to enable anti-virus scanning on uploads.
            type: bool
          fail_closed:
            description:
              - Specify whether to block requests for unscannable files.
            type: bool
          notification_settings:
            description:
              - Configure the message the user's device shows during an antivirus scan.
            type: dict
            suboptions:
              enabled:
                description:
                  - Specify whether to enable notifications.
                type: bool
              include_context:
                description:
                  - Specify whether to include context information as query parameters.
                type: bool
              msg:
                description:
                  - Specify the message to show in the notification.
                type: str
              support_url:
                description:
                  - Specify a URL that directs users to more information. If unset, the notification opens a
                    block page.
                type: str
      block_page:
        description:
          - Specify block page layout settings.
        type: dict
        suboptions:
          background_color:
            description:
              - Specify the block page background color in V(#rrggbb) format when the mode is
                customized_block_page.
            type: str
          enabled:
            description:
              - Specify whether to enable the custom block page.
            type: bool
          footer_text:
            description:
              - Specify the block page footer text when the mode is customized_block_page.
            type: str
          header_text:
            description:
              - Specify the block page header text when the mode is customized_block_page.
            type: str
          include_context:
            description:
              - Specify whether to append context to target_uri as query parameters. This applies only when
                the mode is redirect_uri.
            type: bool
          logo_path:
            description:
              - Specify the full URL to the logo file when the mode is customized_block_page.
            type: str
          mailto_address:
            description:
              - Specify the admin email for users to contact when the mode is customized_block_page.
            type: str
          mailto_subject:
            description:
              - Specify the subject line for emails created from the block page when the mode is
                customized_block_page.
            type: str
          mode:
            description:
              - Specify whether to redirect users to a Cloudflare-hosted block page or a customer-provided
                URI.
            type: str
            choices:
              - ''
              - customized_block_page
              - redirect_uri
          name:
            description:
              - Specify the block page title when the mode is customized_block_page.
            type: str
          suppress_footer:
            description:
              - Specify whether to suppress detailed information at the bottom of the block page when the mode
                is customized_block_page.
            type: bool
          target_uri:
            description:
              - Specify the URI to redirect users to when the mode is redirect_uri.
            type: str
      body_scanning:
        description:
          - Specify the DLP inspection mode.
        type: dict
        suboptions:
          inspection_mode:
            description:
              - Specify the inspection mode as either V(deep) or V(shallow).
            type: str
            choices:
              - deep
              - shallow
      browser_isolation:
        description:
          - Specify Clientless Browser Isolation settings.
        type: dict
        suboptions:
          non_identity_enabled:
            description:
              - Specify whether to enable non-identity onramp support for Browser Isolation.
            type: bool
          url_browser_isolation_enabled:
            description:
              - Specify whether to enable Clientless Browser Isolation.
            type: bool
      certificate:
        description:
          - Specify certificate settings for Gateway TLS interception. If unset, the Cloudflare Root CA
            handles interception.
        type: dict
        suboptions:
          id:
            description:
              - Specify the UUID of the certificate used for interception. Ensure the certificate is available
                at the edge(previously called 'active'). A nil UUID directs Cloudflare to use the Root CA.
            type: str
            required: true
      custom_certificate:
        description:
          - Specify custom certificate settings for BYO-PKI. This field is deprecated; use
            O(settings.certificate) instead.
          - Deprecated by Cloudflare. This attribute is deprecated.
        type: dict
        suboptions:
          enabled:
            description:
              - Specify whether to enable a custom certificate authority for signing Gateway traffic.
            type: bool
            required: true
          id:
            description:
              - Specify the UUID of the certificate (ID from MTLS certificate store).
            type: str
      extended_email_matching:
        description:
          - Configures user email settings for firewall policies. When you enable this, the system
            standardizes email addresses in the identity portion of the rule to match extended email variants
            in firewall policies. When you disable this setting, the system matches email addresses exactly as
            you provide them. Enable this setting if your email uses V(.) or V(+) modifiers.
        type: dict
        suboptions:
          enabled:
            description:
              - Specify whether to match all variants of user emails (with + or . modifiers) used as criteria
                in Firewall policies.
            type: bool
      fips:
        description:
          - Specify FIPS settings.
        type: dict
        suboptions:
          tls:
            description:
              - Enforce cipher suites and TLS versions compliant with FIPS 140-2.
            type: bool
      host_selector:
        description:
          - Enable host selection in egress policies.
        type: dict
        suboptions:
          enabled:
            description:
              - Specify whether to enable filtering via hosts for egress policies.
            type: bool
      inspection:
        description:
          - Define the proxy inspection mode.
        type: dict
        suboptions:
          mode:
            description:
              - 'Define the proxy inspection mode. 1. static: Gateway applies static inspection to HTTP on
                TCP(80). With TLS decryption on, Gateway inspects HTTPS traffic on TCP(443) and UDP(443). 2.
                dynamic: Gateway applies protocol detection to inspect HTTP and HTTPS traffic on any port. TLS
                decryption must remain on to inspect HTTPS traffic.'
            type: str
            choices:
              - static
              - dynamic
      max_ttl_secs:
        description:
          - Account-level cap on DNS response TTLs, in seconds. Gateway rewrites DNS responses so returned
            record TTLs do not exceed this value. Null means no cap. Each DNS location can inherit, override,
            or disable it through the location V(max_ttl) setting.
          - Between 60 and 36000.
        type: int
      protocol_detection:
        description:
          - Specify whether to detect protocols from the initial bytes of client traffic.
        type: dict
        suboptions:
          enabled:
            description:
              - Specify whether to detect protocols from the initial bytes of client traffic.
            type: bool
      regions:
        description:
          - Specify per-region TLS interception and certificate settings for Gateway, keyed by Data
            Localization Suite region key. Relies on the Zero Trust account region setting (V(GET)/V(PUT
            /accounts/{account_id}/zerotrust/region)) - the account must select a region before Gateway
            applies these settings for it.
          - Each key is a name you choose. Each value is a dictionary with these keys.
          - C(certificate) - Specify certificate settings for Gateway TLS interception. If unset, the
            Cloudflare Root CA handles interception.
          - C(tls_decrypt) - Specify whether to inspect encrypted HTTP traffic.
        type: dict
      sandbox:
        description:
          - Specify whether to enable the sandbox.
        type: dict
        suboptions:
          enabled:
            description:
              - Specify whether to enable the sandbox.
            type: bool
          fallback_action:
            description:
              - Specify the action to take when the system cannot scan the file.
            type: str
            choices:
              - allow
              - block
      tls_decrypt:
        description:
          - Specify whether to inspect encrypted HTTP traffic.
        type: dict
        suboptions:
          enabled:
            description:
              - Specify whether to inspect encrypted HTTP traffic.
            type: bool
notes:
  - The API token needs the C(Zero Trust Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for Gateway settings
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/traffic-controls/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Inspect HTTPS traffic and scan downloads
  talorh.cloudflare.zero_trust_gateway_settings:
    account_id: Example Bank
    settings:
      tls_decrypt:
        enabled: true
      antivirus:
        enabled_download_phase: true
        enabled_upload_phase: true
        fail_closed: false
      activity_log:
        enabled: true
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
        - Specify the Cloudflare account identifier.
      returned: when Cloudflare returns it
      type: str
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    settings:
      description:
        - The settings to change.
      returned: when Cloudflare returns it
      type: dict
      contains:
        activity_log:
          description:
            - Specify activity log settings.
          returned: when Cloudflare returns it
          type: dict
          contains:
            enabled:
              description:
                - Specify whether to log activity.
              returned: when Cloudflare returns it
              type: bool
        antivirus:
          description:
            - Specify anti-virus settings.
          returned: when Cloudflare returns it
          type: dict
          contains:
            enabled_download_phase:
              description:
                - Specify whether to enable anti-virus scanning on downloads.
              returned: when Cloudflare returns it
              type: bool
            enabled_upload_phase:
              description:
                - Specify whether to enable anti-virus scanning on uploads.
              returned: when Cloudflare returns it
              type: bool
            fail_closed:
              description:
                - Specify whether to block requests for unscannable files.
              returned: when Cloudflare returns it
              type: bool
            notification_settings:
              description:
                - Configure the message the user's device shows during an antivirus scan.
              returned: when Cloudflare returns it
              type: dict
              contains:
                enabled:
                  description:
                    - Specify whether to enable notifications.
                  returned: when Cloudflare returns it
                  type: bool
                include_context:
                  description:
                    - Specify whether to include context information as query parameters.
                  returned: when Cloudflare returns it
                  type: bool
                msg:
                  description:
                    - Specify the message to show in the notification.
                  returned: when Cloudflare returns it
                  type: str
                support_url:
                  description:
                    - Specify a URL that directs users to more information. If unset, the notification opens a
                      block page.
                  returned: when Cloudflare returns it
                  type: str
        block_page:
          description:
            - Specify block page layout settings.
          returned: when Cloudflare returns it
          type: dict
          contains:
            background_color:
              description:
                - Specify the block page background color in V(#rrggbb) format when the mode is
                  customized_block_page.
              returned: when Cloudflare returns it
              type: str
            enabled:
              description:
                - Specify whether to enable the custom block page.
              returned: when Cloudflare returns it
              type: bool
            footer_text:
              description:
                - Specify the block page footer text when the mode is customized_block_page.
              returned: when Cloudflare returns it
              type: str
            header_text:
              description:
                - Specify the block page header text when the mode is customized_block_page.
              returned: when Cloudflare returns it
              type: str
            include_context:
              description:
                - Specify whether to append context to target_uri as query parameters. This applies only when
                  the mode is redirect_uri.
              returned: when Cloudflare returns it
              type: bool
            logo_path:
              description:
                - Specify the full URL to the logo file when the mode is customized_block_page.
              returned: when Cloudflare returns it
              type: str
            mailto_address:
              description:
                - Specify the admin email for users to contact when the mode is customized_block_page.
              returned: when Cloudflare returns it
              type: str
            mailto_subject:
              description:
                - Specify the subject line for emails created from the block page when the mode is
                  customized_block_page.
              returned: when Cloudflare returns it
              type: str
            mode:
              description:
                - Specify whether to redirect users to a Cloudflare-hosted block page or a customer-provided
                  URI.
              returned: when Cloudflare returns it
              type: str
            name:
              description:
                - Specify the block page title when the mode is customized_block_page.
              returned: when Cloudflare returns it
              type: str
            suppress_footer:
              description:
                - Specify whether to suppress detailed information at the bottom of the block page when the
                  mode is customized_block_page.
              returned: when Cloudflare returns it
              type: bool
            target_uri:
              description:
                - Specify the URI to redirect users to when the mode is redirect_uri.
              returned: when Cloudflare returns it
              type: str
        body_scanning:
          description:
            - Specify the DLP inspection mode.
          returned: when Cloudflare returns it
          type: dict
          contains:
            inspection_mode:
              description:
                - Specify the inspection mode as either V(deep) or V(shallow).
              returned: when Cloudflare returns it
              type: str
        browser_isolation:
          description:
            - Specify Clientless Browser Isolation settings.
          returned: when Cloudflare returns it
          type: dict
          contains:
            non_identity_enabled:
              description:
                - Specify whether to enable non-identity onramp support for Browser Isolation.
              returned: when Cloudflare returns it
              type: bool
            url_browser_isolation_enabled:
              description:
                - Specify whether to enable Clientless Browser Isolation.
              returned: when Cloudflare returns it
              type: bool
        certificate:
          description:
            - Specify certificate settings for Gateway TLS interception. If unset, the Cloudflare Root CA
              handles interception.
          returned: when Cloudflare returns it
          type: dict
          contains:
            id:
              description:
                - Specify the UUID of the certificate used for interception. Ensure the certificate is
                  available at the edge(previously called 'active'). A nil UUID directs Cloudflare to use the
                  Root CA.
              returned: when Cloudflare returns it
              type: str
        custom_certificate:
          description:
            - Specify custom certificate settings for BYO-PKI. This field is deprecated; use V(certificate)
              instead.
          returned: when Cloudflare returns it
          type: dict
          contains:
            enabled:
              description:
                - Specify whether to enable a custom certificate authority for signing Gateway traffic.
              returned: when Cloudflare returns it
              type: bool
            id:
              description:
                - Specify the UUID of the certificate (ID from MTLS certificate store).
              returned: when Cloudflare returns it
              type: str
        extended_email_matching:
          description:
            - Configures user email settings for firewall policies. When you enable this, the system
              standardizes email addresses in the identity portion of the rule to match extended email
              variants in firewall policies. When you disable this setting, the system matches email addresses
              exactly as you provide them. Enable this setting if your email uses V(.) or V(+) modifiers.
          returned: when Cloudflare returns it
          type: dict
          contains:
            enabled:
              description:
                - Specify whether to match all variants of user emails (with + or . modifiers) used as
                  criteria in Firewall policies.
              returned: when Cloudflare returns it
              type: bool
            read_only:
              description:
                - Indicate that this setting was shared via the Orgs API and read only for the current
                  account.
              returned: when Cloudflare returns it
              type: bool
            source_account:
              description:
                - Indicate the account tag of the account that shared this setting.
              returned: when Cloudflare returns it
              type: str
            version:
              description:
                - Indicate the version number of the setting.
              returned: when Cloudflare returns it
              type: int
        fips:
          description:
            - Specify FIPS settings.
          returned: when Cloudflare returns it
          type: dict
          contains:
            tls:
              description:
                - Enforce cipher suites and TLS versions compliant with FIPS 140-2.
              returned: when Cloudflare returns it
              type: bool
        host_selector:
          description:
            - Enable host selection in egress policies.
          returned: when Cloudflare returns it
          type: dict
          contains:
            enabled:
              description:
                - Specify whether to enable filtering via hosts for egress policies.
              returned: when Cloudflare returns it
              type: bool
        inspection:
          description:
            - Define the proxy inspection mode.
          returned: when Cloudflare returns it
          type: dict
          contains:
            mode:
              description:
                - 'Define the proxy inspection mode. 1. static: Gateway applies static inspection to HTTP on
                  TCP(80). With TLS decryption on, Gateway inspects HTTPS traffic on TCP(443) and UDP(443). 2.
                  dynamic: Gateway applies protocol detection to inspect HTTP and HTTPS traffic on any port.
                  TLS decryption must remain on to inspect HTTPS traffic.'
              returned: when Cloudflare returns it
              type: str
        max_ttl_secs:
          description:
            - Account-level cap on DNS response TTLs, in seconds. Gateway rewrites DNS responses so returned
              record TTLs do not exceed this value. Null means no cap. Each DNS location can inherit,
              override, or disable it through the location V(max_ttl) setting.
          returned: when Cloudflare returns it
          type: int
        protocol_detection:
          description:
            - Specify whether to detect protocols from the initial bytes of client traffic.
          returned: when Cloudflare returns it
          type: dict
          contains:
            enabled:
              description:
                - Specify whether to detect protocols from the initial bytes of client traffic.
              returned: when Cloudflare returns it
              type: bool
        regions:
          description:
            - Specify per-region TLS interception and certificate settings for Gateway, keyed by Data
              Localization Suite region key. Relies on the Zero Trust account region setting (V(GET)/V(PUT
              /accounts/{account_id}/zerotrust/region)) - the account must select a region before Gateway
              applies these settings for it.
          returned: when Cloudflare returns it
          type: dict
        sandbox:
          description:
            - Specify whether to enable the sandbox.
          returned: when Cloudflare returns it
          type: dict
          contains:
            enabled:
              description:
                - Specify whether to enable the sandbox.
              returned: when Cloudflare returns it
              type: bool
            fallback_action:
              description:
                - Specify the action to take when the system cannot scan the file.
              returned: when Cloudflare returns it
              type: str
        tls_decrypt:
          description:
            - Specify whether to inspect encrypted HTTP traffic.
          returned: when Cloudflare returns it
          type: dict
          contains:
            enabled:
              description:
                - Specify whether to inspect encrypted HTTP traffic.
              returned: when Cloudflare returns it
              type: bool
    updated_at:
      description:
        - The updated at.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_gateway_settings",
    "fields": {
        "settings": {
            "fields": {
                "activity_log": {"fields": {"enabled": {}}},
                "antivirus": {
                    "fields": {
                        "enabled_download_phase": {},
                        "enabled_upload_phase": {},
                        "fail_closed": {},
                        "notification_settings": {
                            "fields": {"enabled": {}, "include_context": {}, "msg": {}, "support_url": {}}
                        },
                    }
                },
                "block_page": {
                    "fields": {
                        "background_color": {},
                        "enabled": {},
                        "footer_text": {},
                        "header_text": {},
                        "include_context": {},
                        "logo_path": {},
                        "mailto_address": {},
                        "mailto_subject": {},
                        "mode": {"nocase": True},
                        "name": {},
                        "suppress_footer": {},
                        "target_uri": {},
                    }
                },
                "body_scanning": {"fields": {"inspection_mode": {"nocase": True}}},
                "browser_isolation": {"fields": {"non_identity_enabled": {}, "url_browser_isolation_enabled": {}}},
                "certificate": {"fields": {"id": {}}},
                "custom_certificate": {"fields": {"enabled": {}, "id": {}}},
                "extended_email_matching": {"fields": {"enabled": {}}},
                "fips": {"fields": {"tls": {}}},
                "host_selector": {"fields": {"enabled": {}}},
                "inspection": {"fields": {"mode": {"nocase": True}}},
                "max_ttl_secs": {},
                "protocol_detection": {"fields": {"enabled": {}}},
                "regions": {
                    "map": True,
                    "fields": {"certificate": {"fields": {"id": {}}}, "tls_decrypt": {"fields": {"enabled": {}}}},
                },
                "sandbox": {"fields": {"enabled": {}, "fallback_action": {"nocase": True}}},
                "tls_decrypt": {"fields": {"enabled": {}}},
            }
        }
    },
    "create": ["PUT", "/accounts/{account_id}/gateway/configuration"],
    "read": ["GET", "/accounts/{account_id}/gateway/configuration"],
    "update": ["PUT", "/accounts/{account_id}/gateway/configuration"],
    "required": ["settings"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "settings": dict(
        type="dict",
        options={
            "activity_log": dict(
                type="dict",
                options={
                    "enabled": dict(type="bool"),
                },
            ),
            "antivirus": dict(
                type="dict",
                options={
                    "enabled_download_phase": dict(type="bool"),
                    "enabled_upload_phase": dict(type="bool"),
                    "fail_closed": dict(type="bool"),
                    "notification_settings": dict(
                        type="dict",
                        options={
                            "enabled": dict(type="bool"),
                            "include_context": dict(type="bool"),
                            "msg": dict(type="str"),
                            "support_url": dict(type="str"),
                        },
                    ),
                },
            ),
            "block_page": dict(
                type="dict",
                options={
                    "background_color": dict(type="str"),
                    "enabled": dict(type="bool"),
                    "footer_text": dict(type="str"),
                    "header_text": dict(type="str"),
                    "include_context": dict(type="bool"),
                    "logo_path": dict(type="str"),
                    "mailto_address": dict(type="str"),
                    "mailto_subject": dict(type="str"),
                    "mode": dict(type="str", choices=["", "customized_block_page", "redirect_uri"]),
                    "name": dict(type="str"),
                    "suppress_footer": dict(type="bool"),
                    "target_uri": dict(type="str"),
                },
            ),
            "body_scanning": dict(
                type="dict",
                options={
                    "inspection_mode": dict(type="str", choices=["deep", "shallow"]),
                },
            ),
            "browser_isolation": dict(
                type="dict",
                options={
                    "non_identity_enabled": dict(type="bool"),
                    "url_browser_isolation_enabled": dict(type="bool"),
                },
            ),
            "certificate": dict(
                type="dict",
                options={
                    "id": dict(type="str", required=True),
                },
            ),
            "custom_certificate": dict(
                type="dict",
                options={
                    "enabled": dict(type="bool", required=True),
                    "id": dict(type="str"),
                },
            ),
            "extended_email_matching": dict(
                type="dict",
                options={
                    "enabled": dict(type="bool"),
                },
            ),
            "fips": dict(
                type="dict",
                options={
                    "tls": dict(type="bool"),
                },
            ),
            "host_selector": dict(
                type="dict",
                options={
                    "enabled": dict(type="bool"),
                },
            ),
            "inspection": dict(
                type="dict",
                options={
                    "mode": dict(type="str", choices=["static", "dynamic"]),
                },
            ),
            "max_ttl_secs": dict(type="int"),
            "protocol_detection": dict(
                type="dict",
                options={
                    "enabled": dict(type="bool"),
                },
            ),
            "regions": dict(type="dict"),
            "sandbox": dict(
                type="dict",
                options={
                    "enabled": dict(type="bool"),
                    "fallback_action": dict(type="str", choices=["allow", "block"]),
                },
            ),
            "tls_decrypt": dict(
                type="dict",
                options={
                    "enabled": dict(type="bool"),
                },
            ),
        },
    ),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
