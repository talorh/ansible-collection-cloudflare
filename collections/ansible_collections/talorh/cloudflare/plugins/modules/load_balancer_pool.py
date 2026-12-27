#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: load_balancer_pool
short_description: Manage Cloudflare load balancing pools
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Groups the servers that a load balancer can send traffic to.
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
      - The ID of an existing load balancing pool.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  check_regions:
    description:
      - A list of regions from which to run health checks. Null means every Cloudflare data center.
    type: list
    elements: str
    choices:
      - WNAM
      - ENAM
      - WEU
      - EEU
      - NSAM
      - SSAM
      - OC
      - ME
      - NAF
      - SAF
      - SAS
      - SEAS
      - NEAS
      - CHINA
      - ALL_REGIONS
  description:
    description:
      - A human-readable description of the pool.
    type: str
  enabled:
    description:
      - Whether to enable (the default) or disable this pool. Disabled pools will not receive traffic and are
        excluded from health checks. Disabling a pool will cause any load balancers using it to failover to
        the next pool (if any).
      - Cloudflare uses V(true) if you never set it.
    type: bool
  health_sources:
    description:
      - A list of health sources, ordered from highest to lowest priority, used to evaluate individual origin
        health and overall pool health. The load balancer uses the first source that has data and falls back
        to the next. Currently accepted values are null or the exact array ["regional", "global"]; any other
        combination is rejected. Null (the default) behaves like ["local", "global"]. ["regional", "global"]
        makes each region steer on its own health, falling back to the global decision when a region has no
        fresh data. Setting regional requires at least one region in check_regions.
    type: list
    elements: str
    choices:
      - local
      - regional
      - global
  latitude:
    description:
      - The latitude of the data center containing the origins used in this pool in decimal degrees. If this
        is set, longitude must also be set.
    type: float
  load_shedding:
    description:
      - Moves some traffic away from a pool that is close to its limit.
    type: dict
    suboptions:
      default_percent:
        description:
          - The percent of traffic to shed from the pool, according to the default policy. Applies to new
            sessions and traffic without session affinity.
          - Between 0 and 100.
        type: float
      default_policy:
        description:
          - The default policy to use when load shedding. A random policy randomly sheds a given percent of
            requests. A hash policy computes a hash over the CF-Connecting-IP address and sheds all requests
            originating from a percent of IPs.
        type: str
        choices:
          - random
          - hash
      session_percent:
        description:
          - The percent of existing sessions to shed from the pool, according to the session policy.
          - Between 0 and 100.
        type: float
      session_policy:
        description:
          - Only the hash policy is supported for existing sessions (to avoid exponential decay).
        type: str
        choices:
          - hash
  longitude:
    description:
      - The longitude of the data center containing the origins used in this pool in decimal degrees. If this
        is set, latitude must also be set.
    type: float
  minimum_origins:
    description:
      - The minimum number of origins that must be healthy for this pool to serve traffic. If the number of
        healthy origins falls below this number, the pool will be marked unhealthy and will failover to the
        next available pool.
      - Cloudflare uses V(1) if you never set it.
    type: int
  monitor:
    description:
      - The ID or name of the monitor that checks these servers.
    type: str
  monitor_group:
    description:
      - The ID or name of the monitor group that checks these servers.
    type: str
  name:
    description:
      - The name of the pool. Use letters, numbers, hyphens and underscores.
      - Required when the object doesn't exist yet.
    type: str
  notification_email:
    description:
      - This field is now deprecated. It has been moved to Cloudflare's Centralized Notification service
        U(https://developers.cloudflare.com/fundamentals/notifications/). The email address to send health
        status notifications to. This can be an individual mailbox or a mailing list. Multiple emails can be
        supplied as a comma delimited list.
    type: str
  notification_filter:
    description:
      - Filter pool and origin health notifications by resource type or health status. Use null to reset.
    type: dict
    suboptions:
      origin:
        description:
          - Filter options for a particular resource type (pool or origin). Use null to reset.
        type: dict
        suboptions:
          disable:
            description:
              - If set true, disable notifications for this type of resource (pool or origin).
            type: bool
          healthy:
            description:
              - If present, send notifications only for this health status (e.g. false for only DOWN events).
                Use null to reset (all events).
            type: bool
      pool:
        description:
          - Filter options for a particular resource type (pool or origin). Use null to reset.
        type: dict
        suboptions:
          disable:
            description:
              - If set true, disable notifications for this type of resource (pool or origin).
            type: bool
          healthy:
            description:
              - If present, send notifications only for this health status (e.g. false for only DOWN events).
                Use null to reset (all events).
            type: bool
  origin_steering:
    description:
      - Configures origin steering for the pool. Controls how origins are selected for new sessions and
        traffic without session affinity.
    type: dict
    suboptions:
      policy:
        description:
          - The type of origin steering policy to use.
          - 'V("random"): Select an origin randomly.'
          - 'V("hash"): Select an origin by computing a hash over the CF-Connecting-IP address.'
          - 'V("least_outstanding_requests"): Select an origin by taking into consideration origin weights, as
            well as each origin''s number of outstanding requests. Origins with more pending requests are
            weighted proportionately less relative to others.'
          - 'V("least_connections"): Select an origin by taking into consideration origin weights, as well as
            each origin''s number of open connections. Origins with more open connections are weighted
            proportionately less relative to others. Supported for HTTP/1 and HTTP/2 connections.'
        type: str
        choices:
          - random
          - hash
          - least_outstanding_requests
          - least_connections
  origins:
    description:
      - Every server in the pool. A server that isn't in the list is removed.
      - Required when the object doesn't exist yet.
    type: list
    elements: dict
    suboptions:
      address:
        description:
          - The address or hostname of the server.
        type: str
      enabled:
        description:
          - Whether the server can receive traffic. Turn it off for maintenance.
          - Cloudflare uses V(true) if you never set it.
        type: bool
      flatten_cname:
        description:
          - Whether to flatten CNAME records for this origin, resolving them to A/AAAA records before
            returning to the client. When true (the default), the director resolves CNAME addresses to their
            underlying A/AAAA records. When false, the origin address is returned as a raw CNAME record
            without resolution. This setting mirrors the DNS API record flatten_cname setting.
        type: bool
      header:
        description:
          - The request header is used to pass additional information with an HTTP request. Currently
            supported header is 'Host'.
        type: dict
        suboptions:
          host:
            description:
              - The 'Host' header allows to override the hostname set in the HTTP request. Current support is
                1 'Host' header override per origin.
            type: list
            elements: str
      name:
        description:
          - A name for the server, which must be unique in the pool.
        type: str
      port:
        description:
          - The port for upstream connections. A value of 0 means the default port for the protocol will be
            used.
        type: int
      virtual_network_id:
        description:
          - The virtual network subnet ID the origin belongs in. Virtual network must also belong to the
            account.
          - You can use a name in place of an ID.
        type: str
      weight:
        description:
          - The share of traffic the server gets compared with the others, from 0 to 1.
        type: float
  match_on:
    description:
      - The options that identify an existing load balancing pool when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - latitude
      - longitude
      - minimum_origins
      - monitor
      - monitor_group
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
      - Whether the load balancing pool should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - 'The API token needs the C(Load Balancing: Monitors and Pools Write) permission.'
seealso:
  - name: Cloudflare documentation for load balancing pools
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/load-balancing/pools/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Create a pool for the Sydney data centre
  talorh.cloudflare.load_balancer_pool:
    account_id: Example Bank
    name: sydney
    monitor: https-health
    minimum_origins: 1
    check_regions:
      - OC
    origins:
      - name: syd-web-1
        address: 192.0.2.11
        enabled: true
        weight: 1
      - name: syd-web-2
        address: 192.0.2.12
        enabled: true
        weight: 1
    state: present
- name: Create a pool for the Melbourne data centre
  talorh.cloudflare.load_balancer_pool:
    account_id: Example Bank
    name: melbourne
    monitor: https-health
    origins:
      - name: mel-web-1
        address: 198.51.100.11
        enabled: true
        weight: 1
    state: present
- name: Take one server out for maintenance
  talorh.cloudflare.load_balancer_pool:
    account_id: Example Bank
    name: sydney
    origins:
      - name: syd-web-1
        address: 192.0.2.11
        enabled: false
        weight: 1
      - name: syd-web-2
        address: 192.0.2.12
        enabled: true
        weight: 1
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
    check_regions:
      description:
        - A list of regions from which to run health checks. Null means every Cloudflare data center.
      returned: when Cloudflare returns it
      type: list
      elements: str
    created_on:
      description:
        - The created on.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    description:
      description:
        - A human-readable description of the pool.
      returned: when Cloudflare returns it
      type: str
      sample: Primary data center - Provider XYZ
    disabled_at:
      description:
        - This field shows up only if the pool is disabled. This field is set with the time the pool was
          disabled at.
      returned: when Cloudflare returns it
      type: str
    enabled:
      description:
        - Whether to enable (the default) or disable this pool. Disabled pools will not receive traffic and
          are excluded from health checks. Disabling a pool will cause any load balancers using it to failover
          to the next pool (if any).
      returned: when Cloudflare returns it
      type: bool
      sample: false
    health_sources:
      description:
        - A list of health sources, ordered from highest to lowest priority, used to evaluate individual
          origin health and overall pool health. The load balancer uses the first source that has data and
          falls back to the next. Currently accepted values are null or the exact array ["regional",
          "global"]; any other combination is rejected. Null (the default) behaves like ["local", "global"].
          ["regional", "global"] makes each region steer on its own health, falling back to the global
          decision when a region has no fresh data. Setting regional requires at least one region in
          check_regions.
      returned: when Cloudflare returns it
      type: list
      elements: str
    id:
      description:
        - The ID.
      returned: when Cloudflare returns it
      type: str
      sample: 17b5962d775c646f3f9725cbc7a53df4
    latitude:
      description:
        - The latitude of the data center containing the origins used in this pool in decimal degrees. If this
          is set, longitude must also be set.
      returned: when Cloudflare returns it
      type: float
    load_shedding:
      description:
        - Moves some traffic away from a pool that is close to its limit.
      returned: when Cloudflare returns it
      type: dict
      contains:
        default_percent:
          description:
            - The percent of traffic to shed from the pool, according to the default policy. Applies to new
              sessions and traffic without session affinity.
          returned: when Cloudflare returns it
          type: float
        default_policy:
          description:
            - The default policy to use when load shedding. A random policy randomly sheds a given percent of
              requests. A hash policy computes a hash over the CF-Connecting-IP address and sheds all requests
              originating from a percent of IPs.
          returned: when Cloudflare returns it
          type: str
        session_percent:
          description:
            - The percent of existing sessions to shed from the pool, according to the session policy.
          returned: when Cloudflare returns it
          type: float
        session_policy:
          description:
            - Only the hash policy is supported for existing sessions (to avoid exponential decay).
          returned: when Cloudflare returns it
          type: str
    longitude:
      description:
        - The longitude of the data center containing the origins used in this pool in decimal degrees. If
          this is set, latitude must also be set.
      returned: when Cloudflare returns it
      type: float
    minimum_origins:
      description:
        - The minimum number of origins that must be healthy for this pool to serve traffic. If the number of
          healthy origins falls below this number, the pool will be marked unhealthy and will failover to the
          next available pool.
      returned: when Cloudflare returns it
      type: int
    modified_on:
      description:
        - The modified on.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    monitor:
      description:
        - The ID of the monitor that checks these servers.
      returned: when Cloudflare returns it
      type: str
    monitor_group:
      description:
        - The ID of the monitor group that checks these servers.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name of the pool. Use letters, numbers, hyphens and underscores.
      returned: when Cloudflare returns it
      type: str
      sample: primary-dc-1
    networks:
      description:
        - List of networks where Load Balancer or Pool is enabled.
      returned: when Cloudflare returns it
      type: list
      elements: str
    notification_email:
      description:
        - This field is now deprecated. It has been moved to Cloudflare's Centralized Notification service
          U(https://developers.cloudflare.com/fundamentals/notifications/). The email address to send health
          status notifications to. This can be an individual mailbox or a mailing list. Multiple emails can be
          supplied as a comma delimited list.
      returned: when Cloudflare returns it
      type: str
      sample: someone@example.com,sometwo@example.com
    notification_filter:
      description:
        - Filter pool and origin health notifications by resource type or health status. Use null to reset.
      returned: when Cloudflare returns it
      type: dict
      contains:
        origin:
          description:
            - Filter options for a particular resource type (pool or origin). Use null to reset.
          returned: when Cloudflare returns it
          type: dict
          contains:
            disable:
              description:
                - If set true, disable notifications for this type of resource (pool or origin).
              returned: when Cloudflare returns it
              type: bool
            healthy:
              description:
                - If present, send notifications only for this health status (e.g. false for only DOWN
                  events). Use null to reset (all events).
              returned: when Cloudflare returns it
              type: bool
        pool:
          description:
            - Filter options for a particular resource type (pool or origin). Use null to reset.
          returned: when Cloudflare returns it
          type: dict
          contains:
            disable:
              description:
                - If set true, disable notifications for this type of resource (pool or origin).
              returned: when Cloudflare returns it
              type: bool
            healthy:
              description:
                - If present, send notifications only for this health status (e.g. false for only DOWN
                  events). Use null to reset (all events).
              returned: when Cloudflare returns it
              type: bool
    origin_steering:
      description:
        - Configures origin steering for the pool. Controls how origins are selected for new sessions and
          traffic without session affinity.
      returned: when Cloudflare returns it
      type: dict
      contains:
        policy:
          description:
            - The type of origin steering policy to use.
            - 'V("random"): Select an origin randomly.'
          returned: when Cloudflare returns it
          type: str
    origins:
      description:
        - Every server in the pool. A server that isn't in the list is removed.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        address:
          description:
            - The address or hostname of the server.
          returned: when Cloudflare returns it
          type: str
        disabled_at:
          description:
            - This field shows up only if the origin is disabled. This field is set with the time the origin
              was disabled.
          returned: when Cloudflare returns it
          type: str
        enabled:
          description:
            - Whether the server can receive traffic. Turn it off for maintenance.
          returned: when Cloudflare returns it
          type: bool
        flatten_cname:
          description:
            - Whether to flatten CNAME records for this origin, resolving them to A/AAAA records before
              returning to the client. When true (the default), the director resolves CNAME addresses to their
              underlying A/AAAA records. When false, the origin address is returned as a raw CNAME record
              without resolution. This setting mirrors the DNS API record flatten_cname setting.
          returned: when Cloudflare returns it
          type: bool
        header:
          description:
            - The request header is used to pass additional information with an HTTP request. Currently
              supported header is 'Host'.
          returned: when Cloudflare returns it
          type: dict
          contains:
            host:
              description:
                - The 'Host' header allows to override the hostname set in the HTTP request. Current support
                  is 1 'Host' header override per origin.
              returned: when Cloudflare returns it
              type: list
              elements: str
        name:
          description:
            - A name for the server, which must be unique in the pool.
          returned: when Cloudflare returns it
          type: str
        port:
          description:
            - The port for upstream connections. A value of 0 means the default port for the protocol will be
              used.
          returned: when Cloudflare returns it
          type: int
        virtual_network_id:
          description:
            - The virtual network subnet ID the origin belongs in. Virtual network must also belong to the
              account.
          returned: when Cloudflare returns it
          type: str
        weight:
          description:
            - The share of traffic the server gets compared with the others, from 0 to 1.
          returned: when Cloudflare returns it
          type: float
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "load_balancer_pool",
    "fields": {
        "check_regions": {"unordered": True, "nocase": True},
        "description": {},
        "enabled": {},
        "health_sources": {"nocase": True},
        "latitude": {},
        "load_shedding": {
            "fields": {
                "default_percent": {},
                "default_policy": {"nocase": True},
                "session_percent": {},
                "session_policy": {"nocase": True},
            }
        },
        "longitude": {},
        "minimum_origins": {},
        "monitor": {"ref": "monitor"},
        "monitor_group": {"ref": "monitor_group"},
        "name": {},
        "notification_email": {"hidden": True},
        "notification_filter": {
            "fields": {
                "origin": {"fields": {"disable": {}, "healthy": {}}},
                "pool": {"fields": {"disable": {}, "healthy": {}}},
            }
        },
        "origin_steering": {"fields": {"policy": {"nocase": True}}},
        "origins": {
            "unordered": True,
            "fields": {
                "address": {},
                "enabled": {"default": True},
                "flatten_cname": {"default": True},
                "header": {"fields": {"host": {"wire": "Host"}}},
                "name": {},
                "port": {"default": 0},
                "virtual_network_id": {"ref": "virtual_network"},
                "weight": {"default": 1},
            },
        },
    },
    "create": ["POST", "/accounts/{account_id}/load_balancers/pools"],
    "read": ["GET", "/accounts/{account_id}/load_balancers/pools/{id}"],
    "update": ["PUT", "/accounts/{account_id}/load_balancers/pools/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/load_balancers/pools/{id}"],
    "list": "/accounts/{account_id}/load_balancers/pools",
    "match": ["name"],
    "required": ["name", "origins"],
    "defaults": {"enabled": True, "minimum_origins": 1},
    "targets": {
        "monitor": {
            "label": "load balancing monitor",
            "list": "/accounts/{account_id}/load_balancers/monitors",
            "name": "description",
            "id": "id",
        },
        "monitor_group": {
            "label": "monitor group",
            "list": "/accounts/{account_id}/load_balancers/monitor_groups",
            "name": "description",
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
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "check_regions": dict(
        type="list",
        elements="str",
        choices=[
            "WNAM",
            "ENAM",
            "WEU",
            "EEU",
            "NSAM",
            "SSAM",
            "OC",
            "ME",
            "NAF",
            "SAF",
            "SAS",
            "SEAS",
            "NEAS",
            "CHINA",
            "ALL_REGIONS",
        ],
    ),
    "description": dict(type="str"),
    "enabled": dict(type="bool"),
    "health_sources": dict(type="list", elements="str", choices=["local", "regional", "global"]),
    "latitude": dict(type="float"),
    "load_shedding": dict(
        type="dict",
        options={
            "default_percent": dict(type="float"),
            "default_policy": dict(type="str", choices=["random", "hash"]),
            "session_percent": dict(type="float"),
            "session_policy": dict(type="str", choices=["hash"]),
        },
    ),
    "longitude": dict(type="float"),
    "minimum_origins": dict(type="int"),
    "monitor": dict(type="str"),
    "monitor_group": dict(type="str"),
    "name": dict(type="str"),
    "notification_email": dict(type="str"),
    "notification_filter": dict(
        type="dict",
        options={
            "origin": dict(
                type="dict",
                options={
                    "disable": dict(type="bool"),
                    "healthy": dict(type="bool"),
                },
            ),
            "pool": dict(
                type="dict",
                options={
                    "disable": dict(type="bool"),
                    "healthy": dict(type="bool"),
                },
            ),
        },
    ),
    "origin_steering": dict(
        type="dict",
        options={
            "policy": dict(type="str", choices=["random", "hash", "least_outstanding_requests", "least_connections"]),
        },
    ),
    "origins": dict(
        type="list",
        elements="dict",
        options={
            "address": dict(type="str"),
            "enabled": dict(type="bool"),
            "flatten_cname": dict(type="bool"),
            "header": dict(
                type="dict",
                options={
                    "host": dict(type="list", elements="str"),
                },
            ),
            "name": dict(type="str"),
            "port": dict(type="int"),
            "virtual_network_id": dict(type="str"),
            "weight": dict(type="float"),
        },
    ),
    "match_on": dict(
        type="list",
        elements="str",
        choices=["latitude", "longitude", "minimum_origins", "monitor", "monitor_group", "name"],
        default=["name"],
    ),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
