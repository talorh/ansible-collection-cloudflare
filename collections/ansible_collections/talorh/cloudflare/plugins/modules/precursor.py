#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: precursor
short_description: Configure Cloudflare Precursor
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Sets how Precursor, which looks for bots in a visitor's behaviour over a session, runs in a zone.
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
  mode:
    description:
      - Controls Precursor detection for the zone. V(off) disables detection, V(monitor) records detections
        without affecting bot scores, and V(arm) allows detections to affect bot scores.
    type: str
    choices:
      - "off"
      - monitor
      - arm
  rules:
    description:
      - The ordered list of Precursor rules for the zone.
    type: list
    elements: dict
    suboptions:
      description:
        description:
          - An informative description of the rule.
        type: str
      enabled:
        description:
          - Whether the rule is active.
          - Cloudflare uses V(true) if you never set it.
        type: bool
      expression:
        description:
          - The filter expression that determines which requests the rule matches.
        type: str
        required: true
      show_interstitial:
        description:
          - Whether Precursor shows an interstitial when it takes action on a request.
        type: bool
        required: true
  show_interstitial:
    description:
      - Whether Precursor shows an interstitial when it takes action on a request.
    type: bool
notes:
  - The API token needs the C(Precursor Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for Precursor
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-challenges/precursor/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Watch for automated sessions without acting on them
  talorh.cloudflare.precursor:
    zone_id: example.com
    mode: monitor
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - The settings after the module ran.
  returned: success
  type: dict
  contains:
    mode:
      description:
        - Controls Precursor detection for the zone. V(off) disables detection, V(monitor) records detections
          without affecting bot scores, and V(arm) allows detections to affect bot scores.
      returned: when Cloudflare returns it
      type: str
    rules:
      description:
        - The ordered list of Precursor rules for the zone.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        description:
          description:
            - An informative description of the rule.
          returned: when Cloudflare returns it
          type: str
        enabled:
          description:
            - Whether the rule is active.
          returned: when Cloudflare returns it
          type: bool
        expression:
          description:
            - The filter expression that determines which requests the rule matches.
          returned: when Cloudflare returns it
          type: str
        id:
          description:
            - The read-only identifier that Cloudflare assigns to the rule.
          returned: when Cloudflare returns it
          type: str
        show_interstitial:
          description:
            - Whether Precursor shows an interstitial when it takes action on a request.
          returned: when Cloudflare returns it
          type: bool
    show_interstitial:
      description:
        - Whether Precursor shows an interstitial when it takes action on a request.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "precursor",
    "fields": {
        "mode": {"nocase": True},
        "rules": {
            "fields": {
                "description": {"kept": True},
                "enabled": {"default": True},
                "expression": {},
                "show_interstitial": {},
            }
        },
        "show_interstitial": {},
    },
    "create": ["PUT", "/zones/{zone_id}/precursor"],
    "read": ["GET", "/zones/{zone_id}/precursor"],
    "update": ["PUT", "/zones/{zone_id}/precursor"],
    "defaults": {"mode": "off"},
    "headers": {"Cloudflare-Version": "1.0"},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "mode": dict(type="str", choices=["off", "monitor", "arm"]),
    "rules": dict(
        type="list",
        elements="dict",
        options={
            "description": dict(type="str"),
            "enabled": dict(type="bool"),
            "expression": dict(type="str", required=True),
            "show_interstitial": dict(type="bool", required=True),
        },
    ),
    "show_interstitial": dict(type="bool"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
