#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: load_balancer
short_description: Manage Cloudflare load balancers
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Spreads traffic for a hostname across pools of servers, and moves it when one is unhealthy.
  - Load balancing is an add-on that you pay for.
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
      - The ID of an existing load balancer.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  adaptive_routing:
    description:
      - Controls features that modify the routing of requests to pools and origins in response to dynamic
        conditions, such as during the interval between active health monitoring requests. For example,
        zero-downtime failover occurs immediately when an origin becomes unavailable due to HTTP 521, 522, or
        523 response codes. If there is another healthy origin in the same pool, the request is retried once
        against this alternate origin.
    type: dict
    suboptions:
      failover_across_pools:
        description:
          - Extends zero-downtime failover of requests to healthy origins from alternate pools, when no
            healthy alternate exists in the same pool, according to the failover order defined by traffic and
            origin steering. When set false (the default) zero-downtime failover will only occur between
            origins within the same pool. See O(session_affinity_attributes) for control over when sessions
            are broken or reassigned.
        type: bool
  country_pools:
    description:
      - 'The pools to use for each country, such as V({"AU": ["<pool ID>"]}).'
      - You can use a name in place of an ID.
    type: dict
  default_pools:
    description:
      - The IDs or names of the pools to use, with the preferred one first.
      - Required when the object doesn't exist yet.
    type: list
    elements: str
  description:
    description:
      - Object description.
    type: str
  enabled:
    description:
      - Whether to enable (the default) this load balancer.
      - Cloudflare uses V(true) if you never set it.
    type: bool
  fallback_pool:
    description:
      - The ID or name of the pool to use when all the others are unhealthy.
      - Required when the object doesn't exist yet.
    type: str
  location_strategy:
    description:
      - Controls location-based steering for non-proxied requests. See O(steering_policy) to learn how
        steering is affected.
    type: dict
    suboptions:
      mode:
        description:
          - Determines the authoritative location when ECS is not preferred, does not exist in the request, or
            its GeoIP lookup is unsuccessful.
          - 'V("pop"): Use the Cloudflare PoP location.'
          - 'V("resolver_ip"): Use the DNS resolver GeoIP location. If the GeoIP lookup is unsuccessful, use
            the Cloudflare PoP location.'
        type: str
        choices:
          - pop
          - resolver_ip
      prefer_ecs:
        description:
          - Whether the EDNS Client Subnet (ECS) GeoIP should be preferred as the authoritative location.
          - 'V("always"): Always prefer ECS.'
          - 'V("never"): Never prefer ECS.'
          - 'V("proximity"): Prefer ECS only when V(steering_policy="proximity").'
          - 'V("geo"): Prefer ECS only when V(steering_policy="geo").'
        type: str
        choices:
          - always
          - never
          - proximity
          - geo
  name:
    description:
      - The hostname to balance. It replaces any DNS record with the same name.
      - Required when the object doesn't exist yet.
    type: str
  networks:
    description:
      - List of networks where Load Balancer or Pool is enabled.
    type: list
    elements: str
  pool_sets:
    description:
      - 'An optional list of pool sets, evaluated in array order with first match wins. Pool sets are
        independent from the standard steering fields (O(region_pools) / O(country_pools) / O(pop_pools) /
        O(default_pools) / O(steering_policy) / O(random_steering) / O(fallback_pool) / O(rules)). On a PATCH,
        an empty array (V(pool_sets: [])) clears all pool sets, while omitting the field leaves existing pool
        sets unchanged.'
    type: list
    elements: dict
    suboptions:
      disabled:
        description:
          - Disable this specific pool set. It will no longer be evaluated.
          - Cloudflare uses V(false) if you never set it.
        type: bool
      fixed_response:
        description:
          - A collection of fields used to directly respond to the client instead of routing to a pool. When
            supplied on a rule, that rule stops further rule evaluation.
        type: dict
        suboptions:
          content_type:
            description:
              - The http 'Content-Type' header to include in the response.
            type: str
          location:
            description:
              - The http 'Location' header to include in the response.
            type: str
          message_body:
            description:
              - Text to include as the http body.
            type: str
          status_code:
            description:
              - The http status code to respond with.
            type: int
      match:
        description:
          - 'Determines which requests a pool set applies to. Set V(topology) to match by location or
            V(default: true) to match all requests; the two are mutually exclusive. A pool set with no
            O(pool_sets.match) matches all requests.'
        type: dict
        suboptions:
          default:
            description:
              - When true, matches every request. Cannot be combined with O(pool_sets.match.topology).
              - Cloudflare uses V(false) if you never set it.
            type: bool
          topology:
            description:
              - 'Matches requests by location. Set any combination of V(pops), V(countries), and V(regions)
                (at least one is required); a request matches when its value appears in any populated list
                (e.g. V(regions: ["WNAM"]) with V(countries: ["US"]) matches a request in either WNAM or the
                US).'
            type: dict
            suboptions:
              countries:
                description:
                  - A list of ISO 3166-1 alpha-2 country codes. Matches when the request's country is in this
                    list.
                type: list
                elements: str
              pops:
                description:
                  - A list of Cloudflare PoP codes. Matches when the request's PoP is in this list.
                type: list
                elements: str
              regions:
                description:
                  - A list of Cloudflare region codes (e.g. V(WNAM), V(ENAM), V(WEU)). Matches when the
                    request's region is in this list.
                type: list
                elements: str
      name:
        description:
          - A human-readable name for this pool set.
        type: str
      overrides:
        description:
          - 'The behavior a pool set applies when its O(pool_sets.match) succeeds. A strict subset of a
            rule''s O(pool_sets.overrides): a pool set replaces the topology wholesale with a flat pool list
            (V(pools)), so only the declarative pool-routing fields plus O(fallback_pool) and
            O(steering_policy) are settable. All fields are optional.'
        type: dict
        suboptions:
          fallback_pool:
            description:
              - The pool ID to use when all other pools are detected as unhealthy.
            type: str
          pool_default_weight:
            description:
              - The default weight for pools not listed in O(pool_sets.overrides.pool_weights). The
                declarative alternative to V(random_steering.default_weight); mutually exclusive with
                O(random_steering).
              - Between 0 and 1.
            type: float
          pool_weights:
            description:
              - A mapping of pool IDs to custom weights, relative to the other pools. The declarative
                alternative to V(random_steering.pool_weights); mutually exclusive with O(random_steering).
            type: dict
          pools:
            description:
              - A flat, ordered list of pool IDs to route the matched audience to. Replaces the resolved
                topology with exactly these pools. Mutually exclusive with V(fixed_response).
            type: list
            elements: str
          steering_policy:
            description:
              - Steering Policy for this load balancer.
              - 'V("off"): Use O(default_pools).'
              - 'V("geo"): Use O(region_pools)/O(country_pools)/O(pop_pools). For non-proxied requests, the
                country for O(country_pools) is determined by O(location_strategy).'
              - 'V("random"): Select a pool randomly.'
              - 'V("dynamic_latency"): Use round trip time to select the closest pool in default_pools
                (requires pool health checks).'
              - 'V("proximity"): Use the pools'' latitude and longitude to select the closest pool using the
                Cloudflare PoP location for proxied requests or the location determined by
                O(location_strategy) for non-proxied requests.'
              - 'V("least_outstanding_requests"): Select a pool by taking into consideration
                O(random_steering) weights, as well as each pool''s number of outstanding requests. Pools with
                more pending requests are weighted proportionately less relative to others.'
              - 'V("least_connections"): Select a pool by taking into consideration O(random_steering)
                weights, as well as each pool''s number of open connections. Pools with more open connections
                are weighted proportionately less relative to others. Supported for HTTP/1 and HTTP/2
                connections.'
              - 'V(""): Will map to V("geo") if you use O(region_pools)/O(country_pools)/O(pop_pools)
                otherwise V("off").'
            type: str
            choices:
              - "off"
              - geo
              - random
              - dynamic_latency
              - proximity
              - least_outstanding_requests
              - least_connections
              - ''
  pop_pools:
    description:
      - The pools to use for each Cloudflare data centre. Enterprise only.
      - You can use a name in place of an ID.
    type: dict
  proxied:
    description:
      - Whether traffic goes through Cloudflare.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  random_steering:
    description:
      - Configures pool weights.
      - 'V(steering_policy="random"): A random pool is selected with probability proportional to pool weights.'
      - 'V(steering_policy="least_outstanding_requests"): Use pool weights to scale each pool''s outstanding
        requests.'
      - 'V(steering_policy="least_connections"): Use pool weights to scale each pool''s open connections.'
    type: dict
    suboptions:
      default_weight:
        description:
          - The default weight for pools in the load balancer that are not specified in the pool_weights map.
          - Between 0 and 1.
        type: float
      pool_weights:
        description:
          - A mapping of pool IDs to custom weights. The weight is relative to other pools in the load
            balancer.
        type: dict
  region_pools:
    description:
      - The pools to use for each region.
      - You can use a name in place of an ID.
    type: dict
  rules:
    description:
      - 'BETA Field Not General Access: A list of rules for this load balancer to execute.'
    type: list
    elements: dict
    suboptions:
      condition:
        description:
          - The condition expressions to evaluate. If the condition evaluates to true, the overrides or
            fixed_response in this rule will be applied. An empty condition is always true. For more details
            on condition expressions, please see
            U(https://developers.cloudflare.com/load-balancing/understand-basics/load-balancing-rules/expressions).
        type: str
      disabled:
        description:
          - Disable this specific rule. It will no longer be evaluated by this load balancer.
          - Cloudflare uses V(false) if you never set it.
        type: bool
      fixed_response:
        description:
          - A collection of fields used to directly respond to the eyeball instead of routing to a pool. If a
            fixed_response is supplied the rule will be marked as terminates.
        type: dict
        suboptions:
          content_type:
            description:
              - The http 'Content-Type' header to include in the response.
            type: str
          location:
            description:
              - The http 'Location' header to include in the response.
            type: str
          message_body:
            description:
              - Text to include as the http body.
            type: str
          status_code:
            description:
              - The http status code to respond with.
            type: int
      name:
        description:
          - Name of this rule. Only used for human readability.
        type: str
      overrides:
        description:
          - A collection of overrides to apply to the load balancer when this rule's condition is true. All
            fields are optional.
        type: dict
        suboptions:
          adaptive_routing:
            description:
              - Controls features that modify the routing of requests to pools and origins in response to
                dynamic conditions, such as during the interval between active health monitoring requests. For
                example, zero-downtime failover occurs immediately when an origin becomes unavailable due to
                HTTP 521, 522, or 523 response codes. If there is another healthy origin in the same pool, the
                request is retried once against this alternate origin.
            type: dict
            suboptions:
              failover_across_pools:
                description:
                  - Extends zero-downtime failover of requests to healthy origins from alternate pools, when
                    no healthy alternate exists in the same pool, according to the failover order defined by
                    traffic and origin steering. When set false (the default) zero-downtime failover will only
                    occur between origins within the same pool. See O(session_affinity_attributes) for control
                    over when sessions are broken or reassigned.
                type: bool
          country_pools:
            description:
              - A mapping of country codes to a list of pool IDs (ordered by their failover priority) for the
                given country. Any country not explicitly defined will fall back to using the corresponding
                region_pool mapping if it exists else to default_pools.
              - You can use a name in place of an ID.
            type: dict
          default_pools:
            description:
              - A list of pool IDs ordered by their failover priority. Pools defined here are used by default,
                or when region_pools are not configured for a given region.
              - You can use a name in place of an ID.
            type: list
            elements: str
          fallback_pool:
            description:
              - The pool ID to use when all other pools are detected as unhealthy.
              - You can use a name in place of an ID.
            type: str
          location_strategy:
            description:
              - Controls location-based steering for non-proxied requests. See
                O(rules.overrides.steering_policy) to learn how steering is affected.
            type: dict
            suboptions:
              mode:
                description:
                  - Determines the authoritative location when ECS is not preferred, does not exist in the
                    request, or its GeoIP lookup is unsuccessful.
                  - 'V("pop"): Use the Cloudflare PoP location.'
                  - 'V("resolver_ip"): Use the DNS resolver GeoIP location. If the GeoIP lookup is
                    unsuccessful, use the Cloudflare PoP location.'
                type: str
                choices:
                  - pop
                  - resolver_ip
              prefer_ecs:
                description:
                  - Whether the EDNS Client Subnet (ECS) GeoIP should be preferred as the authoritative
                    location.
                  - 'V("always"): Always prefer ECS.'
                  - 'V("never"): Never prefer ECS.'
                  - 'V("proximity"): Prefer ECS only when V(steering_policy="proximity").'
                  - 'V("geo"): Prefer ECS only when V(steering_policy="geo").'
                type: str
                choices:
                  - always
                  - never
                  - proximity
                  - geo
          pop_pools:
            description:
              - 'Enterprise only: A mapping of Cloudflare PoP identifiers to a list of pool IDs (ordered by
                their failover priority) for the PoP (datacenter). Any PoPs not explicitly defined will fall
                back to using the corresponding country_pool, then region_pool mapping if it exists else to
                default_pools.'
              - You can use a name in place of an ID.
            type: dict
          random_steering:
            description:
              - Configures pool weights for a rule override. An omitted default_weight inherits the load
                balancer's default weight.
              - 'V(steering_policy="random"): A random pool is selected with probability proportional to pool
                weights.'
              - 'V(steering_policy="least_outstanding_requests"): Use pool weights to scale each pool''s
                outstanding requests.'
              - 'V(steering_policy="least_connections"): Use pool weights to scale each pool''s open
                connections.'
            type: dict
            suboptions:
              default_weight:
                description:
                  - The default weight for pools in the load balancer that are not specified in the
                    pool_weights map. An omitted value inherits the load balancer's default weight.
                  - Between 0 and 1.
                type: float
              pool_weights:
                description:
                  - A mapping of pool IDs to custom weights. The weight is relative to other pools in the load
                    balancer.
                type: dict
          region_pools:
            description:
              - A mapping of region codes to a list of pool IDs (ordered by their failover priority) for the
                given region. Any regions not explicitly defined will fall back to using default_pools.
              - You can use a name in place of an ID.
            type: dict
          session_affinity:
            description:
              - 'Specifies the type of session affinity the load balancer should use unless specified as
                V("none"). The supported types are: - V("cookie"): On the first request to a proxied load
                balancer, a cookie is generated, encoding information of which origin the request will be
                forwarded to. Subsequent requests, by the same client to the same load balancer, will be sent
                to the origin server the cookie encodes, for the duration of the cookie and as long as the
                origin server remains healthy. If the cookie has expired or the origin server is unhealthy,
                then a new origin server is calculated and used. - V("ip_cookie"): Behaves the same as
                V("cookie") except the initial origin selection is stable and based on the client''s ip
                address. - V("header"): On the first request to a proxied load balancer, a session key based
                on the configured HTTP headers (see V(session_affinity_attributes.headers)) is generated,
                encoding the request headers used for storing in the load balancer session state which origin
                the request will be forwarded to. Subsequent requests to the load balancer with the same
                headers will be sent to the same origin server, for the duration of the session and as long as
                the origin server remains healthy. If the session has been idle for the duration of
                O(rules.overrides.session_affinity_ttl) seconds or the origin server is unhealthy, then a new
                origin server is calculated and used. See V(headers) in
                O(rules.overrides.session_affinity_attributes) for additional required configuration.'
            type: str
            choices:
              - none
              - cookie
              - ip_cookie
              - header
          session_affinity_attributes:
            description:
              - Configures attributes for session affinity.
            type: dict
            suboptions:
              drain_duration:
                description:
                  - Configures the drain duration in seconds. This field is only used when session affinity is
                    enabled on the load balancer.
                type: float
              headers:
                description:
                  - 'Configures the names of HTTP headers to base session affinity on when header
                    O(session_affinity) is enabled. At least one HTTP header name must be provided. To specify
                    the exact cookies to be used, include an item in the following format:
                    V("cookie:<cookie-name-1>,<cookie-name-2>") (example) where everything after the colon is
                    a comma-separated list of cookie names. Providing only V("cookie") will result in all
                    cookies being used. The default max number of HTTP header names that can be provided
                    depends on your plan: 5 for Enterprise, 1 for all other plans.'
                type: list
                elements: str
              require_all_headers:
                description:
                  - 'When header O(session_affinity) is enabled, this option can be used to specify how HTTP
                    headers on load balancing requests will be used. The supported values are: - V("true"):
                    Load balancing requests must contain *all* of the HTTP headers specified by the
                    O(rules.overrides.session_affinity_attributes.headers) session affinity attribute,
                    otherwise sessions aren''t created. - V("false"): Load balancing requests must contain *at
                    least one* of the HTTP headers specified by the
                    O(rules.overrides.session_affinity_attributes.headers) session affinity attribute,
                    otherwise sessions aren''t created.'
                type: bool
              samesite:
                description:
                  - 'Configures the SameSite attribute on session affinity cookie. Value "Auto" will be
                    translated to "Lax" or "None" depending if Always Use HTTPS is enabled. Note: when using
                    value "None", the secure attribute can not be set to "Never".'
                type: str
                choices:
                  - Auto
                  - Lax
                  - None
                  - Strict
              secure:
                description:
                  - Configures the Secure attribute on session affinity cookie. Value "Always" indicates the
                    Secure attribute will be set in the Set-Cookie header, "Never" indicates the Secure
                    attribute will not be set, and "Auto" will set the Secure attribute depending if Always
                    Use HTTPS is enabled.
                type: str
                choices:
                  - Auto
                  - Always
                  - Never
              zero_downtime_failover:
                description:
                  - 'Configures the zero-downtime failover between origins within a pool when session affinity
                    is enabled. This feature is currently incompatible with Argo, Tiered Cache, and Bandwidth
                    Alliance. The supported values are: - V("none"): No failover takes place for sessions
                    pinned to the origin (default). - V("temporary"): Traffic will be sent to another other
                    healthy origin until the originally pinned origin is available; note that this can
                    potentially result in heavy origin flapping. - V("sticky"): The session affinity cookie is
                    updated and subsequent requests are sent to the new origin. Note: Zero-downtime failover
                    with sticky sessions is currently not supported for session affinity by header.'
                type: str
                choices:
                  - none
                  - temporary
                  - sticky
          session_affinity_ttl:
            description:
              - 'Time, in seconds, until a client''s session expires after being created. Once the expiry time
                has been reached, subsequent requests may get sent to a different origin server. The accepted
                ranges per O(rules.overrides.session_affinity) policy are: - V("cookie") / V("ip_cookie"): The
                current default of 23 hours will be used unless explicitly set. The accepted range of values
                is between [1800, 604800]. - V("header"): The current default of 1800 seconds will be used
                unless explicitly set. The accepted range of values is between [30, 3600]. Note: With session
                affinity by header, sessions only expire after they haven''t been used for the number of
                seconds specified.'
            type: float
          steering_policy:
            description:
              - Steering Policy for this load balancer.
              - 'V("off"): Use O(rules.overrides.default_pools).'
              - 'V("geo"): Use
                O(rules.overrides.region_pools)/O(rules.overrides.country_pools)/O(rules.overrides.pop_pools).
                For non-proxied requests, the country for O(rules.overrides.country_pools) is determined by
                O(rules.overrides.location_strategy).'
              - 'V("random"): Select a pool randomly.'
              - 'V("dynamic_latency"): Use round trip time to select the closest pool in default_pools
                (requires pool health checks).'
              - 'V("proximity"): Use the pools'' latitude and longitude to select the closest pool using the
                Cloudflare PoP location for proxied requests or the location determined by
                O(rules.overrides.location_strategy) for non-proxied requests.'
              - 'V("least_outstanding_requests"): Select a pool by taking into consideration
                O(rules.overrides.random_steering) weights, as well as each pool''s number of outstanding
                requests. Pools with more pending requests are weighted proportionately less relative to
                others.'
              - 'V("least_connections"): Select a pool by taking into consideration
                O(rules.overrides.random_steering) weights, as well as each pool''s number of open
                connections. Pools with more open connections are weighted proportionately less relative to
                others. Supported for HTTP/1 and HTTP/2 connections.'
              - 'V(""): Will map to V("geo") if you use
                O(rules.overrides.region_pools)/O(rules.overrides.country_pools)/O(rules.overrides.pop_pools)
                otherwise V("off").'
            type: str
            choices:
              - "off"
              - geo
              - random
              - dynamic_latency
              - proximity
              - least_outstanding_requests
              - least_connections
              - ''
          ttl:
            description:
              - Time to live (TTL) of the DNS entry for the IP address returned by this load balancer. This
                only applies to gray-clouded (unproxied) load balancers.
            type: float
      priority:
        description:
          - The order in which rules should be executed in relation to each other. Lower values are executed
            first. Values do not need to be sequential. If all priorities are omitted or zero, the API assigns
            priorities based on the array order of the rules field.
        type: int
      terminates:
        description:
          - If this rule's condition is true, this causes rule evaluation to stop after processing this rule.
        type: bool
  session_affinity:
    description:
      - 'Specifies the type of session affinity the load balancer should use unless specified as V("none").
        The supported types are: - V("cookie"): On the first request to a proxied load balancer, a cookie is
        generated, encoding information of which origin the request will be forwarded to. Subsequent requests,
        by the same client to the same load balancer, will be sent to the origin server the cookie encodes,
        for the duration of the cookie and as long as the origin server remains healthy. If the cookie has
        expired or the origin server is unhealthy, then a new origin server is calculated and used. -
        V("ip_cookie"): Behaves the same as V("cookie") except the initial origin selection is stable and
        based on the client''s ip address. - V("header"): On the first request to a proxied load balancer, a
        session key based on the configured HTTP headers (see V(session_affinity_attributes.headers)) is
        generated, encoding the request headers used for storing in the load balancer session state which
        origin the request will be forwarded to. Subsequent requests to the load balancer with the same
        headers will be sent to the same origin server, for the duration of the session and as long as the
        origin server remains healthy. If the session has been idle for the duration of
        O(session_affinity_ttl) seconds or the origin server is unhealthy, then a new origin server is
        calculated and used. See V(headers) in O(session_affinity_attributes) for additional required
        configuration.'
    type: str
    choices:
      - none
      - cookie
      - ip_cookie
      - header
  session_affinity_attributes:
    description:
      - Configures attributes for session affinity.
    type: dict
    suboptions:
      drain_duration:
        description:
          - Configures the drain duration in seconds. This field is only used when session affinity is enabled
            on the load balancer.
        type: int
      headers:
        description:
          - 'Configures the names of HTTP headers to base session affinity on when header O(session_affinity)
            is enabled. At least one HTTP header name must be provided. To specify the exact cookies to be
            used, include an item in the following format: V("cookie:<cookie-name-1>,<cookie-name-2>")
            (example) where everything after the colon is a comma-separated list of cookie names. Providing
            only V("cookie") will result in all cookies being used. The default max number of HTTP header
            names that can be provided depends on your plan: 5 for Enterprise, 1 for all other plans.'
        type: list
        elements: str
      require_all_headers:
        description:
          - 'When header O(session_affinity) is enabled, this option can be used to specify how HTTP headers
            on load balancing requests will be used. The supported values are: - V("true"): Load balancing
            requests must contain *all* of the HTTP headers specified by the
            O(session_affinity_attributes.headers) session affinity attribute, otherwise sessions aren''t
            created. - V("false"): Load balancing requests must contain *at least one* of the HTTP headers
            specified by the O(session_affinity_attributes.headers) session affinity attribute, otherwise
            sessions aren''t created.'
        type: bool
      samesite:
        description:
          - 'Configures the SameSite attribute on session affinity cookie. Value "Auto" will be translated to
            "Lax" or "None" depending if Always Use HTTPS is enabled. Note: when using value "None", the
            secure attribute can not be set to "Never".'
        type: str
        choices:
          - Auto
          - Lax
          - None
          - Strict
      secure:
        description:
          - Configures the Secure attribute on session affinity cookie. Value "Always" indicates the Secure
            attribute will be set in the Set-Cookie header, "Never" indicates the Secure attribute will not be
            set, and "Auto" will set the Secure attribute depending if Always Use HTTPS is enabled.
        type: str
        choices:
          - Auto
          - Always
          - Never
      zero_downtime_failover:
        description:
          - 'Configures the zero-downtime failover between origins within a pool when session affinity is
            enabled. This feature is currently incompatible with Argo, Tiered Cache, and Bandwidth Alliance.
            The supported values are: - V("none"): No failover takes place for sessions pinned to the origin
            (default). - V("temporary"): Traffic will be sent to another other healthy origin until the
            originally pinned origin is available; note that this can potentially result in heavy origin
            flapping. - V("sticky"): The session affinity cookie is updated and subsequent requests are sent
            to the new origin. Note: Zero-downtime failover with sticky sessions is currently not supported
            for session affinity by header.'
        type: str
        choices:
          - none
          - temporary
          - sticky
  session_affinity_ttl:
    description:
      - 'Time, in seconds, until a client''s session expires after being created. Once the expiry time has
        been reached, subsequent requests may get sent to a different origin server. The accepted ranges per
        O(session_affinity) policy are: - V("cookie") / V("ip_cookie"): The current default of 23 hours will
        be used unless explicitly set. The accepted range of values is between [1800, 604800]. - V("header"):
        The current default of 1800 seconds will be used unless explicitly set. The accepted range of values
        is between [30, 3600]. Note: With session affinity by header, sessions only expire after they haven''t
        been used for the number of seconds specified.'
    type: int
  steering_policy:
    description:
      - How to choose a pool.
    type: str
    choices:
      - "off"
      - geo
      - random
      - dynamic_latency
      - proximity
      - least_outstanding_requests
      - least_connections
      - ''
  ttl:
    description:
      - How many seconds resolvers can cache the answer. Only used when O(proxied) is off.
    type: int
  match_on:
    description:
      - The options that identify an existing load balancer when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - fallback_pool
      - name
      - session_affinity
      - session_affinity_ttl
      - steering_policy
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
      - Whether the load balancer should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Load Balancers Write) permission.
