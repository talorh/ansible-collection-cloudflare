#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_dns_location
short_description: Manage Cloudflare Gateway DNS locations
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates DNS endpoints for your offices, so Gateway can filter their DNS queries.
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
      - The ID of an existing DNS location.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  client_default:
    description:
      - Whether devices with the Cloudflare One Client use this location. An account has one default location.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  dns64_enabled:
    description:
      - Enable DNS64 synthesis for DNS queries matched to this location. When updating a location, omitting
        this field resets it to false.
    type: bool
  dns_destination_ips_id:
    description:
      - Specify the identifier of the pair of IPv4 addresses assigned to this location. When creating a
        location, if this field is absent or set to null, the pair of shared IPv4 addresses
        (0e4a32c6-6fb8-4858-9296-98f51631e8e6) is auto-assigned. When updating a location, if this field is
        absent or set to null, the pre-assigned pair remains unchanged.
    type: str
  ecs_support:
    description:
      - Indicate whether the location must resolve EDNS queries.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  endpoints:
    description:
      - Configure the destination endpoints for this location.
    type: dict
    suboptions:
      doh:
        description:
          - The doh.
        type: dict
        required: true
        suboptions:
          enabled:
            description:
              - Indicate whether the DOH endpoint is enabled for this location.
            type: bool
          networks:
            description:
              - Specify the list of allowed source IP network ranges for this endpoint. When the list is
                empty, the endpoint allows all source IPs. The list takes effect only if the endpoint is
                enabled for this location.
            type: list
            elements: dict
            suboptions:
              network:
                description:
                  - Specify the IP address or IP CIDR.
                type: str
                required: true
          require_token:
            description:
              - Specify whether the DOH endpoint requires user identity authentication.
            type: bool
      dot:
        description:
          - The dot.
        type: dict
        required: true
        suboptions:
          enabled:
            description:
              - Indicate whether the DOT endpoint is enabled for this location.
            type: bool
          networks:
            description:
              - Specify the list of allowed source IP network ranges for this endpoint. When the list is
                empty, the endpoint allows all source IPs. The list takes effect only if the endpoint is
                enabled for this location.
            type: list
            elements: dict
            suboptions:
              network:
                description:
                  - Specify the IP address or IP CIDR.
                type: str
                required: true
      ipv4:
        description:
          - The IPv4.
        type: dict
        required: true
        suboptions:
          enabled:
            description:
              - Indicate whether the IPv4 endpoint is enabled for this location.
            type: bool
      ipv6:
        description:
          - The IPv6.
        type: dict
        required: true
        suboptions:
          enabled:
            description:
              - Indicate whether the IPV6 endpoint is enabled for this location.
            type: bool
          networks:
            description:
              - Specify the list of allowed source IPv6 network ranges for this endpoint. When the list is
                empty, the endpoint allows all source IPs. The list takes effect only if the endpoint is
                enabled for this location.
            type: list
            elements: dict
            suboptions:
              network:
                description:
                  - Specify the IPv6 address or IPv6 CIDR.
                type: str
                required: true
  max_ttl:
    description:
      - Controls how DNS response TTLs are capped for this location relative to the account V(max_ttl_secs)
        setting. Omitting O(max_ttl) on update resets it to V(inherit).
    type: dict
    suboptions:
      mode:
        description:
          - V(inherit) uses the account V(max_ttl_secs). V(override) uses this location's O(max_ttl.ttl_secs).
            V(disabled) leaves returned TTLs unchanged.
        type: str
        choices:
          - inherit
          - override
          - disabled
        required: true
      ttl_secs:
        description:
          - Location-specific cap on DNS response TTLs, in seconds. Required when O(max_ttl.mode) is
            V(override). Must be omitted when O(max_ttl.mode) is V(inherit) or V(disabled).
          - Between 60 and 36000.
        type: int
  name:
    description:
      - The name of the location.
      - Required when the object doesn't exist yet.
    type: str
  networks:
    description:
      - The public addresses that queries come from.
    type: list
    elements: dict
    suboptions:
      network:
        description:
          - Specify the IPv4 address or IPv4 CIDR. Limit IPv4 CIDRs to a maximum of /24.
        type: str
        required: true
  match_on:
    description:
      - The options that identify an existing DNS location when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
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
      - Whether the DNS location should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Cloudflare Zero Trust Secure DNS Locations Write) permission.
