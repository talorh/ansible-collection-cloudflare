#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zone_tracing
short_description: Manage Cloudflare zone tracing settings
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Records traces of requests as they pass through Cloudflare, and sends them to your tracing service.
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
  destinations:
    description:
      - Up to 100 OpenTelemetry destination identifiers that receive traces.
    type: list
    elements: str
  enabled:
    description:
      - Whether Cloudflare Traces is enabled for the zone.
    type: bool
  forward_context:
    description:
      - Whether trace context is sent externally or across a zone boundary.
    type: bool
  persist:
    description:
      - Whether traces are persisted in Cloudflare.
    type: bool
  propagation_policy:
    description:
      - When inbound trace context may be continued. Authenticated propagation is not supported yet.
    type: str
    choices:
      - accept
      - authenticated
      - reject
  sampling_ratio:
    description:
      - The ratio of requests sampled for tracing, from 0 to 1.
    type: float
  state:
    description:
      - Whether the tracing configuration should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Zone Settings Write) permission.
seealso:
  - name: Cloudflare documentation for zone tracing settings
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/observability/traces/configuration/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Trace one request in a hundred
  talorh.cloudflare.zone_tracing:
    zone_id: example.com
    enabled: true
    sampling_ratio: 0.01
    persist: true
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
    destinations:
      description:
        - Up to 100 OpenTelemetry destination identifiers that receive traces.
      returned: when Cloudflare returns it
      type: list
      elements: str
    enabled:
      description:
        - Whether Cloudflare Traces is enabled for the zone.
      returned: when Cloudflare returns it
      type: bool
    forward_context:
      description:
        - Whether trace context is sent externally or across a zone boundary.
      returned: when Cloudflare returns it
      type: bool
    persist:
      description:
        - Whether traces are persisted in Cloudflare.
      returned: when Cloudflare returns it
      type: bool
    propagation_policy:
      description:
        - When inbound trace context may be continued. Authenticated propagation is not supported yet.
      returned: when Cloudflare returns it
      type: str
    sampling_ratio:
      description:
        - The ratio of requests sampled for tracing, from 0 to 1.
      returned: when Cloudflare returns it
      type: float
    zone_id:
      description:
        - Specify the zone ID.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zone_tracing",
    "fields": {
        "destinations": {"unordered": True},
        "enabled": {},
        "forward_context": {},
        "persist": {},
        "propagation_policy": {"nocase": True},
        "sampling_ratio": {},
    },
    "create": ["PATCH", "/zones/{zone_id}/observability/tracing/settings"],
    "read": ["GET", "/zones/{zone_id}/observability/tracing/settings"],
    "update": ["PATCH", "/zones/{zone_id}/observability/tracing/settings"],
    "delete": ["DELETE", "/zones/{zone_id}/observability/tracing/settings"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "destinations": dict(type="list", elements="str"),
    "enabled": dict(type="bool"),
    "forward_context": dict(type="bool"),
    "persist": dict(type="bool"),
    "propagation_policy": dict(type="str", choices=["accept", "authenticated", "reject"]),
    "sampling_ratio": dict(type="float"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