seealso:
  - name: Cloudflare documentation for load balancers
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/load-balancing/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Send traffic to Sydney, and to Melbourne if Sydney fails
  talorh.cloudflare.load_balancer:
    zone_id: example.com
    name: www.example.com
    proxied: true
    steering_policy: "off"
    default_pools:
      - '{{ sydney_pool.id }}'
      - '{{ melbourne_pool.id }}'
    fallback_pool: '{{ melbourne_pool.id }}'
    session_affinity: cookie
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
    adaptive_routing:
      description:
        - Controls features that modify the routing of requests to pools and origins in response to dynamic
          conditions, such as during the interval between active health monitoring requests. For example,
          zero-downtime failover occurs immediately when an origin becomes unavailable due to HTTP 521, 522,
          or 523 response codes. If there is another healthy origin in the same pool, the request is retried
          once against this alternate origin.
      returned: when Cloudflare returns it
      type: dict
      contains:
        failover_across_pools:
          description:
            - Extends zero-downtime failover of requests to healthy origins from alternate pools, when no
              healthy alternate exists in the same pool, according to the failover order defined by traffic
              and origin steering. When set false (the default) zero-downtime failover will only occur between
              origins within the same pool. See V(session_affinity_attributes) for control over when sessions
              are broken or reassigned.
          returned: when Cloudflare returns it
          type: bool
    country_pools:
      description:
        - 'The pools to use for each country, such as V({"AU": ["<pool ID>"]}).'
      returned: when Cloudflare returns it
      type: dict
    created_on:
      description:
        - The created on.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    default_pools:
      description:
        - The IDs of the pools to use, with the preferred one first.
      returned: when Cloudflare returns it
      type: list
      elements: str
    description:
      description:
        - Object description.
      returned: when Cloudflare returns it
      type: str
      sample: Load Balancer for www.example.com
    enabled:
      description:
        - Whether to enable (the default) this load balancer.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    fallback_pool:
      description:
        - The ID of the pool to use when all the others are unhealthy.
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - The ID.
      returned: when Cloudflare returns it
      type: str
      sample: 699d98642c564d2e855e9661899b7252
    location_strategy:
      description:
        - Controls location-based steering for non-proxied requests. See V(steering_policy) to learn how
          steering is affected.
      returned: when Cloudflare returns it
      type: dict
      contains:
        mode:
          description:
            - Determines the authoritative location when ECS is not preferred, does not exist in the request,
              or its GeoIP lookup is unsuccessful.
            - 'V("pop"): Use the Cloudflare PoP location.'
          returned: when Cloudflare returns it
          type: str
        prefer_ecs:
          description:
            - Whether the EDNS Client Subnet (ECS) GeoIP should be preferred as the authoritative location.
            - 'V("always"): Always prefer ECS.'
          returned: when Cloudflare returns it
          type: str
    modified_on:
      description:
        - The modified on.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    name:
      description:
        - The hostname to balance. It replaces any DNS record with the same name.
      returned: when Cloudflare returns it
      type: str
      sample: www.example.com
    networks:
      description:
        - List of networks where Load Balancer or Pool is enabled.
      returned: when Cloudflare returns it
      type: list
      elements: str
    pool_sets:
      description:
        - 'An optional list of pool sets, evaluated in array order with first match wins. Pool sets are
          independent from the standard steering fields (V(region_pools) / V(country_pools) / V(pop_pools) /
          V(default_pools) / V(steering_policy) / V(random_steering) / V(fallback_pool) / V(rules)). On a
          PATCH, an empty array (V(pool_sets: [])) clears all pool sets, while omitting the field leaves
          existing pool sets unchanged.'
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        disabled:
          description:
            - Disable this specific pool set. It will no longer be evaluated.
          returned: when Cloudflare returns it
          type: bool
        fixed_response:
          description:
            - A collection of fields used to directly respond to the client instead of routing to a pool. When
              supplied on a rule, that rule stops further rule evaluation.
          returned: when Cloudflare returns it
          type: dict
          contains:
            content_type:
              description:
                - The http 'Content-Type' header to include in the response.
              returned: when Cloudflare returns it
              type: str
            location:
              description:
                - The http 'Location' header to include in the response.
              returned: when Cloudflare returns it
              type: str
            message_body:
              description:
                - Text to include as the http body.
              returned: when Cloudflare returns it
              type: str
            status_code:
              description:
                - The http status code to respond with.
              returned: when Cloudflare returns it
              type: int
        match:
          description:
            - 'Determines which requests a pool set applies to. Set V(topology) to match by location or
              V(default: true) to match all requests; the two are mutually exclusive. A pool set with no
              V(match) matches all requests.'
          returned: when Cloudflare returns it
          type: dict
          contains:
            default:
              description:
                - When true, matches every request. Cannot be combined with V(topology).
              returned: when Cloudflare returns it
              type: bool
            topology:
              description:
                - 'Matches requests by location. Set any combination of V(pops), V(countries), and V(regions)
                  (at least one is required); a request matches when its value appears in any populated list
                  (e.g. V(regions: ["WNAM"]) with V(countries: ["US"]) matches a request in either WNAM or the
                  US).'
              returned: when Cloudflare returns it
              type: dict
              contains:
                countries:
                  description:
                    - A list of ISO 3166-1 alpha-2 country codes. Matches when the request's country is in
                      this list.
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
                pops:
                  description:
                    - A list of Cloudflare PoP codes. Matches when the request's PoP is in this list.
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
                regions:
                  description:
                    - A list of Cloudflare region codes (e.g. V(WNAM), V(ENAM), V(WEU)). Matches when the
                      request's region is in this list.
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
        name:
          description:
            - A human-readable name for this pool set.
          returned: when Cloudflare returns it
          type: str
        overrides:
          description:
            - 'The behavior a pool set applies when its V(match) succeeds. A strict subset of a rule''s
              V(overrides): a pool set replaces the topology wholesale with a flat pool list (V(pools)), so
              only the declarative pool-routing fields plus V(fallback_pool) and V(steering_policy) are
              settable. All fields are optional.'
          returned: when Cloudflare returns it
          type: dict
          contains:
            fallback_pool:
              description:
                - The pool ID to use when all other pools are detected as unhealthy.
              returned: when Cloudflare returns it
              type: str
            pool_default_weight:
              description:
                - The default weight for pools not listed in V(pool_weights). The declarative alternative to
                  V(random_steering.default_weight); mutually exclusive with V(random_steering).
              returned: when Cloudflare returns it
              type: float
            pool_weights:
              description:
                - A mapping of pool IDs to custom weights, relative to the other pools. The declarative
                  alternative to V(random_steering.pool_weights); mutually exclusive with V(random_steering).
              returned: when Cloudflare returns it
              type: dict
            pools:
              description:
                - A flat, ordered list of pool IDs to route the matched audience to. Replaces the resolved
                  topology with exactly these pools. Mutually exclusive with V(fixed_response).
              returned: when Cloudflare returns it
              type: list
              elements: str
            steering_policy:
              description:
                - Steering Policy for this load balancer.
                - 'V("off"): Use V(default_pools).'
              returned: when Cloudflare returns it
              type: str
    pop_pools:
      description:
        - The pools to use for each Cloudflare data centre. Enterprise only.
      returned: when Cloudflare returns it
      type: dict
    proxied:
      description:
        - Whether traffic goes through Cloudflare.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    random_steering:
      description:
        - Configures pool weights.
        - 'V(steering_policy="random"): A random pool is selected with probability proportional to pool
          weights.'
      returned: when Cloudflare returns it
      type: dict
      contains:
        default_weight:
          description:
            - The default weight for pools in the load balancer that are not specified in the pool_weights
              map.
          returned: when Cloudflare returns it
          type: float
        pool_weights:
          description:
            - A mapping of pool IDs to custom weights. The weight is relative to other pools in the load
              balancer.
          returned: when Cloudflare returns it
          type: dict
    region_pools:
      description:
        - The pools to use for each region.
      returned: when Cloudflare returns it
      type: dict
    rules:
      description:
        - 'BETA Field Not General Access: A list of rules for this load balancer to execute.'
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        condition:
          description:
            - The condition expressions to evaluate. If the condition evaluates to true, the overrides or
              fixed_response in this rule will be applied. An empty condition is always true. For more details
              on condition expressions, please see
              U(https://developers.cloudflare.com/load-balancing/understand-basics/load-balancing-rules/expressions).
          returned: when Cloudflare returns it
          type: str
        disabled:
          description:
            - Disable this specific rule. It will no longer be evaluated by this load balancer.
          returned: when Cloudflare returns it
          type: bool
        fixed_response:
          description:
            - A collection of fields used to directly respond to the eyeball instead of routing to a pool. If
              a fixed_response is supplied the rule will be marked as terminates.
          returned: when Cloudflare returns it
          type: dict
          contains:
            content_type:
              description:
                - The http 'Content-Type' header to include in the response.
              returned: when Cloudflare returns it
              type: str
            location:
              description:
                - The http 'Location' header to include in the response.
              returned: when Cloudflare returns it
              type: str
            message_body:
              description:
                - Text to include as the http body.
              returned: when Cloudflare returns it
              type: str
            status_code:
              description:
                - The http status code to respond with.
              returned: when Cloudflare returns it
              type: int
        name:
          description:
            - Name of this rule. Only used for human readability.
          returned: when Cloudflare returns it
          type: str
        overrides:
          description:
            - A collection of overrides to apply to the load balancer when this rule's condition is true. All
              fields are optional.
          returned: when Cloudflare returns it
          type: dict
          contains:
            adaptive_routing:
              description:
                - Controls features that modify the routing of requests to pools and origins in response to
                  dynamic conditions, such as during the interval between active health monitoring requests.
                  For example, zero-downtime failover occurs immediately when an origin becomes unavailable
                  due to HTTP 521, 522, or 523 response codes. If there is another healthy origin in the same
                  pool, the request is retried once against this alternate origin.
              returned: when Cloudflare returns it
              type: dict
              contains:
                failover_across_pools:
                  description:
                    - Extends zero-downtime failover of requests to healthy origins from alternate pools, when
                      no healthy alternate exists in the same pool, according to the failover order defined by
                      traffic and origin steering. When set false (the default) zero-downtime failover will
                      only occur between origins within the same pool. See V(session_affinity_attributes) for
                      control over when sessions are broken or reassigned.
                  returned: when Cloudflare returns it
                  type: bool
            country_pools:
              description:
                - A mapping of country codes to a list of pool IDs (ordered by their failover priority) for
                  the given country. Any country not explicitly defined will fall back to using the
                  corresponding region_pool mapping if it exists else to default_pools.
              returned: when Cloudflare returns it
              type: dict
            default_pools:
              description:
                - A list of pool IDs ordered by their failover priority. Pools defined here are used by
                  default, or when region_pools are not configured for a given region.
              returned: when Cloudflare returns it
              type: list
              elements: str
            fallback_pool:
              description:
                - The pool ID to use when all other pools are detected as unhealthy.
              returned: when Cloudflare returns it
              type: str
            location_strategy:
              description:
                - Controls location-based steering for non-proxied requests. See V(steering_policy) to learn
                  how steering is affected.
              returned: when Cloudflare returns it
              type: dict
              contains:
                mode:
                  description:
                    - Determines the authoritative location when ECS is not preferred, does not exist in the
                      request, or its GeoIP lookup is unsuccessful.
                    - 'V("pop"): Use the Cloudflare PoP location.'
                  returned: when Cloudflare returns it
                  type: str
                prefer_ecs:
                  description:
                    - Whether the EDNS Client Subnet (ECS) GeoIP should be preferred as the authoritative
                      location.
                    - 'V("always"): Always prefer ECS.'
                  returned: when Cloudflare returns it
                  type: str
            pop_pools:
              description:
                - 'Enterprise only: A mapping of Cloudflare PoP identifiers to a list of pool IDs (ordered by
                  their failover priority) for the PoP (datacenter). Any PoPs not explicitly defined will fall
                  back to using the corresponding country_pool, then region_pool mapping if it exists else to
                  default_pools.'
              returned: when Cloudflare returns it
              type: dict
            random_steering:
              description:
                - Configures pool weights for a rule override. An omitted default_weight inherits the load
                  balancer's default weight.
                - 'V(steering_policy="random"): A random pool is selected with probability proportional to
                  pool weights.'
              returned: when Cloudflare returns it
              type: dict
              contains:
                default_weight:
                  description:
                    - The default weight for pools in the load balancer that are not specified in the
                      pool_weights map. An omitted value inherits the load balancer's default weight.
                  returned: when Cloudflare returns it
                  type: float
                pool_weights:
                  description:
                    - A mapping of pool IDs to custom weights. The weight is relative to other pools in the
                      load balancer.
                  returned: when Cloudflare returns it
                  type: dict
            region_pools:
              description:
                - A mapping of region codes to a list of pool IDs (ordered by their failover priority) for the
                  given region. Any regions not explicitly defined will fall back to using default_pools.
              returned: when Cloudflare returns it
              type: dict
            session_affinity:
              description:
                - 'Specifies the type of session affinity the load balancer should use unless specified as
                  V("none"). The supported types are: - V("cookie"): On the first request to a proxied load
                  balancer, a cookie is generated, encoding information of which origin the request will be
                  forwarded to. Subsequent requests, by the same client to the same load balancer, will be
                  sent to the origin server the cookie encodes, for the duration of the cookie and as long as
                  the origin server remains healthy. If the cookie has expired or the origin server is
                  unhealthy, then a new origin server is calculated and used. - V("ip_cookie"): Behaves the
                  same as V("cookie") except the initial origin selection is stable and based on the client''s
                  ip address. - V("header"): On the first request to a proxied load balancer, a session key
                  based on the configured HTTP headers (see V(session_affinity_attributes.headers)) is
                  generated, encoding the request headers used for storing in the load balancer session state
                  which origin the request will be forwarded to. Subsequent requests to the load balancer with
                  the same headers will be sent to the same origin server, for the duration of the session and
                  as long as the origin server remains healthy. If the session has been idle for the duration
                  of V(session_affinity_ttl) seconds or the origin server is unhealthy, then a new origin
                  server is calculated and used. See V(headers) in V(session_affinity_attributes) for
                  additional required configuration.'
              returned: when Cloudflare returns it
              type: str
            session_affinity_attributes:
              description:
                - Configures attributes for session affinity.
              returned: when Cloudflare returns it
              type: dict
              contains:
                drain_duration:
                  description:
                    - Configures the drain duration in seconds. This field is only used when session affinity
                      is enabled on the load balancer.
                  returned: when Cloudflare returns it
                  type: float
                headers:
                  description:
                    - 'Configures the names of HTTP headers to base session affinity on when header
                      V(session_affinity) is enabled. At least one HTTP header name must be provided. To
                      specify the exact cookies to be used, include an item in the following format:
                      V("cookie:<cookie-name-1>,<cookie-name-2>") (example) where everything after the colon
                      is a comma-separated list of cookie names. Providing only V("cookie") will result in all
                      cookies being used. The default max number of HTTP header names that can be provided
                      depends on your plan: 5 for Enterprise, 1 for all other plans.'
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
                require_all_headers:
                  description:
                    - 'When header V(session_affinity) is enabled, this option can be used to specify how HTTP
                      headers on load balancing requests will be used. The supported values are: - V("true"):
                      Load balancing requests must contain *all* of the HTTP headers specified by the
                      V(headers) session affinity attribute, otherwise sessions aren''t created. - V("false"):
                      Load balancing requests must contain *at least one* of the HTTP headers specified by the
                      V(headers) session affinity attribute, otherwise sessions aren''t created.'
                  returned: when Cloudflare returns it
                  type: bool
                samesite:
                  description:
                    - 'Configures the SameSite attribute on session affinity cookie. Value "Auto" will be
                      translated to "Lax" or "None" depending if Always Use HTTPS is enabled. Note: when using
                      value "None", the secure attribute can not be set to "Never".'
                  returned: when Cloudflare returns it
                  type: str
                secure:
                  description:
                    - Configures the Secure attribute on session affinity cookie. Value "Always" indicates the
                      Secure attribute will be set in the Set-Cookie header, "Never" indicates the Secure
                      attribute will not be set, and "Auto" will set the Secure attribute depending if Always
                      Use HTTPS is enabled.
                  returned: when Cloudflare returns it
                  type: str
                zero_downtime_failover:
                  description:
                    - 'Configures the zero-downtime failover between origins within a pool when session
                      affinity is enabled. This feature is currently incompatible with Argo, Tiered Cache, and
                      Bandwidth Alliance. The supported values are: - V("none"): No failover takes place for
                      sessions pinned to the origin (default). - V("temporary"): Traffic will be sent to
                      another other healthy origin until the originally pinned origin is available; note that
                      this can potentially result in heavy origin flapping. - V("sticky"): The session
                      affinity cookie is updated and subsequent requests are sent to the new origin. Note:
                      Zero-downtime failover with sticky sessions is currently not supported for session
                      affinity by header.'
                  returned: when Cloudflare returns it
                  type: str
            session_affinity_ttl:
              description:
                - 'Time, in seconds, until a client''s session expires after being created. Once the expiry
                  time has been reached, subsequent requests may get sent to a different origin server. The
                  accepted ranges per V(session_affinity) policy are: - V("cookie") / V("ip_cookie"): The
                  current default of 23 hours will be used unless explicitly set. The accepted range of values
                  is between [1800, 604800]. - V("header"): The current default of 1800 seconds will be used
                  unless explicitly set. The accepted range of values is between [30, 3600]. Note: With
                  session affinity by header, sessions only expire after they haven''t been used for the
                  number of seconds specified.'
              returned: when Cloudflare returns it
              type: float
            steering_policy:
              description:
                - Steering Policy for this load balancer.
                - 'V("off"): Use V(default_pools).'
              returned: when Cloudflare returns it
              type: str
            ttl:
              description:
                - Time to live (TTL) of the DNS entry for the IP address returned by this load balancer. This
                  only applies to gray-clouded (unproxied) load balancers.
              returned: when Cloudflare returns it
              type: float
        priority:
          description:
            - The order in which rules should be executed in relation to each other. Lower values are executed
              first. Values do not need to be sequential. If all priorities are omitted or zero, the API
              assigns priorities based on the array order of the rules field.
          returned: when Cloudflare returns it
          type: int
        terminates:
          description:
            - If this rule's condition is true, this causes rule evaluation to stop after processing this
              rule.
          returned: when Cloudflare returns it
          type: bool
    session_affinity:
      description:
        - 'Specifies the type of session affinity the load balancer should use unless specified as V("none").
          The supported types are: - V("cookie"): On the first request to a proxied load balancer, a cookie is
          generated, encoding information of which origin the request will be forwarded to. Subsequent
          requests, by the same client to the same load balancer, will be sent to the origin server the cookie
          encodes, for the duration of the cookie and as long as the origin server remains healthy. If the
          cookie has expired or the origin server is unhealthy, then a new origin server is calculated and
          used. - V("ip_cookie"): Behaves the same as V("cookie") except the initial origin selection is
          stable and based on the client''s ip address. - V("header"): On the first request to a proxied load
          balancer, a session key based on the configured HTTP headers (see
          V(session_affinity_attributes.headers)) is generated, encoding the request headers used for storing
          in the load balancer session state which origin the request will be forwarded to. Subsequent
          requests to the load balancer with the same headers will be sent to the same origin server, for the
          duration of the session and as long as the origin server remains healthy. If the session has been
          idle for the duration of V(session_affinity_ttl) seconds or the origin server is unhealthy, then a
          new origin server is calculated and used. See V(headers) in V(session_affinity_attributes) for
          additional required configuration.'
      returned: when Cloudflare returns it
      type: str
      sample: cookie
    session_affinity_attributes:
      description:
        - Configures attributes for session affinity.
      returned: when Cloudflare returns it
      type: dict
      contains:
        drain_duration:
          description:
            - Configures the drain duration in seconds. This field is only used when session affinity is
              enabled on the load balancer.
          returned: when Cloudflare returns it
          type: int
        headers:
          description:
            - 'Configures the names of HTTP headers to base session affinity on when header
              V(session_affinity) is enabled. At least one HTTP header name must be provided. To specify the
              exact cookies to be used, include an item in the following format:
              V("cookie:<cookie-name-1>,<cookie-name-2>") (example) where everything after the colon is a
              comma-separated list of cookie names. Providing only V("cookie") will result in all cookies
              being used. The default max number of HTTP header names that can be provided depends on your
              plan: 5 for Enterprise, 1 for all other plans.'
          returned: when Cloudflare returns it
          type: list
          elements: str
        require_all_headers:
          description:
            - 'When header V(session_affinity) is enabled, this option can be used to specify how HTTP headers
              on load balancing requests will be used. The supported values are: - V("true"): Load balancing
              requests must contain *all* of the HTTP headers specified by the V(headers) session affinity
              attribute, otherwise sessions aren''t created. - V("false"): Load balancing requests must
              contain *at least one* of the HTTP headers specified by the V(headers) session affinity
              attribute, otherwise sessions aren''t created.'
          returned: when Cloudflare returns it
          type: bool
        samesite:
          description:
            - 'Configures the SameSite attribute on session affinity cookie. Value "Auto" will be translated
              to "Lax" or "None" depending if Always Use HTTPS is enabled. Note: when using value "None", the
              secure attribute can not be set to "Never".'
          returned: when Cloudflare returns it
          type: str
        secure:
          description:
            - Configures the Secure attribute on session affinity cookie. Value "Always" indicates the Secure
              attribute will be set in the Set-Cookie header, "Never" indicates the Secure attribute will not
              be set, and "Auto" will set the Secure attribute depending if Always Use HTTPS is enabled.
          returned: when Cloudflare returns it
          type: str
        zero_downtime_failover:
          description:
            - 'Configures the zero-downtime failover between origins within a pool when session affinity is
              enabled. This feature is currently incompatible with Argo, Tiered Cache, and Bandwidth Alliance.
              The supported values are: - V("none"): No failover takes place for sessions pinned to the origin
              (default). - V("temporary"): Traffic will be sent to another other healthy origin until the
              originally pinned origin is available; note that this can potentially result in heavy origin
              flapping. - V("sticky"): The session affinity cookie is updated and subsequent requests are sent
              to the new origin. Note: Zero-downtime failover with sticky sessions is currently not supported
              for session affinity by header.'
          returned: when Cloudflare returns it
          type: str
    session_affinity_ttl:
      description:
        - 'Time, in seconds, until a client''s session expires after being created. Once the expiry time has
          been reached, subsequent requests may get sent to a different origin server. The accepted ranges per
          V(session_affinity) policy are: - V("cookie") / V("ip_cookie"): The current default of 23 hours will
          be used unless explicitly set. The accepted range of values is between [1800, 604800]. -
          V("header"): The current default of 1800 seconds will be used unless explicitly set. The accepted
          range of values is between [30, 3600]. Note: With session affinity by header, sessions only expire
          after they haven''t been used for the number of seconds specified.'
      returned: when Cloudflare returns it
      type: int
      sample: 1800
    steering_policy:
      description:
        - How to choose a pool.
      returned: when Cloudflare returns it
      type: str
      sample: dynamic_latency
    ttl:
      description:
        - How many seconds resolvers can cache the answer. Only used when V(proxied) is off.
      returned: when Cloudflare returns it
      type: int
      sample: 30
    zone_id:
      description:
        - The zone ID.
      returned: when Cloudflare returns it
      type: str
    zone_name:
      description:
        - The zone name.
      returned: when Cloudflare returns it
      type: str
      sample: example.com
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module

