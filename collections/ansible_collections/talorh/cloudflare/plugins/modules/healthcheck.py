#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: healthcheck
short_description: Manage Cloudflare standalone health checks
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Watches a server and tells you when it goes down, without moving any traffic.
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
      - The ID of an existing health check.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  address:
    description:
      - The address or hostname to check.
      - Required when the object doesn't exist yet.
    type: str
  check_regions:
    description:
      - A list of regions from which to run health checks. Null means Cloudflare will pick a default region.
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
      - IN
      - SEAS
      - NEAS
      - ALL_REGIONS
  consecutive_fails:
    description:
      - The number of consecutive fails required from a health check before changing the health to unhealthy.
      - Cloudflare uses V(1) if you never set it.
    type: int
  consecutive_successes:
    description:
      - The number of consecutive successes required from a health check before changing the health to
        healthy.
      - Cloudflare uses V(1) if you never set it.
    type: int
  description:
    description:
      - A human-readable description of the health check.
    type: str
  http_config:
    description:
      - Parameters specific to an HTTP or HTTPS health check.
    type: dict
    suboptions:
      allow_insecure:
        description:
          - Do not validate the certificate when the health check uses HTTPS.
          - Cloudflare uses V(false) if you never set it.
        type: bool
      expected_body:
        description:
          - A case-insensitive sub-string to look for in the response body. If this string is not found, the
            origin will be marked as unhealthy.
        type: str
      expected_codes:
        description:
          - The expected HTTP response codes (e.g. "200") or code ranges (e.g. "2xx" for all codes starting
            with 2) of the health check.
        type: list
        elements: str
      follow_redirects:
        description:
          - Follow redirects if the origin returns a 3xx status code.
          - Cloudflare uses V(false) if you never set it.
        type: bool
      header:
        description:
          - The HTTP request headers to send in the health check. It is recommended you set a Host header by
            default. The User-Agent header cannot be overridden.
        type: dict
      method:
        description:
          - The HTTP method to use for the health check.
          - Cloudflare uses V(GET) if you never set it.
        type: str
        choices:
          - GET
          - HEAD
      path:
        description:
          - The endpoint path to health check against.
          - Cloudflare uses V(/) if you never set it.
        type: str
      port:
        description:
          - Port number to connect to for the health check. Defaults to 80 if type is HTTP or 443 if type is
            HTTPS.
        type: int
  interval:
    description:
      - The interval between each health check. Shorter intervals may give quicker notifications if the origin
        status changes, but will increase load on the origin as we check from multiple locations.
      - Cloudflare uses V(60) if you never set it.
    type: int
  name:
    description:
      - A short name to identify the health check. Only alphanumeric characters, hyphens and underscores are
        allowed.
      - Required when the object doesn't exist yet.
    type: str
  retries:
    description:
      - The number of retries to attempt in case of a timeout before marking the origin as unhealthy. Retries
        are attempted immediately.
      - Cloudflare uses V(2) if you never set it.
    type: int
  suspended:
    description:
      - If suspended, no health checks are sent to the origin.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  tcp_config:
    description:
      - Parameters specific to TCP health check.
    type: dict
    suboptions:
      method:
        description:
          - The TCP connection method to use for the health check.
          - Cloudflare uses V(connection_established) if you never set it.
        type: str
        choices:
          - connection_established
      port:
        description:
          - Port number to connect to for the health check. Defaults to 80.
        type: int
  timeout:
    description:
      - The timeout (in seconds) before marking the health check as failed.
      - Cloudflare uses V(5) if you never set it.
    type: int
  type:
    description:
      - The kind of check, V(HTTP), V(HTTPS) or V(TCP).
    type: str
  match_on:
    description:
      - The options that identify an existing health check when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - address
      - consecutive_fails
      - consecutive_successes
      - interval
      - name
      - retries
      - timeout
      - type
    default:
      - name
  state:
    description:
      - Whether the health check should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Health Checks Write) permission.
  - Available on these zone plans - Pro, Business, Enterprise.