seealso:
  - name: Cloudflare documentation for Gateway DNS locations
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/traffic-controls/dns-policies/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Filter the DNS queries of the Sydney office
  talorh.cloudflare.zero_trust_dns_location:
    account_id: Example Bank
    name: Sydney office
    networks:
      - network: 192.0.2.1/32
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
        - Specify the Cloudflare account identifier.
      returned: when Cloudflare returns it
      type: str
    client_default:
      description:
        - Whether devices with the Cloudflare One Client use this location. An account has one default
          location.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    dns64_enabled:
      description:
        - Enable DNS64 synthesis for DNS queries matched to this location. When updating a location, omitting
          this field resets it to false.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    dns_destination_ips_id:
      description:
        - Specify the identifier of the pair of IPv4 addresses assigned to this location. When creating a
          location, if this field is absent or set to null, the pair of shared IPv4 addresses
          (0e4a32c6-6fb8-4858-9296-98f51631e8e6) is auto-assigned. When updating a location, if this field is
          absent or set to null, the pre-assigned pair remains unchanged.
      returned: when Cloudflare returns it
      type: str
      sample: 0e4a32c6-6fb8-4858-9296-98f51631e8e6
    dns_destination_ipv6_block_id:
      description:
        - Specify the UUID of the IPv6 block brought to the gateway so that this location's IPv6 address is
          allocated from the Bring Your Own IPv6 (BYOIPv6) block rather than the standard Cloudflare IPv6
          block.
      returned: when Cloudflare returns it
      type: str
      sample: b08f7231-d458-495c-98ef-190604c9ee83
    doh_subdomain:
      description:
        - Specify the DNS over HTTPS domain that receives DNS requests. Gateway automatically generates this
          value.
      returned: when Cloudflare returns it
      type: str
      sample: oli3n9zkz5
    ecs_support:
      description:
        - Indicate whether the location must resolve EDNS queries.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    endpoints:
      description:
        - Configure the destination endpoints for this location.
      returned: when Cloudflare returns it
      type: dict
      contains:
        doh:
          description:
            - The doh.
          returned: when Cloudflare returns it
          type: dict
          contains:
            enabled:
              description:
                - Indicate whether the DOH endpoint is enabled for this location.
              returned: when Cloudflare returns it
              type: bool
            networks:
              description:
                - Specify the list of allowed source IP network ranges for this endpoint. When the list is
                  empty, the endpoint allows all source IPs. The list takes effect only if the endpoint is
                  enabled for this location.
              returned: when Cloudflare returns it
              type: list
              elements: dict
              contains:
                network:
                  description:
                    - Specify the IP address or IP CIDR.
                  returned: when Cloudflare returns it
                  type: str
            require_token:
              description:
                - Specify whether the DOH endpoint requires user identity authentication.
              returned: when Cloudflare returns it
              type: bool
        dot:
          description:
            - The dot.
          returned: when Cloudflare returns it
          type: dict
          contains:
            enabled:
              description:
                - Indicate whether the DOT endpoint is enabled for this location.
              returned: when Cloudflare returns it
              type: bool
            networks:
              description:
                - Specify the list of allowed source IP network ranges for this endpoint. When the list is
                  empty, the endpoint allows all source IPs. The list takes effect only if the endpoint is
                  enabled for this location.
              returned: when Cloudflare returns it
              type: list
              elements: dict
              contains:
                network:
                  description:
                    - Specify the IP address or IP CIDR.
                  returned: when Cloudflare returns it
                  type: str
        ipv4:
          description:
            - The IPv4.
          returned: when Cloudflare returns it
          type: dict
          contains:
            enabled:
              description:
                - Indicate whether the IPv4 endpoint is enabled for this location.
              returned: when Cloudflare returns it
              type: bool
        ipv6:
          description:
            - The IPv6.
          returned: when Cloudflare returns it
          type: dict
          contains:
            enabled:
              description:
                - Indicate whether the IPV6 endpoint is enabled for this location.
              returned: when Cloudflare returns it
              type: bool
            networks:
              description:
                - Specify the list of allowed source IPv6 network ranges for this endpoint. When the list is
                  empty, the endpoint allows all source IPs. The list takes effect only if the endpoint is
                  enabled for this location.
              returned: when Cloudflare returns it
              type: list
              elements: dict
              contains:
                network:
                  description:
                    - Specify the IPv6 address or IPv6 CIDR.
                  returned: when Cloudflare returns it
                  type: str
    id:
      description:
        - The ID.
      returned: when Cloudflare returns it
      type: str
      sample: ed35569b41ce4d1facfe683550f54086
    ip:
      description:
        - Defines the automatically generated IPv6 destination IP assigned to this location. Gateway counts
          all DNS requests sent to this IP as requests under this location.
      returned: when Cloudflare returns it
      type: str
      sample: 2001:0db8:85a3:0000:0000:8a2e:0370:7334
    ipv4_destination:
      description:
        - Show the primary destination IPv4 address from the pair identified dns_destination_ips_id. This
          field read-only.
      returned: when Cloudflare returns it
      type: str
      sample: 172.64.36.1
    ipv4_destination_backup:
      description:
        - Show the backup destination IPv4 address from the pair identified dns_destination_ips_id. This field
          read-only.
      returned: when Cloudflare returns it
      type: str
      sample: 172.64.36.2
    max_ttl:
      description:
        - Controls how DNS response TTLs are capped for this location relative to the account V(max_ttl_secs)
          setting. Omitting V(max_ttl) on update resets it to V(inherit).
      returned: when Cloudflare returns it
      type: dict
      contains:
        mode:
          description:
            - V(inherit) uses the account V(max_ttl_secs). V(override) uses this location's V(ttl_secs).
              V(disabled) leaves returned TTLs unchanged.
          returned: when Cloudflare returns it
          type: str
        ttl_secs:
          description:
            - Location-specific cap on DNS response TTLs, in seconds. Required when V(mode) is V(override).
              Must be omitted when V(mode) is V(inherit) or V(disabled).
          returned: when Cloudflare returns it
          type: int
    name:
      description:
        - The name of the location.
      returned: when Cloudflare returns it
      type: str
      sample: Austin Office Location
    networks:
      description:
        - The public addresses that queries come from.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        network:
          description:
            - Specify the IPv4 address or IPv4 CIDR. Limit IPv4 CIDRs to a maximum of /24.
          returned: when Cloudflare returns it
          type: str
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
    "name": "zero_trust_dns_location",
    "fields": {
        "client_default": {},
        "dns64_enabled": {},
        "dns_destination_ips_id": {"hidden": True},
        "ecs_support": {},
        "endpoints": {
            "fields": {
                "doh": {
                    "fields": {
                        "enabled": {},
                        "networks": {"unordered": True, "fields": {"network": {}}},
                        "require_token": {},
                    }
                },
                "dot": {"fields": {"enabled": {}, "networks": {"unordered": True, "fields": {"network": {}}}}},
                "ipv4": {"fields": {"enabled": {}}},
                "ipv6": {"fields": {"enabled": {}, "networks": {"unordered": True, "fields": {"network": {}}}}},
            }
        },
        "max_ttl": {"fields": {"mode": {"nocase": True}, "ttl_secs": {}}},
        "name": {},
        "networks": {"unordered": True, "fields": {"network": {}}},
    },
    "create": ["POST", "/accounts/{account_id}/gateway/locations"],
    "read": ["GET", "/accounts/{account_id}/gateway/locations/{id}"],
    "update": ["PUT", "/accounts/{account_id}/gateway/locations/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/gateway/locations/{id}"],
    "list": "/accounts/{account_id}/gateway/locations",
    "match": ["name"],
    "required": ["name"],
    "defaults": {"client_default": False, "dns64_enabled": False, "ecs_support": False},
    "missing": [1103],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "client_default": dict(type="bool"),
    "dns64_enabled": dict(type="bool"),
    "dns_destination_ips_id": dict(type="str"),
    "ecs_support": dict(type="bool"),
    "endpoints": dict(
        type="dict",
        options={
            "doh": dict(
                type="dict",
                required=True,
                options={
                    "enabled": dict(type="bool"),
                    "networks": dict(
                        type="list",
                        elements="dict",
                        options={
                            "network": dict(type="str", required=True),
                        },
                    ),
                    "require_token": dict(type="bool"),
                },
            ),
            "dot": dict(
                type="dict",
                required=True,
                options={
                    "enabled": dict(type="bool"),
                    "networks": dict(
                        type="list",
                        elements="dict",
                        options={
                            "network": dict(type="str", required=True),
                        },
                    ),
                },
            ),
            "ipv4": dict(
                type="dict",
                required=True,
                options={
                    "enabled": dict(type="bool"),
                },
            ),
            "ipv6": dict(
                type="dict",
                required=True,
                options={
                    "enabled": dict(type="bool"),
                    "networks": dict(
                        type="list",
                        elements="dict",
                        options={
                            "network": dict(type="str", required=True),
                        },
                    ),
                },
            ),
        },
    ),
    "max_ttl": dict(
        type="dict",
        options={
            "mode": dict(type="str", choices=["inherit", "override", "disabled"], required=True),
            "ttl_secs": dict(type="int"),
        },
    ),
    "name": dict(type="str"),
    "networks": dict(
        type="list",
        elements="dict",
        options={
            "network": dict(type="str", required=True),
        },
    ),
    "match_on": dict(type="list", elements="str", choices=["name"], default=["name"]),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
