#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_device_settings
short_description: Configure Cloudflare device settings
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Changes the settings that apply to every device, such as inspecting traffic with Gateway.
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
  disable_for_time:
    description:
      - Sets the time limit, in seconds, that a user can use an override code to bypass WARP.
    type: float
  external_emergency_signal_enabled:
    description:
      - Controls whether the external emergency disconnect feature is enabled.
    type: bool
  external_emergency_signal_fingerprint:
    description:
      - The SHA256 fingerprint (64 hexadecimal characters) of the HTTPS server certificate for the
        external_emergency_signal_url. If provided, the WARP client will use this value to verify the server's
        identity. The device will ignore any response if the server's certificate fingerprint does not exactly
        match this value.
    type: str
  external_emergency_signal_interval:
    description:
      - The interval at which the WARP client fetches the emergency disconnect signal, formatted as a duration
        string (e.g., "5m", "2m30s", "1h"). Minimum 30 seconds.
    type: str
  external_emergency_signal_url:
    description:
      - The HTTPS URL from which to fetch the emergency disconnect signal. Must use HTTPS and have an IPv4 or
        IPv6 address as the host.
    type: str
  gateway_proxy_enabled:
    description:
      - Whether Gateway inspects TCP traffic from devices.
    type: bool
  gateway_udp_proxy_enabled:
    description:
      - Whether Gateway inspects UDP traffic from devices.
    type: bool
  root_certificate_installation_enabled:
    description:
      - Whether the client installs the certificate that Gateway inspects HTTPS traffic with.
    type: bool
  use_zt_virtual_ip:
    description:
      - Enable using CGNAT virtual IPv4.
    type: bool
notes:
  - The API token needs the C(Zero Trust Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for device settings
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Inspect all traffic from devices
  talorh.cloudflare.zero_trust_device_settings:
    account_id: Example Bank
    gateway_proxy_enabled: true
    gateway_udp_proxy_enabled: true
    root_certificate_installation_enabled: true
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
        - The account ID.
      returned: when Cloudflare returns it
      type: str
    disable_for_time:
      description:
        - Sets the time limit, in seconds, that a user can use an override code to bypass WARP.
      returned: when Cloudflare returns it
      type: float
    external_emergency_signal_enabled:
      description:
        - Controls whether the external emergency disconnect feature is enabled.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    external_emergency_signal_fingerprint:
      description:
        - The SHA256 fingerprint (64 hexadecimal characters) of the HTTPS server certificate for the
          external_emergency_signal_url. If provided, the WARP client will use this value to verify the
          server's identity. The device will ignore any response if the server's certificate fingerprint does
          not exactly match this value.
      returned: when Cloudflare returns it
      type: str
      sample: abcd1234567890abcd1234567890abcd1234567890abcd1234567890abcd1234
    external_emergency_signal_interval:
      description:
        - The interval at which the WARP client fetches the emergency disconnect signal, formatted as a
          duration string (e.g., "5m", "2m30s", "1h"). Minimum 30 seconds.
      returned: when Cloudflare returns it
      type: str
      sample: 5m
    external_emergency_signal_url:
      description:
        - The HTTPS URL from which to fetch the emergency disconnect signal. Must use HTTPS and have an IPv4
          or IPv6 address as the host.
      returned: when Cloudflare returns it
      type: str
      sample: https://192.0.2.1/signal
    gateway_proxy_enabled:
      description:
        - Whether Gateway inspects TCP traffic from devices.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    gateway_udp_proxy_enabled:
      description:
        - Whether Gateway inspects UDP traffic from devices.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    root_certificate_installation_enabled:
      description:
        - Whether the client installs the certificate that Gateway inspects HTTPS traffic with.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    use_zt_virtual_ip:
      description:
        - Enable using CGNAT virtual IPv4.
      returned: when Cloudflare returns it
      type: bool
      sample: true
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_device_settings",
    "fields": {
        "disable_for_time": {},
        "external_emergency_signal_enabled": {},
        "external_emergency_signal_fingerprint": {},
        "external_emergency_signal_interval": {"duration": True},
        "external_emergency_signal_url": {},
        "gateway_proxy_enabled": {},
        "gateway_udp_proxy_enabled": {},
        "root_certificate_installation_enabled": {},
        "use_zt_virtual_ip": {},
    },
    "create": ["PUT", "/accounts/{account_id}/devices/settings"],
    "read": ["GET", "/accounts/{account_id}/devices/settings"],
    "update": ["PUT", "/accounts/{account_id}/devices/settings"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "disable_for_time": dict(type="float"),
    "external_emergency_signal_enabled": dict(type="bool"),
    "external_emergency_signal_fingerprint": dict(type="str"),
    "external_emergency_signal_interval": dict(type="str"),
    "external_emergency_signal_url": dict(type="str"),
    "gateway_proxy_enabled": dict(type="bool"),
    "gateway_udp_proxy_enabled": dict(type="bool"),
    "root_certificate_installation_enabled": dict(type="bool"),
    "use_zt_virtual_ip": dict(type="bool"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
