#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_device_default_profile
short_description: Configure Cloudflare the default device profile
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Changes the settings of the Cloudflare One Client for devices that no other profile matches.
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
  allow_mode_switch:
    description:
      - Whether to allow the user to switch WARP between modes.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  allow_updates:
    description:
      - Whether to receive update notifications when a new version of the client is available.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  allowed_to_leave:
    description:
      - Whether to allow devices to leave the organization.
      - Cloudflare uses V(true) if you never set it.
    type: bool
  always_exclude:
    description:
      - Deprecated and unused. This field is ignored by the server.
      - Deprecated by Cloudflare. This attribute is deprecated.
    type: list
    elements: dict
  always_include:
    description:
      - Deprecated and unused. This field is ignored by the server.
      - Deprecated by Cloudflare. This attribute is deprecated.
    type: list
    elements: dict
  auto_connect:
    description:
      - The amount of time in seconds to reconnect after having been disabled.
      - Cloudflare uses V(0) if you never set it.
    type: float
  captive_portal:
    description:
      - Turn on the captive portal after the specified amount of time.
      - Cloudflare uses V(180) if you never set it.
    type: float
  description:
    description:
      - A description of the profile. Set to null to unset.
    type: str
  disable_auto_fallback:
    description:
      - If the V(dns_server) field of a fallback domain is not present, the client will fall back to a best
        guess of the default/system DNS resolvers unless this policy option is set to V(true).
      - Cloudflare uses V(false) if you never set it.
    type: bool
  dns_search_suffixes:
    description:
      - The domains to try when somebody uses a short name.
    type: list
    elements: dict
    suboptions:
      description:
        description:
          - A description of the DNS search suffix.
        type: str
      suffix:
        description:
          - The DNS search suffix to append when resolving short hostnames.
        type: str
        required: true
  enable_device_credential_authentication:
    description:
      - Determines whether the WARP client can silently reauthenticate the user with device credentials
        (Microsoft Entra) instead of prompting for browser-based reauthentication.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  enable_netbt:
    description:
      - Determines whether NetBIOS over TCP/IP (NetBT) is enabled on the WARP tunnel interface. (Windows
        only). NetBT is disabled by default for security reasons.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  exclude:
    description:
      - The addresses and hostnames that don't go through Cloudflare.
    type: list
    elements: dict
    suboptions:
      address:
        description:
          - The address in CIDR format to exclude from the tunnel. If O(exclude.address) is present,
            O(exclude.host) must not be present.
        type: str
      description:
        description:
          - A description of the Split Tunnel item, displayed in the client UI.
        type: str
      host:
        description:
          - The domain name to exclude from the tunnel. If O(exclude.host) is present, O(exclude.address) must
            not be present.
        type: str
  exclude_office_ips:
    description:
      - Whether to add Microsoft IPs to Split Tunnel exclusions.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  global_acceleration:
    description:
      - Global Acceleration settings for China. When configured, WARP clients connect to the Global
        Accelerator addresses instead of the default ones. Please contact your account representative to
        enable this feature on your account. See
        U(https://developers.cloudflare.com/china-network/concepts/global-acceleration/).
    type: dict
    suboptions:
      allow_manual_override:
        description:
          - Whether WARP users may manually override the automatic Global Acceleration decision. Defaults to
            true when not provided.
        type: bool
      api_endpoints:
        description:
          - IP:port entries for the API endpoints.
        type: list
        elements: str
        required: true
      autoswitch:
        description:
          - Automatically switch Global Acceleration regions based on device location. Defaults to false when
            not provided.
        type: bool
      enabled:
        description:
          - Global acceleration settings are used only when "enabled".
        type: bool
        required: true
      masque_endpoints:
        description:
          - IP:port entries for the MASQUE tunnel endpoints. Either wireguard_endpoints or masque_endpoints
            must be provided.
        type: list
        elements: str
        required: true
      wireguard_endpoints:
        description:
          - IP:port entries for the WireGuard tunnel endpoints. Either wireguard_endpoints or masque_endpoints
            must be provided.
        type: list
        elements: str
        required: true
  include:
    description:
      - The only addresses and hostnames that go through Cloudflare.
    type: list
    elements: dict
    suboptions:
      address:
        description:
          - The address in CIDR format to include in the tunnel. If O(include.address) is present,
            O(include.host) must not be present.
        type: str
      description:
        description:
          - A description of the Split Tunnel item, displayed in the client UI.
        type: str
      host:
        description:
          - The domain name to include in the tunnel. If O(include.host) is present, O(include.address) must
            not be present.
        type: str
  lan_allow_minutes:
    description:
      - The amount of time in minutes a user is allowed access to their LAN. A value of 0 will allow LAN
        access until the next WARP reconnection, such as a reboot or a laptop waking from sleep. Set to null
        to unset.
    type: float
  lan_allow_subnet_size:
    description:
      - The size of the subnet for the local access network. Set to null to unset.
    type: float
  register_interface_ip_with_dns:
    description:
      - Determines if the operating system will register WARP's local interface IP with your on-premises DNS
        server.
      - Cloudflare uses V(true) if you never set it.
    type: bool
  sccm_vpn_boundary_support:
    description:
      - Determines whether the WARP client indicates to SCCM that it is inside a VPN boundary. (Windows only).
      - Cloudflare uses V(false) if you never set it.
    type: bool
  service_mode_v2:
    description:
      - The service mode v2.
    type: dict
    suboptions:
      mode:
        description:
          - The mode to run the WARP client under.
        type: str
      port:
        description:
          - The port number when used with proxy mode.
        type: float
  speed_test_settings:
    description:
      - Deprecated and unused. This field is ignored by the server.
      - Deprecated by Cloudflare. This attribute is deprecated.
    type: dict
  support_url:
    description:
      - The URL to launch when the Send Feedback button is clicked.
    type: str
  switch_locked:
    description:
      - Whether to allow the user to turn off the WARP switch and disconnect the client.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  tunnel_protocol:
    description:
      - Determines which tunnel protocol to use.
    type: str
  uninstall_protection:
    description:
      - Determines whether uninstalling the WARP client requires an override code. (Windows only).
      - Cloudflare uses V(false) if you never set it.
    type: bool
  virtual_networks:
    description:
      - Virtual network access settings for the device. Both V(allowed) and V(default) are required when
        configuring O(virtual_networks) for the first time; either may be omitted when updating an existing
        configuration.
    type: dict
    suboptions:
      allowed:
        description:
          - List of virtual network IDs the device is allowed to access. When virtual_networks is set, at
            least one entry is required.
        type: list
        elements: str
      default:
        description:
          - The default virtual network ID. Must be included in the O(virtual_networks.allowed) list.
        type: str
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
  - Set only one of O(include) and O(exclude). Cloudflare keeps one split tunnel list, and clears the other.
  - The API token needs the C(Zero Trust Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for the default device profile
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Lock the client on, and leave the office network out
  talorh.cloudflare.zero_trust_device_default_profile:
    account_id: Example Bank
    switch_locked: true
    auto_connect: 15
    allowed_to_leave: false
    exclude:
      - address: 192.0.2.0/24
        description: Office network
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
    allow_mode_switch:
      description:
        - Whether to allow the user to switch WARP between modes.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    allow_updates:
      description:
        - Whether to receive update notifications when a new version of the client is available.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    allowed_to_leave:
      description:
        - Whether to allow devices to leave the organization.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    always_exclude:
      description:
        - Deprecated and unused. This field is ignored by the server.
      returned: when Cloudflare returns it
      type: list
      elements: dict
    always_include:
      description:
        - Deprecated and unused. This field is ignored by the server.
      returned: when Cloudflare returns it
      type: list
      elements: dict
    auto_connect:
      description:
        - The amount of time in seconds to reconnect after having been disabled.
      returned: when Cloudflare returns it
      type: float
      sample: 0
    captive_portal:
      description:
        - Turn on the captive portal after the specified amount of time.
      returned: when Cloudflare returns it
      type: float
      sample: 180
    default:
      description:
        - Whether the policy will be applied to matching devices.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    description:
      description:
        - A description of the profile. Set to null to unset.
      returned: when Cloudflare returns it
      type: str
      sample: Policy for test teams.
    disable_auto_fallback:
      description:
        - If the V(dns_server) field of a fallback domain is not present, the client will fall back to a best
          guess of the default/system DNS resolvers unless this policy option is set to V(true).
      returned: when Cloudflare returns it
      type: bool
      sample: true
    dns_search_suffixes:
      description:
        - The domains to try when somebody uses a short name.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        description:
          description:
            - A description of the DNS search suffix.
          returned: when Cloudflare returns it
          type: str
        suffix:
          description:
            - The DNS search suffix to append when resolving short hostnames.
          returned: when Cloudflare returns it
          type: str
    enable_device_credential_authentication:
      description:
        - Determines whether the WARP client can silently reauthenticate the user with device credentials
          (Microsoft Entra) instead of prompting for browser-based reauthentication.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    enable_netbt:
      description:
        - Determines whether NetBIOS over TCP/IP (NetBT) is enabled on the WARP tunnel interface. (Windows
          only). NetBT is disabled by default for security reasons.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    enabled:
      description:
        - Whether the policy will be applied to matching devices.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    exclude:
      description:
        - The addresses and hostnames that don't go through Cloudflare.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        address:
          description:
            - The address in CIDR format to exclude from the tunnel. If V(address) is present, V(host) must
              not be present.
          returned: when Cloudflare returns it
          type: str
        description:
          description:
            - A description of the Split Tunnel item, displayed in the client UI.
          returned: when Cloudflare returns it
          type: str
        host:
          description:
            - The domain name to exclude from the tunnel. If V(host) is present, V(address) must not be
              present.
          returned: when Cloudflare returns it
          type: str
    exclude_office_ips:
      description:
        - Whether to add Microsoft IPs to Split Tunnel exclusions.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    fallback_domains:
      description:
        - The fallback domains.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        description:
          description:
            - A description of the fallback domain, displayed in the client UI.
          returned: when Cloudflare returns it
          type: str
        dns_server:
          description:
            - A list of IP addresses to handle domain resolution.
          returned: when Cloudflare returns it
          type: list
          elements: str
        suffix:
          description:
            - The domain suffix to match when resolving locally.
          returned: when Cloudflare returns it
          type: str
    gateway_unique_id:
      description:
        - The gateway unique ID.
      returned: when Cloudflare returns it
      type: str
      sample: 699d98642c564d2e855e9661899b7252
    global_acceleration:
      description:
        - Global Acceleration settings for China. When configured, WARP clients connect to the Global
          Accelerator addresses instead of the default ones. Please contact your account representative to
          enable this feature on your account. See
          U(https://developers.cloudflare.com/china-network/concepts/global-acceleration/).
      returned: when Cloudflare returns it
      type: dict
      contains:
        allow_manual_override:
          description:
            - Whether WARP users may manually override the automatic Global Acceleration decision. Defaults to
              true when not provided.
          returned: when Cloudflare returns it
          type: bool
        api_endpoints:
          description:
            - IP:port entries for the API endpoints.
          returned: when Cloudflare returns it
          type: list
          elements: str
        autoswitch:
          description:
            - Automatically switch Global Acceleration regions based on device location. Defaults to false
              when not provided.
          returned: when Cloudflare returns it
          type: bool
        enabled:
          description:
            - Global acceleration settings are used only when "enabled".
          returned: when Cloudflare returns it
          type: bool
        masque_endpoints:
          description:
            - IP:port entries for the MASQUE tunnel endpoints. Either wireguard_endpoints or masque_endpoints
              must be provided.
          returned: when Cloudflare returns it
          type: list
          elements: str
        wireguard_endpoints:
          description:
            - IP:port entries for the WireGuard tunnel endpoints. Either wireguard_endpoints or
              masque_endpoints must be provided.
          returned: when Cloudflare returns it
          type: list
          elements: str
    include:
      description:
        - The only addresses and hostnames that go through Cloudflare.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        address:
          description:
            - The address in CIDR format to include in the tunnel. If V(address) is present, V(host) must not
              be present.
          returned: when Cloudflare returns it
          type: str
        description:
          description:
            - A description of the Split Tunnel item, displayed in the client UI.
          returned: when Cloudflare returns it
          type: str
        host:
          description:
            - The domain name to include in the tunnel. If V(host) is present, V(address) must not be present.
          returned: when Cloudflare returns it
          type: str
    lan_allow_minutes:
      description:
        - The amount of time in minutes a user is allowed access to their LAN. A value of 0 will allow LAN
          access until the next WARP reconnection, such as a reboot or a laptop waking from sleep. Set to null
          to unset.
      returned: when Cloudflare returns it
      type: float
      sample: 30
    lan_allow_subnet_size:
      description:
        - The size of the subnet for the local access network. Set to null to unset.
      returned: when Cloudflare returns it
      type: float
      sample: 24
    policy_id:
      description:
        - The policy ID.
      returned: when Cloudflare returns it
      type: str
      sample: f174e90a-fafe-4643-bbbc-4a0ed4fc8415
    profile_type:
      description:
        - The client type to which the device settings profile applies. This field is set when the profile is
          created, cannot be changed, and is ignored on updates.
      returned: when Cloudflare returns it
      type: str
      sample: warp
    register_interface_ip_with_dns:
      description:
        - Determines if the operating system will register WARP's local interface IP with your on-premises DNS
          server.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    sccm_vpn_boundary_support:
      description:
        - Determines whether the WARP client indicates to SCCM that it is inside a VPN boundary. (Windows
          only).
      returned: when Cloudflare returns it
      type: bool
      sample: false
    service_mode_v2:
      description:
        - The service mode v2.
      returned: when Cloudflare returns it
      type: dict
      contains:
        mode:
          description:
            - The mode to run the WARP client under.
          returned: when Cloudflare returns it
          type: str
        port:
          description:
            - The port number when used with proxy mode.
          returned: when Cloudflare returns it
          type: float
    speed_test_settings:
      description:
        - Deprecated and unused. This field is ignored by the server.
      returned: when Cloudflare returns it
      type: dict
    support_url:
      description:
        - The URL to launch when the Send Feedback button is clicked.
      returned: when Cloudflare returns it
      type: str
      sample: https://1.1.1.1/help
    switch_locked:
      description:
        - Whether to allow the user to turn off the WARP switch and disconnect the client.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    tunnel_protocol:
      description:
        - Determines which tunnel protocol to use.
      returned: when Cloudflare returns it
      type: str
      sample: wireguard
    uninstall_protection:
      description:
        - Determines whether uninstalling the WARP client requires an override code. (Windows only).
      returned: when Cloudflare returns it
      type: bool
      sample: false
    virtual_networks:
      description:
        - Virtual network access settings for the device. Both V(allowed) and V(default) are required when
          configuring V(virtual_networks) for the first time; either may be omitted when updating an existing
          configuration.
      returned: when Cloudflare returns it
      type: dict
      contains:
        allowed:
          description:
            - List of virtual network IDs the device is allowed to access. When virtual_networks is set, at
              least one entry is required.
          returned: when Cloudflare returns it
          type: list
          elements: str
        default:
          description:
            - The default virtual network ID. Must be included in the V(allowed) list.
          returned: when Cloudflare returns it
          type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_device_default_profile",
    "fields": {
        "allow_mode_switch": {},
        "allow_updates": {},
        "allowed_to_leave": {},
        "always_exclude": {"hidden": True},
        "always_include": {"hidden": True},
        "auto_connect": {},
        "captive_portal": {},
        "description": {},
        "disable_auto_fallback": {},
        "dns_search_suffixes": {"fields": {"description": {"kept": True}, "suffix": {}}},
        "enable_device_credential_authentication": {},
        "enable_netbt": {},
        "exclude": {"unordered": True, "fields": {"address": {}, "description": {}, "host": {}}},
        "exclude_office_ips": {},
        "global_acceleration": {
            "fields": {
                "allow_manual_override": {},
                "api_endpoints": {},
                "autoswitch": {},
                "enabled": {},
                "masque_endpoints": {},
                "wireguard_endpoints": {},
            }
        },
        "include": {"unordered": True, "fields": {"address": {}, "description": {}, "host": {}}},
        "lan_allow_minutes": {"hidden": True},
        "lan_allow_subnet_size": {"hidden": True},
        "register_interface_ip_with_dns": {},
        "sccm_vpn_boundary_support": {},
        "service_mode_v2": {"fields": {"mode": {}, "port": {}}},
        "speed_test_settings": {"map": True, "hidden": True},
        "support_url": {},
        "switch_locked": {},
        "tunnel_protocol": {},
        "uninstall_protection": {},
        "virtual_networks": {"fields": {"allowed": {}, "default": {}}},
    },
    "create": ["PATCH", "/accounts/{account_id}/devices/policy"],
    "read": ["GET", "/accounts/{account_id}/devices/policy"],
    "update": ["PATCH", "/accounts/{account_id}/devices/policy"],
    "defaults": {
        "allow_mode_switch": False,
        "allow_updates": False,
        "allowed_to_leave": True,
        "auto_connect": 0,
        "captive_portal": 180,
        "disable_auto_fallback": False,
        "enable_device_credential_authentication": False,
        "enable_netbt": False,
        "exclude_office_ips": False,
        "register_interface_ip_with_dns": True,
        "sccm_vpn_boundary_support": False,
        "switch_locked": False,
        "uninstall_protection": False,
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "allow_mode_switch": dict(type="bool"),
    "allow_updates": dict(type="bool"),
    "allowed_to_leave": dict(type="bool"),
    "always_exclude": dict(type="list", elements="dict"),
    "always_include": dict(type="list", elements="dict"),
    "auto_connect": dict(type="float"),
    "captive_portal": dict(type="float"),
    "description": dict(type="str"),
    "disable_auto_fallback": dict(type="bool"),
    "dns_search_suffixes": dict(
        type="list",
        elements="dict",
        options={
            "description": dict(type="str"),
            "suffix": dict(type="str", required=True),
        },
    ),
    "enable_device_credential_authentication": dict(type="bool"),
    "enable_netbt": dict(type="bool"),
    "exclude": dict(
        type="list",
        elements="dict",
        options={
            "address": dict(type="str"),
            "description": dict(type="str"),
            "host": dict(type="str"),
        },
    ),
    "exclude_office_ips": dict(type="bool"),
    "global_acceleration": dict(
        type="dict",
        options={
            "allow_manual_override": dict(type="bool"),
            "api_endpoints": dict(type="list", elements="str", required=True),
            "autoswitch": dict(type="bool"),
            "enabled": dict(type="bool", required=True),
            "masque_endpoints": dict(type="list", elements="str", required=True),
            "wireguard_endpoints": dict(type="list", elements="str", required=True),
        },
    ),
    "include": dict(
        type="list",
        elements="dict",
        options={
            "address": dict(type="str"),
            "description": dict(type="str"),
            "host": dict(type="str"),
        },
    ),
    "lan_allow_minutes": dict(type="float"),
    "lan_allow_subnet_size": dict(type="float"),
    "register_interface_ip_with_dns": dict(type="bool"),
    "sccm_vpn_boundary_support": dict(type="bool"),
    "service_mode_v2": dict(
        type="dict",
        options={
            "mode": dict(type="str"),
            "port": dict(type="float"),
        },
    ),
    "speed_test_settings": dict(type="dict"),
    "support_url": dict(type="str"),
    "switch_locked": dict(type="bool"),
    "tunnel_protocol": dict(type="str"),
    "uninstall_protection": dict(type="bool"),
    "virtual_networks": dict(
        type="dict",
        options={
            "allowed": dict(type="list", elements="str"),
            "default": dict(type="str"),
        },
    ),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
