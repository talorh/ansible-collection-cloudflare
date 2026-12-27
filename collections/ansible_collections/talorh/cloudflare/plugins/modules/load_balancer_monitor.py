#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: load_balancer_monitor
short_description: Manage Cloudflare load balancing monitors
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Defines the health check that decides whether a server can receive traffic.
  - Pools refer to it by ID.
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
      - The ID of an existing load balancing monitor.
      - You only need it to change O(description), or when more than one object matches O(match_on).
    type: str
  allow_insecure:
    description:
      - Do not validate the certificate when monitor use HTTPS. This parameter is currently only valid for
        HTTP and HTTPS monitors.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  consecutive_down:
    description:
      - To be marked unhealthy the monitored origin must fail this healthcheck N consecutive times.
    type: int
  consecutive_up:
    description:
      - To be marked healthy the monitored origin must pass this healthcheck N consecutive times.
    type: int
  description:
    description:
      - A name for the monitor. The module uses it to find the monitor again.
    type: str
  expected_body:
    description:
      - A case-insensitive sub-string to look for in the response body. If this string is not found, the
        origin will be marked as unhealthy. This parameter is only valid for HTTP and HTTPS monitors.
    type: str
  expected_codes:
    description:
      - The HTTP status codes that mean healthy, such as V(200) or V(2xx).
    type: str
  follow_redirects:
    description:
      - Follow redirects if returned by the origin. This parameter is only valid for HTTP and HTTPS monitors.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  header:
    description:
      - Headers to send with the check, as lists of values.
    type: dict
  interval:
    description:
      - How many seconds to wait between checks.
      - Cloudflare uses V(60) if you never set it.
    type: int
  method:
    description:
      - The method to use for the health check. This defaults to 'GET' for HTTP/HTTPS based checks and
        'connection_established' for TCP based health checks.
    type: str
  path:
    description:
      - The path to request.
    type: str
  port:
    description:
      - The port to check.
    type: int
  probe_zone:
    description:
      - Assign this monitor to emulate the specified zone while probing. This parameter is only valid for HTTP
        and HTTPS monitors.
    type: str
  retries:
    description:
      - The number of retries to attempt in case of a timeout before marking the origin as unhealthy. Retries
        are attempted immediately.
      - Cloudflare uses V(2) if you never set it.
    type: int
  timeout:
    description:
      - The timeout (in seconds) before marking the health check as failed.
      - Cloudflare uses V(5) if you never set it.
    type: int
  type:
    description:
      - The protocol to use for the health check. Currently supported protocols are 'HTTP','HTTPS', 'TCP',
        'ICMP-PING', 'UDP-ICMP', and 'SMTP'.
    type: str
    choices:
      - http
      - https
      - tcp
      - udp_icmp
      - icmp_ping
      - smtp
  match_on:
    description:
      - The options that identify an existing load balancing monitor when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - consecutive_down
      - consecutive_up
      - description
      - expected_body
      - expected_codes
      - interval
      - method
      - path
      - port
      - probe_zone
      - retries
      - timeout
      - type
    default:
      - description
  state:
    description:
      - Whether the load balancing monitor should exist.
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
  - name: Cloudflare documentation for load balancing monitors
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/load-balancing/monitors/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Check the health page every minute
  talorh.cloudflare.load_balancer_monitor:
    account_id: Example Bank
    description: https-health
    type: https
    method: GET
    path: /healthz
    expected_codes: '200'
    interval: 60
    header:
      Host:
        - www.example.com
    state: present
  register: https_monitor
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
    allow_insecure:
      description:
        - Do not validate the certificate when monitor use HTTPS. This parameter is currently only valid for
          HTTP and HTTPS monitors.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    consecutive_down:
      description:
        - To be marked unhealthy the monitored origin must fail this healthcheck N consecutive times.
      returned: when Cloudflare returns it
      type: int
    consecutive_up:
      description:
        - To be marked healthy the monitored origin must pass this healthcheck N consecutive times.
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
        - A name for the monitor. The module uses it to find the monitor again.
      returned: when Cloudflare returns it
      type: str
      sample: Login page monitor
    expected_body:
      description:
        - A case-insensitive sub-string to look for in the response body. If this string is not found, the
          origin will be marked as unhealthy. This parameter is only valid for HTTP and HTTPS monitors.
      returned: when Cloudflare returns it
      type: str
      sample: alive
    expected_codes:
      description:
        - The HTTP status codes that mean healthy, such as V(200) or V(2xx).
      returned: when Cloudflare returns it
      type: str
      sample: 2xx
    follow_redirects:
      description:
        - Follow redirects if returned by the origin. This parameter is only valid for HTTP and HTTPS
          monitors.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    header:
      description:
        - Headers to send with the check, as lists of values.
      returned: when Cloudflare returns it
      type: dict
    id:
      description:
        - The ID.
      returned: when Cloudflare returns it
      type: str
      sample: f1aba936b94213e5b8dca0c0dbf1f9cc
    interval:
      description:
        - How many seconds to wait between checks.
      returned: when Cloudflare returns it
      type: int
    method:
      description:
        - The method to use for the health check. This defaults to 'GET' for HTTP/HTTPS based checks and
          'connection_established' for TCP based health checks.
      returned: when Cloudflare returns it
      type: str
      sample: GET
    modified_on:
      description:
        - The modified on.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    path:
      description:
        - The path to request.
      returned: when Cloudflare returns it
      type: str
      sample: /health
    port:
      description:
        - The port to check.
      returned: when Cloudflare returns it
      type: int
    probe_zone:
      description:
        - Assign this monitor to emulate the specified zone while probing. This parameter is only valid for
          HTTP and HTTPS monitors.
      returned: when Cloudflare returns it
      type: str
      sample: example.com
    retries:
      description:
        - The number of retries to attempt in case of a timeout before marking the origin as unhealthy.
          Retries are attempted immediately.
      returned: when Cloudflare returns it
      type: int
    timeout:
      description:
        - The timeout (in seconds) before marking the health check as failed.
      returned: when Cloudflare returns it
      type: int
    type:
      description:
        - The protocol to use for the health check. Currently supported protocols are 'HTTP','HTTPS', 'TCP',
          'ICMP-PING', 'UDP-ICMP', and 'SMTP'.
      returned: when Cloudflare returns it
      type: str
      sample: https
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "load_balancer_monitor",
    "fields": {
        "allow_insecure": {},
        "consecutive_down": {},
        "consecutive_up": {},
        "description": {},
        "expected_body": {},
        "expected_codes": {},
        "follow_redirects": {},
        "header": {"map": True},
        "interval": {},
        "method": {},
        "path": {},
        "port": {},
        "probe_zone": {},
        "retries": {},
        "timeout": {},
        "type": {"nocase": True},
    },
    "create": ["POST", "/accounts/{account_id}/load_balancers/monitors"],
    "read": ["GET", "/accounts/{account_id}/load_balancers/monitors/{id}"],
    "update": ["PUT", "/accounts/{account_id}/load_balancers/monitors/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/load_balancers/monitors/{id}"],
    "list": "/accounts/{account_id}/load_balancers/monitors",
    "match": ["description"],
    "defaults": {
        "allow_insecure": False,
        "follow_redirects": False,
        "interval": 60,
        "retries": 2,
        "timeout": 5,
        "type": "http",
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "allow_insecure": dict(type="bool"),
    "consecutive_down": dict(type="int"),
    "consecutive_up": dict(type="int"),
    "description": dict(type="str"),
    "expected_body": dict(type="str"),
    "expected_codes": dict(type="str"),
    "follow_redirects": dict(type="bool"),
    "header": dict(type="dict"),
    "interval": dict(type="int"),
    "method": dict(type="str"),
    "path": dict(type="str"),
    "port": dict(type="int"),
    "probe_zone": dict(type="str"),
    "retries": dict(type="int"),
    "timeout": dict(type="int"),
    "type": dict(type="str", choices=["http", "https", "tcp", "udp_icmp", "icmp_ping", "smtp"]),
    "match_on": dict(
        type="list",
        elements="str",
        choices=[
            "consecutive_down",
            "consecutive_up",
            "description",
            "expected_body",
            "expected_codes",
            "interval",
            "method",
            "path",
            "port",
            "probe_zone",
            "retries",
            "timeout",
            "type",
        ],
        default=["description"],
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
