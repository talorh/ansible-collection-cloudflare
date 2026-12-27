#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: email_routing_catch_all
short_description: Configure Cloudflare the Email Routing catch-all rule
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Decides what happens to mail for addresses that have no rule of their own.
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
  actions:
    description:
      - What to do with the messages.
      - Required.
    type: list
    elements: dict
    suboptions:
      type:
        description:
          - Type of action for catch-all rule.
        type: str
        choices:
          - drop
          - forward
          - worker
        required: true
      value:
        description:
          - The addresses to forward to, or the name of the Worker.
        type: list
        elements: str
  enabled:
    description:
      - Routing rule status.
      - Cloudflare uses V(true) if you never set it.
    type: bool
  matchers:
    description:
      - 'Always V([{"type": "all"}]).'
      - Required.
    type: list
    elements: dict
    suboptions:
      type:
        description:
          - Type of matcher. Default is 'all'.
        type: str
        choices:
          - all
        required: true
  name:
    description:
      - A name for the rule.
    type: str
notes:
  - The API token needs the C(Email Routing Rules Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for the Email Routing catch-all rule
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/email-service/configuration/email-routing-addresses/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Drop mail for unknown addresses
  talorh.cloudflare.email_routing_catch_all:
    zone_id: example.com
    enabled: true
    matchers:
      - type: all
    actions:
      - type: drop
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - The settings after the module ran.
  returned: success
  type: dict
  contains:
    actions:
      description:
        - What to do with the messages.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        type:
          description:
            - Type of action for catch-all rule.
          returned: when Cloudflare returns it
          type: str
        value:
          description:
            - The addresses to forward to, or the name of the Worker.
          returned: when Cloudflare returns it
          type: list
          elements: str
    enabled:
      description:
        - Routing rule status.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    matchers:
      description:
        - 'Always V([{"type": "all"}]).'
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        type:
          description:
            - Type of matcher. Default is 'all'.
          returned: when Cloudflare returns it
          type: str
    name:
      description:
        - A name for the rule.
      returned: when Cloudflare returns it
      type: str
      sample: Send to user@example.net rule.
    tag:
      description:
        - Routing rule tag. (Deprecated, replaced by routing rule identifier).
      returned: when Cloudflare returns it
      type: str
      sample: a7e6fb77503c41d8a7f3113c6918f10c
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "email_routing_catch_all",
    "fields": {
        "actions": {"fields": {"type": {"nocase": True}, "value": {}}},
        "enabled": {},
        "matchers": {"fields": {"type": {"nocase": True}}},
        "name": {},
    },
    "create": ["PUT", "/zones/{zone_id}/email/routing/rules/catch_all"],
    "read": ["GET", "/zones/{zone_id}/email/routing/rules/catch_all"],
    "update": ["PUT", "/zones/{zone_id}/email/routing/rules/catch_all"],
    "required": ["actions", "matchers"],
    "defaults": {"enabled": True},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "actions": dict(
        type="list",
        elements="dict",
        options={
            "type": dict(type="str", choices=["drop", "forward", "worker"], required=True),
            "value": dict(type="list", elements="str"),
        },
    ),
    "enabled": dict(type="bool"),
    "matchers": dict(
        type="list",
        elements="dict",
        options={
            "type": dict(type="str", choices=["all"], required=True),
        },
    ),
    "name": dict(type="str"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
