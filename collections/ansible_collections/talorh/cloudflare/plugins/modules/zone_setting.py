#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zone_setting
short_description: Configure Cloudflare zone settings
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Changes one setting of a zone, such as the SSL mode, minimum TLS version or HTTP/3.
  - The value's type depends on the setting.
extends_documentation_fragment:
  - talorh.cloudflare.auth
  - talorh.cloudflare.attributes
options:
  zone_id:
    description:
      - The ID or name of the zone.
      - If you leave it out, the module uses the E(CLOUDFLARE_ZONE_ID) environment variable.
    type: str
    required: true
  setting_id:
    description:
      - The name of the setting, such as V(ssl), V(min_tls_version), V(always_use_https) or
        V(security_header).
    type: str
    required: true
  enabled:
    description:
      - Only used by V(ssl_recommender), which takes this instead of O(value).
    type: bool
  value:
    description:
      - The setting's value. Quote V(on) and V(off), because YAML reads them as true and false.
    type: raw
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
notes:
  - Settings that a zone's plan doesn't include can be read but not changed.
  - The API token needs the C(Zone Settings Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for zone settings
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/fundamentals/reference/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Encrypt traffic to the origin and check its certificate
  talorh.cloudflare.zone_setting:
    zone_id: example.com
    setting_id: ssl
    value: strict
- name: Refuse old TLS versions
  talorh.cloudflare.zone_setting:
    zone_id: example.com
    setting_id: min_tls_version
    value: '1.2'
- name: Send HTTP visitors to HTTPS
  talorh.cloudflare.zone_setting:
    zone_id: example.com
    setting_id: always_use_https
    value: "on"
- name: Turn on HSTS for a year
  talorh.cloudflare.zone_setting:
    zone_id: example.com
    setting_id: security_header
    value:
      strict_transport_security:
        enabled: true
        max_age: 31536000
        include_subdomains: true
        preload: false
        nosniff: true
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - The settings after the module ran.
  returned: success
  type: dict
  contains:
    editable:
      description:
        - 'For V(id: 0rtt) or V(id: advanced_ddos) or V(id: always_online) or V(id: always_use_https) or V(id:
          automatic_https_rewrites) or V(id: brotli) or V(id: browser_cache_ttl) or V(id: browser_check) or
          V(id: cache_level) or V(id: challenge_ttl) or V(id: china_network_enabled) or V(id:
          content_converter) or V(id: ciphers) or V(id: cname_flattening) or V(id: development_mode) or V(id:
          early_hints) or V(id: edge_cache_ttl) or V(id: email_obfuscation) or V(id: h2_prioritization) or
          V(id: hotlink_protection) or V(id: http2) or V(id: http3) or V(id: image_resizing) or V(id:
          ip_geolocation) or V(id: ipv6) or V(id: max_upload) or V(id: min_tls_version) or V(id: mirage) or
          V(id: nel) or V(id: opportunistic_encryption) or V(id: opportunistic_onion) or V(id:
          orange_to_orange) or V(id: origin_error_page_pass_thru) or V(id: polish) or V(id: prefetch_preload)
          or V(id: pre_render) or V(id: privacy_pass) or V(id: proxy_read_timeout) or V(id: pseudo_ipv4) or
          V(id: redirects_for_ai_training) or V(id: replace_insecure_js) or V(id: response_buffering) or V(id:
          rocket_loader) or V(id: automatic_platform_optimization) or V(id: search_for_agents) or V(id:
          security_header) or V(id: security_level) or V(id: server_side_exclude) or V(id: sha1_support) or
          V(id: sort_query_string_for_cache) or V(id: ssl) or V(id: tls_1_2_only) or V(id: tls_1_3) or V(id:
          tls_client_auth) or V(id: transformations) or V(id: transformations_allowed_origins) or V(id:
          true_client_ip_header) or V(id: waf) or V(id: webmcp_enabled) or V(id: webmcp_mcp_url) or V(id:
          webmcp_packs) or V(id: webp) or V(id: avif) or V(id: websockets): Whether or not this setting can be
          modified for this zone (based on your Cloudflare plan level).'
      returned: when Cloudflare returns it
      type: bool
    enabled:
      description:
        - Only used by V(ssl_recommender), which takes this instead of V(value).
      returned: when Cloudflare returns it
      type: bool
    modified_on:
      description:
        - 'For V(id: 0rtt) or V(id: advanced_ddos) or V(id: always_online) or V(id: always_use_https) or V(id:
          automatic_https_rewrites) or V(id: brotli) or V(id: browser_cache_ttl) or V(id: browser_check) or
          V(id: cache_level) or V(id: challenge_ttl) or V(id: china_network_enabled) or V(id:
          content_converter) or V(id: ciphers) or V(id: cname_flattening) or V(id: development_mode) or V(id:
          early_hints) or V(id: edge_cache_ttl) or V(id: email_obfuscation) or V(id: h2_prioritization) or
          V(id: hotlink_protection) or V(id: http2) or V(id: http3) or V(id: image_resizing) or V(id:
          ip_geolocation) or V(id: ipv6) or V(id: max_upload) or V(id: min_tls_version) or V(id: mirage) or
          V(id: nel) or V(id: opportunistic_encryption) or V(id: opportunistic_onion) or V(id:
          orange_to_orange) or V(id: origin_error_page_pass_thru) or V(id: polish) or V(id: prefetch_preload)
          or V(id: pre_render) or V(id: privacy_pass) or V(id: proxy_read_timeout) or V(id: pseudo_ipv4) or
          V(id: redirects_for_ai_training) or V(id: replace_insecure_js) or V(id: response_buffering) or V(id:
          rocket_loader) or V(id: automatic_platform_optimization) or V(id: search_for_agents) or V(id:
          security_header) or V(id: security_level) or V(id: server_side_exclude) or V(id: sha1_support) or
          V(id: sort_query_string_for_cache) or V(id: ssl) or V(id: tls_1_2_only) or V(id: tls_1_3) or V(id:
          tls_client_auth) or V(id: transformations) or V(id: transformations_allowed_origins) or V(id:
          true_client_ip_header) or V(id: waf) or V(id: webmcp_enabled) or V(id: webmcp_mcp_url) or V(id:
          webmcp_packs) or V(id: webp) or V(id: avif) or V(id: websockets): last time this setting was
          modified.'
        - 'For V(id: aegis) or V(id: origin_h2_max_streams) or V(id: origin_max_http_version): Last time this
          setting was modified.'
      returned: when Cloudflare returns it
      type: str
    time_remaining:
      description:
        - 'For V(id: development_mode): Value of the zone setting. Notes: The interval (in seconds) from when
          development mode expires (positive integer) or last expired (negative integer) for the domain. If
          development mode has never been enabled, this value is false.'
      returned: when Cloudflare returns it
      type: float
    value:
      description:
        - The setting's value. Quote V(on) and V(off), because YAML reads them as true and false.
      returned: when Cloudflare returns it
      type: raw
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zone_setting",
    "fields": {"enabled": {"hidden": True}, "value": {}},
    "create": ["PATCH", "/zones/{zone_id}/settings/{setting_id}"],
    "read": ["GET", "/zones/{zone_id}/settings/{setting_id}"],
    "update": ["PATCH", "/zones/{zone_id}/settings/{setting_id}"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "setting_id": dict(type="str", required=True),
    "enabled": dict(type="bool"),
    "value": dict(type="raw"),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