DEFINITION = {
    "name": "load_balancer",
    "fields": {
        "adaptive_routing": {"fields": {"failover_across_pools": {}}},
        "country_pools": {"map": True, "ref": "pool"},
        "default_pools": {"ref": "pool"},
        "description": {},
        "enabled": {},
        "fallback_pool": {"ref": "pool"},
        "location_strategy": {"fields": {"mode": {"nocase": True}, "prefer_ecs": {"nocase": True}}},
        "name": {"nocase": True},
        "networks": {"unordered": True},
        "pool_sets": {
            "fields": {
                "disabled": {"default": False},
                "fixed_response": {
                    "fields": {"content_type": {}, "location": {}, "message_body": {}, "status_code": {}}
                },
                "match": {
                    "kept": True,
                    "fields": {
                        "default": {"default": False},
                        "topology": {"kept": True, "fields": {"countries": {}, "pops": {}, "regions": {}}},
                    },
                },
                "name": {},
                "overrides": {
                    "kept": True,
                    "fields": {
                        "fallback_pool": {},
                        "pool_default_weight": {"kept": True},
                        "pool_weights": {"map": True, "kept": True},
                        "pools": {"kept": True},
                        "steering_policy": {"nocase": True, "kept": True},
                    },
                },
            }
        },
        "pop_pools": {"map": True, "ref": "pool"},
        "proxied": {},
        "random_steering": {"fields": {"default_weight": {}, "pool_weights": {"map": True}}},
        "region_pools": {"map": True, "ref": "pool"},
        "rules": {
            "fields": {
                "condition": {},
                "disabled": {"default": False},
                "fixed_response": {
                    "fields": {"content_type": {}, "location": {}, "message_body": {}, "status_code": {}}
                },
                "name": {},
                "overrides": {
                    "kept": True,
                    "fields": {
                        "adaptive_routing": {"kept": True, "fields": {"failover_across_pools": {"kept": True}}},
                        "country_pools": {"map": True, "ref": "pool", "kept": True},
                        "default_pools": {"ref": "pool"},
                        "fallback_pool": {"ref": "pool"},
                        "location_strategy": {
                            "kept": True,
                            "fields": {
                                "mode": {"nocase": True, "kept": True},
                                "prefer_ecs": {"nocase": True, "kept": True},
                            },
                        },
                        "pop_pools": {"map": True, "ref": "pool", "kept": True},
                        "random_steering": {
                            "kept": True,
                            "fields": {"default_weight": {"kept": True}, "pool_weights": {"map": True}},
                        },
                        "region_pools": {"map": True, "ref": "pool", "kept": True},
                        "session_affinity": {"nocase": True, "kept": True},
                        "session_affinity_attributes": {
                            "kept": True,
                            "fields": {
                                "drain_duration": {"kept": True},
                                "headers": {"kept": True},
                                "require_all_headers": {"default": False},
                                "samesite": {"nocase": True, "default": "Auto"},
                                "secure": {"nocase": True, "default": "Auto"},
                                "zero_downtime_failover": {"nocase": True, "default": "none"},
                            },
                        },
                        "session_affinity_ttl": {"kept": True},
                        "steering_policy": {"nocase": True, "kept": True},
                        "ttl": {"kept": True},
                    },
                },
                "priority": {"kept": True},
                "terminates": {},
            }
        },
        "session_affinity": {"nocase": True},
        "session_affinity_attributes": {
            "fields": {
                "drain_duration": {},
                "headers": {"unordered": True},
                "require_all_headers": {},
                "samesite": {"nocase": True},
                "secure": {"nocase": True},
                "zero_downtime_failover": {"nocase": True},
            }
        },
        "session_affinity_ttl": {},
        "steering_policy": {"nocase": True},
        "ttl": {"hidden": True},
    },
    "create": ["POST", "/{scope}/load_balancers"],
    "read": ["GET", "/{scope}/load_balancers/{id}"],
    "update": ["PUT", "/{scope}/load_balancers/{id}"],
    "delete": ["DELETE", "/{scope}/load_balancers/{id}"],
    "list": "/{scope}/load_balancers",
    "match": ["name"],
    "required": ["default_pools", "fallback_pool", "name"],
    "defaults": {"enabled": True, "proxied": False, "session_affinity": "none"},
    "targets": {
        "pool": {
            "label": "load balancing pool",
            "list": "/accounts/{account_id}/load_balancers/pools",
            "name": "name",
            "id": "id",
        }
    },
}

