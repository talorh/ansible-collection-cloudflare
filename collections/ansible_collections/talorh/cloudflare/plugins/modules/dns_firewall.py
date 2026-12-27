#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: dns_firewall
short_description: Manage Cloudflare DNS Firewall clusters
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Puts Cloudflare in front of your own authoritative nameservers to cache answers and absorb attacks.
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
      - The ID of an existing DNS Firewall cluster.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  attack_mitigation:
    description:
      - Attack mitigation settings.
    type: dict
    suboptions:
      enabled:
        description:
          - When enabled, automatically mitigate random-prefix attacks to protect upstream DNS servers.
        type: bool
      only_when_upstream_unhealthy:
        description:
          - Only mitigate attacks when upstream servers seem unhealthy.
          - Cloudflare uses V(true) if you never set it.
        type: bool
  deprecate_any_requests:
    description:
      - Whether to refuse to answer queries for the ANY type.
    type: bool
  dns_firewall_ip_count:
    description:
      - Number of IPv4 addresses to assign to the DNS Firewall cluster. Only used during cluster creation and
        cannot be changed later.
      - Between 1 and 10.
      - Cloudflare uses V(2) if you never set it.
      - Can't be changed on an existing object. See O(recreate).
    type: int
  ecs_fallback:
    description:
      - Whether to forward client IP (resolver) subnet if no EDNS Client Subnet is sent.
    type: bool
  maximum_cache_ttl:
    description:
      - By default, Cloudflare attempts to cache responses for as long as indicated by the TTL received from
        upstream nameservers. This setting sets an upper bound on this duration. For caching purposes, higher
        TTLs will be decreased to the maximum value defined by this setting.
      - This setting does not affect the TTL value in the DNS response Cloudflare returns to clients.
        Cloudflare will always forward the TTL value received from upstream nameservers.
      - Between 30 and 36000.
      - Cloudflare uses V(900) if you never set it.
    type: float
  minimum_cache_ttl:
    description:
      - By default, Cloudflare attempts to cache responses for as long as indicated by the TTL received from
        upstream nameservers. This setting sets a lower bound on this duration. For caching purposes, lower
        TTLs will be increased to the minimum value defined by this setting.
      - This setting does not affect the TTL value in the DNS response Cloudflare returns to clients.
        Cloudflare will always forward the TTL value received from upstream nameservers.
      - Note that, even with this setting, there is no guarantee that a response will be cached for at least
        the specified duration. Cached responses may be removed earlier for capacity or other operational
        reasons.
      - Between 30 and 36000.
    type: float
  name:
    description:
      - DNS Firewall cluster name.
      - Required when the object doesn't exist yet.
    type: str
  negative_cache_ttl:
    description:
      - This setting controls how long DNS Firewall should cache negative responses (e.g., NXDOMAIN) from the
        upstream servers.
      - This setting does not affect the TTL value in the DNS response Cloudflare returns to clients.
        Cloudflare will always forward the TTL value received from upstream nameservers.
      - Between 30 and 36000.
    type: float
  ratelimit:
    description:
      - Maximum number of DNS queries per second that will be forwarded to your upstream nameservers. The
        limit is enforced per server, where each server receives a fraction of the configured value. The
        actual aggregate rate for a data center may vary depending on how many servers are present. Responses
        served from cache do not count toward this limit. Set to null to disable rate limiting.
      - Between 100 and 1000000000.
    type: float
  retries:
    description:
      - Number of retries for fetching DNS responses from upstream nameservers (not counting the initial
        attempt).
      - Between 0 and 2.
    type: float
  upstream_ips:
    description:
      - The upstream IPs.
      - Required when the object doesn't exist yet.
    type: list
    elements: str
  match_on:
    description:
      - The options that identify an existing DNS Firewall cluster when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - deprecate_any_requests
      - dns_firewall_ip_count
      - ecs_fallback
      - maximum_cache_ttl
      - minimum_cache_ttl
      - name
      - negative_cache_ttl
      - ratelimit
      - retries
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
      - With V(on_create) they are sent when the object is created, or when another option changes.
      - With V(always) they are sent on every run, which always reports a change.
    type: str
    choices:
      - on_create
      - always
    default: on_create
  state:
    description:
      - Whether the DNS Firewall cluster should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(DNS Firewall Write) permission.
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for DNS Firewall clusters
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/dns/dns-firewall/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Protect two nameservers
  talorh.cloudflare.dns_firewall:
    account_id: Example Bank
    name: primary-nameservers
    upstream_ips:
      - 192.0.2.53
      - 198.51.100.53
    minimum_cache_ttl: 60
    deprecate_any_requests: true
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
    attack_mitigation:
      description:
        - Attack mitigation settings.
      returned: when Cloudflare returns it
      type: dict
      contains:
        enabled:
          description:
            - When enabled, automatically mitigate random-prefix attacks to protect upstream DNS servers.
          returned: when Cloudflare returns it
          type: bool
        only_when_upstream_unhealthy:
          description:
            - Only mitigate attacks when upstream servers seem unhealthy.
          returned: when Cloudflare returns it
          type: bool
    deprecate_any_requests:
      description:
        - Whether to refuse to answer queries for the ANY type.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    dns_firewall_ip_count:
      description:
        - Number of IPv4 addresses to assign to the DNS Firewall cluster. Only used during cluster creation
          and cannot be changed later.
      returned: when Cloudflare returns it
      type: int
    dns_firewall_ips:
      description:
        - The DNS firewall IPs.
      returned: when Cloudflare returns it
      type: list
      elements: str
    ecs_fallback:
      description:
        - Whether to forward client IP (resolver) subnet if no EDNS Client Subnet is sent.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
      sample: 023e105f4ecef8ad9ca31a8372d0c353
    maximum_cache_ttl:
      description:
        - By default, Cloudflare attempts to cache responses for as long as indicated by the TTL received from
          upstream nameservers. This setting sets an upper bound on this duration. For caching purposes,
          higher TTLs will be decreased to the maximum value defined by this setting.
        - This setting does not affect the TTL value in the DNS response Cloudflare returns to clients.
          Cloudflare will always forward the TTL value received from upstream nameservers.
      returned: when Cloudflare returns it
      type: float
      sample: 900
    minimum_cache_ttl:
      description:
        - By default, Cloudflare attempts to cache responses for as long as indicated by the TTL received from
          upstream nameservers. This setting sets a lower bound on this duration. For caching purposes, lower
          TTLs will be increased to the minimum value defined by this setting.
        - This setting does not affect the TTL value in the DNS response Cloudflare returns to clients.
          Cloudflare will always forward the TTL value received from upstream nameservers.
      returned: when Cloudflare returns it
      type: float
      sample: 60
    modified_on:
      description:
        - Last modification of DNS Firewall cluster.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    name:
      description:
        - DNS Firewall cluster name.
      returned: when Cloudflare returns it
      type: str
      sample: My Awesome DNS Firewall cluster
    negative_cache_ttl:
      description:
        - This setting controls how long DNS Firewall should cache negative responses (e.g., NXDOMAIN) from
          the upstream servers.
        - This setting does not affect the TTL value in the DNS response Cloudflare returns to clients.
          Cloudflare will always forward the TTL value received from upstream nameservers.
      returned: when Cloudflare returns it
      type: float
      sample: 900
    ratelimit:
      description:
        - Maximum number of DNS queries per second that will be forwarded to your upstream nameservers. The
          limit is enforced per server, where each server receives a fraction of the configured value. The
          actual aggregate rate for a data center may vary depending on how many servers are present.
          Responses served from cache do not count toward this limit. Set to null to disable rate limiting.
      returned: when Cloudflare returns it
      type: float
      sample: 600
    retries:
      description:
        - Number of retries for fetching DNS responses from upstream nameservers (not counting the initial
          attempt).
      returned: when Cloudflare returns it
      type: float
      sample: 2
    upstream_ips:
      description:
        - The upstream IPs.
      returned: when Cloudflare returns it
      type: list
      elements: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "dns_firewall",
    "fields": {
        "attack_mitigation": {"fields": {"enabled": {}, "only_when_upstream_unhealthy": {}}},
        "deprecate_any_requests": {},
        "dns_firewall_ip_count": {"hidden": True},
        "ecs_fallback": {},
        "maximum_cache_ttl": {},
        "minimum_cache_ttl": {},
        "name": {},
        "negative_cache_ttl": {},
        "ratelimit": {},
        "retries": {},
        "upstream_ips": {"unordered": True},
    },
    "create": ["POST", "/accounts/{account_id}/dns_firewall"],
    "read": ["GET", "/accounts/{account_id}/dns_firewall/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/dns_firewall/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/dns_firewall/{id}"],
    "list": "/accounts/{account_id}/dns_firewall",
    "match": ["name"],
    "required": ["name", "upstream_ips"],
    "immutable": ["dns_firewall_ip_count"],
    "defaults": {"dns_firewall_ip_count": 2, "maximum_cache_ttl": 900, "minimum_cache_ttl": 60, "retries": 2},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "attack_mitigation": dict(
        type="dict",
        options={
            "enabled": dict(type="bool"),
            "only_when_upstream_unhealthy": dict(type="bool"),
        },
    ),
    "deprecate_any_requests": dict(type="bool"),
    "dns_firewall_ip_count": dict(type="int"),
    "ecs_fallback": dict(type="bool"),
    "maximum_cache_ttl": dict(type="float"),
    "minimum_cache_ttl": dict(type="float"),
    "name": dict(type="str"),
    "negative_cache_ttl": dict(type="float"),
    "ratelimit": dict(type="float"),
    "retries": dict(type="float"),
    "upstream_ips": dict(type="list", elements="str"),
    "match_on": dict(
        type="list",
        elements="str",
        choices=[
            "deprecate_any_requests",
            "dns_firewall_ip_count",
            "ecs_fallback",
            "maximum_cache_ttl",
            "minimum_cache_ttl",
            "name",
            "negative_cache_ttl",
            "ratelimit",
            "retries",
        ],
        default=["name"],
    ),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
