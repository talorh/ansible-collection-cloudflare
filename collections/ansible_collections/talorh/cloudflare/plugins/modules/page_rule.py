#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: page_rule
short_description: Manage Cloudflare Page Rules
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Changes how Cloudflare handles URLs that match a pattern.
  - Page Rules are an older product.
  - Use M(talorh.cloudflare.ruleset) for new cache, redirect and configuration rules.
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
  id:
    description:
      - The ID of an existing Page Rule.
      - You only need it to change O(target), or when more than one object matches O(match_on).
    type: str
  actions:
    description:
      - What to do with matching requests.
      - Required when the object doesn't exist yet.
    type: dict
    suboptions:
      always_use_https:
        description:
          - The always use HTTPS.
        type: bool
      automatic_https_rewrites:
        description:
          - The automatic HTTPS rewrites.
        type: str
        choices:
          - "on"
          - "off"
      browser_cache_ttl:
        description:
          - The browser cache TTL.
          - Between 0 and 31536000.
        type: int
      browser_check:
        description:
          - The browser check.
        type: str
        choices:
          - "on"
          - "off"
      bypass_cache_on_cookie:
        description:
          - The bypass cache on cookie.
        type: str
      cache_by_device_type:
        description:
          - The cache by device type.
        type: str
        choices:
          - "on"
          - "off"
      cache_deception_armor:
        description:
          - The cache deception armor.
        type: str
        choices:
          - "on"
          - "off"
      cache_key_fields:
        description:
          - The cache key fields.
        type: dict
        suboptions:
          cookie:
            description:
              - The cookie.
            type: dict
            suboptions:
              check_presence:
                description:
                  - The check presence.
                type: list
                elements: str
              include:
                description:
                  - The include.
                type: list
                elements: str
          header:
            description:
              - The header.
            type: dict
            suboptions:
              check_presence:
                description:
                  - The check presence.
                type: list
                elements: str
              exclude:
                description:
                  - The exclude.
                type: list
                elements: str
              include:
                description:
                  - The include.
                type: list
                elements: str
          host:
            description:
              - The host.
            type: dict
            suboptions:
              resolved:
                description:
                  - The resolved.
                  - Cloudflare uses V(false) if you never set it.
                type: bool
          query_string:
            description:
              - The query string.
            type: dict
            suboptions:
              exclude:
                description:
                  - The exclude.
                type: list
                elements: str
              include:
                description:
                  - The include.
                type: list
                elements: str
          user:
            description:
              - The user.
            type: dict
            suboptions:
              device_type:
                description:
                  - The device type.
                  - Cloudflare uses V(false) if you never set it.
                type: bool
              geo:
                description:
                  - The geo.
                  - Cloudflare uses V(false) if you never set it.
                type: bool
              lang:
                description:
                  - The lang.
                  - Cloudflare uses V(false) if you never set it.
                type: bool
      cache_level:
        description:
          - The cache level.
        type: str
        choices:
          - bypass
          - basic
          - simplified
          - aggressive
          - cache_everything
      cache_on_cookie:
        description:
          - The cache on cookie.
        type: str
      cache_ttl_by_status:
        description:
          - The cache TTL by status.
        type: dict
      disable_apps:
        description:
          - The disable apps.
        type: bool
      disable_performance:
        description:
          - The disable performance.
        type: bool
      disable_security:
        description:
          - The disable security.
        type: bool
      disable_zaraz:
        description:
          - The disable zaraz.
        type: bool
      edge_cache_ttl:
        description:
          - The edge cache TTL.
          - Between 0 and 31536000.
        type: int
      email_obfuscation:
        description:
          - The email obfuscation.
        type: str
        choices:
          - "on"
          - "off"
      explicit_cache_control:
        description:
          - The explicit cache control.
        type: str
        choices:
          - "on"
          - "off"
      forwarding_url:
        description:
          - The forwarding URL.
        type: dict
        suboptions:
          status_code:
            description:
              - The status code.
            type: int
            required: true
          url:
            description:
              - The URL.
            type: str
            required: true
      host_header_override:
        description:
          - The host header override.
        type: str
      ip_geolocation:
        description:
          - The IP geolocation.
        type: str
        choices:
          - "on"
          - "off"
      mirage:
        description:
          - The mirage.
        type: str
        choices:
          - "on"
          - "off"
      opportunistic_encryption:
        description:
          - The opportunistic encryption.
        type: str
        choices:
          - "on"
          - "off"
      origin_error_page_pass_thru:
        description:
          - The origin error page pass thru.
        type: str
        choices:
          - "on"
          - "off"
      polish:
        description:
          - The polish.
        type: str
        choices:
          - "off"
          - lossless
          - lossy
      resolve_override:
        description:
          - The resolve override.
        type: str
      respect_strong_etag:
        description:
          - The respect strong etag.
        type: str
        choices:
          - "on"
          - "off"
      response_buffering:
        description:
          - The response buffering.
        type: str
        choices:
          - "on"
          - "off"
      rocket_loader:
        description:
          - The rocket loader.
        type: str
        choices:
          - "on"
          - "off"
      security_level:
        description:
          - The security level.
        type: str
        choices:
          - "off"
          - essentially_off
          - low
          - medium
          - high
          - under_attack
      sort_query_string_for_cache:
        description:
          - The sort query string for cache.
        type: str
        choices:
          - "on"
          - "off"
      ssl:
        description:
          - The SSL.
        type: str
        choices:
          - "off"
          - flexible
          - full
          - strict
          - origin_pull
      true_client_ip_header:
        description:
          - The true client IP header.
        type: str
        choices:
          - "on"
          - "off"
      waf:
        description:
          - The WAF.
        type: str
        choices:
          - "on"
          - "off"
  priority:
    description:
      - Rules with a higher number run first.
      - Cloudflare uses V(1) if you never set it.
    type: int
  status:
    description:
      - Whether the rule runs.
      - Cloudflare uses V(disabled) if you never set it.
    type: str
    choices:
      - active
      - disabled
  target:
    description:
      - The URL pattern to match, such as V(example.com/images/*).
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing Page Rule when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - priority
      - target
    default:
      - target
  state:
    description:
      - Whether the Page Rule should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Page Rules Write) permission.
seealso:
  - name: Cloudflare documentation for Page Rules
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/rules/page-rules/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Cache everything under images
  talorh.cloudflare.page_rule:
    zone_id: example.com
    target: example.com/images/*
    status: active
    priority: 1
    actions:
      cache_level: cache_everything
      edge_cache_ttl: 86400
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
    actions:
      description:
        - What to do with matching requests.
      returned: when Cloudflare returns it
      type: dict
      contains:
        always_use_https:
          description:
            - The always use HTTPS.
          returned: when Cloudflare returns it
          type: bool
        automatic_https_rewrites:
          description:
            - The automatic HTTPS rewrites.
          returned: when Cloudflare returns it
          type: str
        browser_cache_ttl:
          description:
            - The browser cache TTL.
          returned: when Cloudflare returns it
          type: int
        browser_check:
          description:
            - The browser check.
          returned: when Cloudflare returns it
          type: str
        bypass_cache_on_cookie:
          description:
            - The bypass cache on cookie.
          returned: when Cloudflare returns it
          type: str
        cache_by_device_type:
          description:
            - The cache by device type.
          returned: when Cloudflare returns it
          type: str
        cache_deception_armor:
          description:
            - The cache deception armor.
          returned: when Cloudflare returns it
          type: str
        cache_key_fields:
          description:
            - The cache key fields.
          returned: when Cloudflare returns it
          type: dict
          contains:
            cookie:
              description:
                - The cookie.
              returned: when Cloudflare returns it
              type: dict
              contains:
                check_presence:
                  description:
                    - The check presence.
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
                include:
                  description:
                    - The include.
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
            header:
              description:
                - The header.
              returned: when Cloudflare returns it
              type: dict
              contains:
                check_presence:
                  description:
                    - The check presence.
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
                exclude:
                  description:
                    - The exclude.
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
                include:
                  description:
                    - The include.
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
            host:
              description:
                - The host.
              returned: when Cloudflare returns it
              type: dict
              contains:
                resolved:
                  description:
                    - The resolved.
                  returned: when Cloudflare returns it
                  type: bool
            query_string:
              description:
                - The query string.
              returned: when Cloudflare returns it
              type: dict
              contains:
                exclude:
                  description:
                    - The exclude.
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
                include:
                  description:
                    - The include.
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
            user:
              description:
                - The user.
              returned: when Cloudflare returns it
              type: dict
              contains:
                device_type:
                  description:
                    - The device type.
                  returned: when Cloudflare returns it
                  type: bool
                geo:
                  description:
                    - The geo.
                  returned: when Cloudflare returns it
                  type: bool
                lang:
                  description:
                    - The lang.
                  returned: when Cloudflare returns it
                  type: bool
        cache_level:
          description:
            - The cache level.
          returned: when Cloudflare returns it
          type: str
        cache_on_cookie:
          description:
            - The cache on cookie.
          returned: when Cloudflare returns it
          type: str
        cache_ttl_by_status:
          description:
            - The cache TTL by status.
          returned: when Cloudflare returns it
          type: dict
        disable_apps:
          description:
            - The disable apps.
          returned: when Cloudflare returns it
          type: bool
        disable_performance:
          description:
            - The disable performance.
          returned: when Cloudflare returns it
          type: bool
        disable_security:
          description:
            - The disable security.
          returned: when Cloudflare returns it
          type: bool
        disable_zaraz:
          description:
            - The disable zaraz.
          returned: when Cloudflare returns it
          type: bool
        edge_cache_ttl:
          description:
            - The edge cache TTL.
          returned: when Cloudflare returns it
          type: int
        email_obfuscation:
          description:
            - The email obfuscation.
          returned: when Cloudflare returns it
          type: str
        explicit_cache_control:
          description:
            - The explicit cache control.
          returned: when Cloudflare returns it
          type: str
        forwarding_url:
          description:
            - The forwarding URL.
          returned: when Cloudflare returns it
          type: dict
          contains:
            status_code:
              description:
                - The status code.
              returned: when Cloudflare returns it
              type: int
            url:
              description:
                - The URL.
              returned: when Cloudflare returns it
              type: str
        host_header_override:
          description:
            - The host header override.
          returned: when Cloudflare returns it
          type: str
        ip_geolocation:
          description:
            - The IP geolocation.
          returned: when Cloudflare returns it
          type: str
        mirage:
          description:
            - The mirage.
          returned: when Cloudflare returns it
          type: str
        opportunistic_encryption:
          description:
            - The opportunistic encryption.
          returned: when Cloudflare returns it
          type: str
        origin_error_page_pass_thru:
          description:
            - The origin error page pass thru.
          returned: when Cloudflare returns it
          type: str
        polish:
          description:
            - The polish.
          returned: when Cloudflare returns it
          type: str
        resolve_override:
          description:
            - The resolve override.
          returned: when Cloudflare returns it
          type: str
        respect_strong_etag:
          description:
            - The respect strong etag.
          returned: when Cloudflare returns it
          type: str
        response_buffering:
          description:
            - The response buffering.
          returned: when Cloudflare returns it
          type: str
        rocket_loader:
          description:
            - The rocket loader.
          returned: when Cloudflare returns it
          type: str
        security_level:
          description:
            - The security level.
          returned: when Cloudflare returns it
          type: str
        sort_query_string_for_cache:
          description:
            - The sort query string for cache.
          returned: when Cloudflare returns it
          type: str
        ssl:
          description:
            - The SSL.
          returned: when Cloudflare returns it
          type: str
        true_client_ip_header:
          description:
            - The true client IP header.
          returned: when Cloudflare returns it
          type: str
        waf:
          description:
            - The WAF.
          returned: when Cloudflare returns it
          type: str
    created_on:
      description:
        - The timestamp of when the Page Rule was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
      sample: 023e105f4ecef8ad9ca31a8372d0c353
    modified_on:
      description:
        - The timestamp of when the Page Rule was last modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    priority:
      description:
        - Rules with a higher number run first.
      returned: when Cloudflare returns it
      type: int
    status:
      description:
        - Whether the rule runs.
      returned: when Cloudflare returns it
      type: str
      sample: active
    target:
      description:
        - The URL pattern to match, such as V(example.com/images/*).
      returned: when Cloudflare returns it
      type: str
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.security import PageRule
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "page_rule",
    "fields": {
        "actions": {
            "fields": {
                "always_use_https": {},
                "automatic_https_rewrites": {"nocase": True},
                "browser_cache_ttl": {},
                "browser_check": {"nocase": True},
                "bypass_cache_on_cookie": {},
                "cache_by_device_type": {"nocase": True},
                "cache_deception_armor": {"nocase": True},
                "cache_key_fields": {
                    "fields": {
                        "cookie": {"fields": {"check_presence": {}, "include": {}}},
                        "header": {"fields": {"check_presence": {}, "exclude": {}, "include": {}}},
                        "host": {"fields": {"resolved": {}}},
                        "query_string": {"fields": {"exclude": {}, "include": {}}},
                        "user": {"fields": {"device_type": {}, "geo": {}, "lang": {}}},
                    }
                },
                "cache_level": {"nocase": True},
                "cache_on_cookie": {},
                "cache_ttl_by_status": {"map": True},
                "disable_apps": {},
                "disable_performance": {},
                "disable_security": {},
                "disable_zaraz": {},
                "edge_cache_ttl": {},
                "email_obfuscation": {"nocase": True},
                "explicit_cache_control": {"nocase": True},
                "forwarding_url": {"fields": {"status_code": {}, "url": {}}},
                "host_header_override": {},
                "ip_geolocation": {"nocase": True},
                "mirage": {"nocase": True},
                "opportunistic_encryption": {"nocase": True},
                "origin_error_page_pass_thru": {"nocase": True},
                "polish": {"nocase": True},
                "resolve_override": {},
                "respect_strong_etag": {"nocase": True},
                "response_buffering": {"nocase": True},
                "rocket_loader": {"nocase": True},
                "security_level": {"nocase": True},
                "sort_query_string_for_cache": {"nocase": True},
                "ssl": {"nocase": True},
                "true_client_ip_header": {"nocase": True},
                "waf": {"nocase": True},
            }
        },
        "priority": {},
        "status": {"nocase": True},
        "target": {},
    },
    "create": ["POST", "/zones/{zone_id}/pagerules"],
    "read": ["GET", "/zones/{zone_id}/pagerules/{id}"],
    "update": ["PUT", "/zones/{zone_id}/pagerules/{id}"],
    "delete": ["DELETE", "/zones/{zone_id}/pagerules/{id}"],
    "list": "/zones/{zone_id}/pagerules",
    "match": ["target"],
    "required": ["actions", "target"],
    "defaults": {"priority": 1, "status": "disabled"},
    "missing": [1002],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "id": dict(type="str"),
    "actions": dict(
        type="dict",
        options={
            "always_use_https": dict(type="bool"),
            "automatic_https_rewrites": dict(type="str", choices=["on", "off"]),
            "browser_cache_ttl": dict(type="int"),
            "browser_check": dict(type="str", choices=["on", "off"]),
            "bypass_cache_on_cookie": dict(type="str", no_log=False),
            "cache_by_device_type": dict(type="str", choices=["on", "off"]),
            "cache_deception_armor": dict(type="str", choices=["on", "off"]),
            "cache_key_fields": dict(
                type="dict",
                options={
                    "cookie": dict(
                        type="dict",
                        options={
                            "check_presence": dict(type="list", elements="str"),
                            "include": dict(type="list", elements="str"),
                        },
                    ),
                    "header": dict(
                        type="dict",
                        options={
                            "check_presence": dict(type="list", elements="str"),
                            "exclude": dict(type="list", elements="str"),
                            "include": dict(type="list", elements="str"),
                        },
                    ),
                    "host": dict(
                        type="dict",
                        options={
                            "resolved": dict(type="bool"),
                        },
                    ),
                    "query_string": dict(
                        type="dict",
                        options={
                            "exclude": dict(type="list", elements="str"),
                            "include": dict(type="list", elements="str"),
                        },
                    ),
                    "user": dict(
                        type="dict",
                        options={
                            "device_type": dict(type="bool"),
                            "geo": dict(type="bool"),
                            "lang": dict(type="bool"),
                        },
                    ),
                },
                no_log=False,
            ),
            "cache_level": dict(
                type="str", choices=["bypass", "basic", "simplified", "aggressive", "cache_everything"]
            ),
            "cache_on_cookie": dict(type="str"),
            "cache_ttl_by_status": dict(type="dict"),
            "disable_apps": dict(type="bool"),
            "disable_performance": dict(type="bool"),
            "disable_security": dict(type="bool"),
            "disable_zaraz": dict(type="bool"),
            "edge_cache_ttl": dict(type="int"),
            "email_obfuscation": dict(type="str", choices=["on", "off"]),
            "explicit_cache_control": dict(type="str", choices=["on", "off"]),
            "forwarding_url": dict(
                type="dict",
                options={
                    "status_code": dict(type="int", required=True),
                    "url": dict(type="str", required=True),
                },
            ),
            "host_header_override": dict(type="str"),
            "ip_geolocation": dict(type="str", choices=["on", "off"]),
            "mirage": dict(type="str", choices=["on", "off"]),
            "opportunistic_encryption": dict(type="str", choices=["on", "off"]),
            "origin_error_page_pass_thru": dict(type="str", choices=["on", "off"]),
            "polish": dict(type="str", choices=["off", "lossless", "lossy"]),
            "resolve_override": dict(type="str"),
            "respect_strong_etag": dict(type="str", choices=["on", "off"]),
            "response_buffering": dict(type="str", choices=["on", "off"]),
            "rocket_loader": dict(type="str", choices=["on", "off"]),
            "security_level": dict(
                type="str", choices=["off", "essentially_off", "low", "medium", "high", "under_attack"]
            ),
            "sort_query_string_for_cache": dict(type="str", choices=["on", "off"]),
            "ssl": dict(type="str", choices=["off", "flexible", "full", "strict", "origin_pull"]),
            "true_client_ip_header": dict(type="str", choices=["on", "off"]),
            "waf": dict(type="str", choices=["on", "off"]),
        },
    ),
    "priority": dict(type="int"),
    "status": dict(type="str", choices=["active", "disabled"]),
    "target": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["priority", "target"], default=["target"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=PageRule)


if __name__ == "__main__":
    main()