seealso:
  - name: Cloudflare documentation for standalone health checks
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/health-checks/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Watch the payment gateway
  talorh.cloudflare.healthcheck:
    zone_id: example.com
    name: payment-gateway
    address: gateway.example.com
    type: HTTPS
    interval: 60
    http_config:
      method: GET
      path: /healthz
      port: 443
      expected_codes:
        - '200'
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
    address:
      description:
        - The address or hostname to check.
      returned: when Cloudflare returns it
      type: str
      sample: www.example.com
    check_regions:
      description:
        - A list of regions from which to run health checks. Null means Cloudflare will pick a default region.
      returned: when Cloudflare returns it
      type: list
      elements: str
    consecutive_fails:
      description:
        - The number of consecutive fails required from a health check before changing the health to
          unhealthy.
      returned: when Cloudflare returns it
      type: int
    consecutive_successes:
      description:
        - The number of consecutive successes required from a health check before changing the health to
          healthy.
      returned: when Cloudflare returns it
      type: int
    created_on:
      description:
        - The created on.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    description:
      description:
        - A human-readable description of the health check.
      returned: when Cloudflare returns it
      type: str
      sample: Health check for www.example.com
    failure_reason:
      description:
        - The current failure reason if status is unhealthy.
      returned: when Cloudflare returns it
      type: str
      sample: ''
    http_config:
      description:
        - Parameters specific to an HTTP or HTTPS health check.
      returned: when Cloudflare returns it
      type: dict
      contains:
        allow_insecure:
          description:
            - Do not validate the certificate when the health check uses HTTPS.
          returned: when Cloudflare returns it
          type: bool
        expected_body:
          description:
            - A case-insensitive sub-string to look for in the response body. If this string is not found, the
              origin will be marked as unhealthy.
          returned: when Cloudflare returns it
          type: str
        expected_codes:
          description:
            - The expected HTTP response codes (e.g. "200") or code ranges (e.g. "2xx" for all codes starting
              with 2) of the health check.
          returned: when Cloudflare returns it
          type: list
          elements: str
        follow_redirects:
          description:
            - Follow redirects if the origin returns a 3xx status code.
          returned: when Cloudflare returns it
          type: bool
        header:
          description:
            - The HTTP request headers to send in the health check. It is recommended you set a Host header by
              default. The User-Agent header cannot be overridden.
          returned: when Cloudflare returns it
          type: dict
        method:
          description:
            - The HTTP method to use for the health check.
          returned: when Cloudflare returns it
          type: str
        path:
          description:
            - The endpoint path to health check against.
          returned: when Cloudflare returns it
          type: str
        port:
          description:
            - Port number to connect to for the health check. Defaults to 80 if type is HTTP or 443 if type is
              HTTPS.
          returned: when Cloudflare returns it
          type: int
    id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
      sample: 023e105f4ecef8ad9ca31a8372d0c353
    interval:
      description:
        - The interval between each health check. Shorter intervals may give quicker notifications if the
          origin status changes, but will increase load on the origin as we check from multiple locations.
      returned: when Cloudflare returns it
      type: int
    modified_on:
      description:
        - The modified on.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    name:
      description:
        - A short name to identify the health check. Only alphanumeric characters, hyphens and underscores are
          allowed.
      returned: when Cloudflare returns it
      type: str
      sample: server-1
    retries:
      description:
        - The number of retries to attempt in case of a timeout before marking the origin as unhealthy.
          Retries are attempted immediately.
      returned: when Cloudflare returns it
      type: int
    status:
      description:
        - The current status of the origin server according to the health check.
      returned: when Cloudflare returns it
      type: str
      sample: healthy
    suspended:
      description:
        - If suspended, no health checks are sent to the origin.
      returned: when Cloudflare returns it
      type: bool
    tcp_config:
      description:
        - Parameters specific to TCP health check.
      returned: when Cloudflare returns it
      type: dict
      contains:
        method:
          description:
            - The TCP connection method to use for the health check.
          returned: when Cloudflare returns it
          type: str
        port:
          description:
            - Port number to connect to for the health check. Defaults to 80.
          returned: when Cloudflare returns it
          type: int
    timeout:
      description:
        - The timeout (in seconds) before marking the health check as failed.
      returned: when Cloudflare returns it
      type: int
    type:
      description:
        - The kind of check, V(HTTP), V(HTTPS) or V(TCP).
      returned: when Cloudflare returns it
      type: str
      sample: HTTPS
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

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "healthcheck",
    "fields": {
        "address": {},
        "check_regions": {"unordered": True, "nocase": True},
        "consecutive_fails": {},
        "consecutive_successes": {},
        "description": {},
        "http_config": {
            "fields": {
                "allow_insecure": {},
                "expected_body": {},
                "expected_codes": {"unordered": True},
                "follow_redirects": {},
                "header": {"map": True},
                "method": {"nocase": True},
                "path": {},
                "port": {},
            }
        },
        "interval": {},
        "name": {},
        "retries": {},
        "suspended": {},
        "tcp_config": {"fields": {"method": {"nocase": True}, "port": {}}},
        "timeout": {},
        "type": {},
    },
    "create": ["POST", "/zones/{zone_id}/healthchecks"],
    "read": ["GET", "/zones/{zone_id}/healthchecks/{id}"],
    "update": ["PUT", "/zones/{zone_id}/healthchecks/{id}"],
    "delete": ["DELETE", "/zones/{zone_id}/healthchecks/{id}"],
    "list": "/zones/{zone_id}/healthchecks",
    "match": ["name"],
    "required": ["address", "name"],
    "defaults": {
        "consecutive_fails": 1,
        "consecutive_successes": 1,
        "interval": 60,
        "retries": 2,
        "suspended": False,
        "timeout": 5,
        "type": "HTTP",
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "id": dict(type="str"),
    "address": dict(type="str"),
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
            "IN",
            "SEAS",
            "NEAS",
            "ALL_REGIONS",
        ],
    ),
    "consecutive_fails": dict(type="int"),
    "consecutive_successes": dict(type="int"),
    "description": dict(type="str"),
    "http_config": dict(
        type="dict",
        options={
            "allow_insecure": dict(type="bool"),
            "expected_body": dict(type="str"),
            "expected_codes": dict(type="list", elements="str"),
            "follow_redirects": dict(type="bool"),
            "header": dict(type="dict"),
            "method": dict(type="str", choices=["GET", "HEAD"]),
            "path": dict(type="str"),
            "port": dict(type="int"),
        },
    ),
    "interval": dict(type="int"),
    "name": dict(type="str"),
    "retries": dict(type="int"),
    "suspended": dict(type="bool"),
    "tcp_config": dict(
        type="dict",
        options={
            "method": dict(type="str", choices=["connection_established"]),
            "port": dict(type="int"),
        },
    ),
    "timeout": dict(type="int"),
    "type": dict(type="str"),
    "match_on": dict(
        type="list",
        elements="str",
        choices=[
            "address",
            "consecutive_fails",
            "consecutive_successes",
            "interval",
            "name",
            "retries",
            "timeout",
            "type",
        ],
        default=["name"],
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