ARGUMENT_SPEC = {
    "account_id": dict(type="str"),
    "zone_id": dict(type="str"),
    "id": dict(type="str"),
    "adaptive_routing": dict(
        type="dict",
        options={
            "failover_across_pools": dict(type="bool"),
        },
    ),
    "country_pools": dict(type="dict"),
    "default_pools": dict(type="list", elements="str"),
    "description": dict(type="str"),
    "enabled": dict(type="bool"),
    "fallback_pool": dict(type="str"),
    "location_strategy": dict(
        type="dict",
        options={
            "mode": dict(type="str", choices=["pop", "resolver_ip"]),
            "prefer_ecs": dict(type="str", choices=["always", "never", "proximity", "geo"]),
        },
    ),
    "name": dict(type="str"),
    "networks": dict(type="list", elements="str"),
    "pool_sets": dict(
        type="list",
        elements="dict",
        options={
            "disabled": dict(type="bool"),
            "fixed_response": dict(
                type="dict",
                options={
                    "content_type": dict(type="str"),
                    "location": dict(type="str"),
                    "message_body": dict(type="str"),
                    "status_code": dict(type="int"),
                },
            ),
            "match": dict(
                type="dict",
                options={
                    "default": dict(type="bool"),
                    "topology": dict(
                        type="dict",
                        options={
                            "countries": dict(type="list", elements="str"),
                            "pops": dict(type="list", elements="str"),
                            "regions": dict(type="list", elements="str"),
                        },
                    ),
                },
            ),
            "name": dict(type="str"),
            "overrides": dict(
                type="dict",
                options={
                    "fallback_pool": dict(type="str"),
                    "pool_default_weight": dict(type="float"),
                    "pool_weights": dict(type="dict"),
                    "pools": dict(type="list", elements="str"),
                    "steering_policy": dict(
                        type="str",
                        choices=[
                            "off",
                            "geo",
                            "random",
                            "dynamic_latency",
                            "proximity",
                            "least_outstanding_requests",
                            "least_connections",
                            "",
                        ],
                    ),
                },
            ),
        },
    ),
    "pop_pools": dict(type="dict"),
    "proxied": dict(type="bool"),
    "random_steering": dict(
        type="dict",
        options={
            "default_weight": dict(type="float"),
            "pool_weights": dict(type="dict"),
        },
    ),
    "region_pools": dict(type="dict"),
    "rules": dict(
        type="list",
        elements="dict",
        options={
            "condition": dict(type="str"),
            "disabled": dict(type="bool"),
            "fixed_response": dict(
                type="dict",
                options={
                    "content_type": dict(type="str"),
                    "location": dict(type="str"),
                    "message_body": dict(type="str"),
                    "status_code": dict(type="int"),
                },
            ),
            "name": dict(type="str"),
            "overrides": dict(
                type="dict",
                options={
                    "adaptive_routing": dict(
                        type="dict",
                        options={
                            "failover_across_pools": dict(type="bool"),
                        },
                    ),
                    "country_pools": dict(type="dict"),
                    "default_pools": dict(type="list", elements="str"),
                    "fallback_pool": dict(type="str"),
                    "location_strategy": dict(
                        type="dict",
                        options={
                            "mode": dict(type="str", choices=["pop", "resolver_ip"]),
                            "prefer_ecs": dict(type="str", choices=["always", "never", "proximity", "geo"]),
                        },
                    ),
                    "pop_pools": dict(type="dict"),
                    "random_steering": dict(
                        type="dict",
                        options={
                            "default_weight": dict(type="float"),
                            "pool_weights": dict(type="dict"),
                        },
                    ),
                    "region_pools": dict(type="dict"),
                    "session_affinity": dict(type="str", choices=["none", "cookie", "ip_cookie", "header"]),
                    "session_affinity_attributes": dict(
                        type="dict",
                        options={
                            "drain_duration": dict(type="float"),
                            "headers": dict(type="list", elements="str"),
                            "require_all_headers": dict(type="bool"),
                            "samesite": dict(type="str", choices=["Auto", "Lax", "None", "Strict"]),
                            "secure": dict(type="str", choices=["Auto", "Always", "Never"]),
                            "zero_downtime_failover": dict(type="str", choices=["none", "temporary", "sticky"]),
                        },
                    ),
                    "session_affinity_ttl": dict(type="float"),
                    "steering_policy": dict(
                        type="str",
                        choices=[
                            "off",
                            "geo",
                            "random",
                            "dynamic_latency",
                            "proximity",
                            "least_outstanding_requests",
                            "least_connections",
                            "",
                        ],
                    ),
                    "ttl": dict(type="float"),
                },
            ),
            "priority": dict(type="int"),
            "terminates": dict(type="bool"),
        },
    ),
    "session_affinity": dict(type="str", choices=["none", "cookie", "ip_cookie", "header"]),
    "session_affinity_attributes": dict(
        type="dict",
        options={
            "drain_duration": dict(type="int"),
            "headers": dict(type="list", elements="str"),
            "require_all_headers": dict(type="bool"),
            "samesite": dict(type="str", choices=["Auto", "Lax", "None", "Strict"]),
            "secure": dict(type="str", choices=["Auto", "Always", "Never"]),
            "zero_downtime_failover": dict(type="str", choices=["none", "temporary", "sticky"]),
        },
    ),
    "session_affinity_ttl": dict(type="int"),
    "steering_policy": dict(
        type="str",
        choices=[
            "off",
            "geo",
            "random",
            "dynamic_latency",
            "proximity",
            "least_outstanding_requests",
            "least_connections",
            "",
        ],
    ),
    "ttl": dict(type="int"),
    "match_on": dict(
        type="list",
        elements="str",
        choices=["fallback_pool", "name", "session_affinity", "session_affinity_ttl", "steering_policy"],
        default=["name"],
    ),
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
