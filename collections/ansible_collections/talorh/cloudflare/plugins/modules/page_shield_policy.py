#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: page_shield_policy
short_description: Manage Cloudflare client-side security rules
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Limits the scripts and connections that browsers can load on your pages, by adding a Content Security
    Policy header.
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
      - The ID of an existing client-side security rule.
      - You only need it to change O(description), or when more than one object matches O(match_on).
    type: str
  action:
    description:
      - V(log) only reports a violation. V(allow) blocks everything that O(value) doesn't list.
      - Required when the object doesn't exist yet.
    type: str
    choices:
      - allow
      - log
      - add_reporting_directives
  description:
    description:
      - What the rule is for. The module uses it to find the rule again.
      - Required when the object doesn't exist yet.
    type: str
  enabled:
    description:
      - Whether the rule runs.
      - Required when the object doesn't exist yet.
    type: bool
  expression:
    description:
      - Which requests the rule applies to, in the Rules language.
      - Required when the object doesn't exist yet.
    type: str
  value:
    description:
      - The Content Security Policy to apply.
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing client-side security rule when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - action
      - description
      - expression
      - value
    default:
      - description
  state:
    description:
      - Whether the client-side security rule should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Page Shield Write) permission.
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for client-side security rules
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/client-side-security/rules/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Report scripts on the payment page that we don't expect
  talorh.cloudflare.page_shield_policy:
    zone_id: example.com
    description: Payment page scripts
    action: log
    enabled: true
    expression: (http.request.uri.path eq "/payment")
    value: script-src 'self' js.payments.example.com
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
    action:
      description:
        - V(log) only reports a violation. V(allow) blocks everything that V(value) doesn't list.
      returned: when Cloudflare returns it
      type: str
      sample: allow
    description:
      description:
        - What the rule is for. The module uses it to find the rule again.
      returned: when Cloudflare returns it
      type: str
      sample: Checkout page CSP policy
    enabled:
      description:
        - Whether the rule runs.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    expression:
      description:
        - Which requests the rule applies to, in the Rules language.
      returned: when Cloudflare returns it
      type: str
      sample: ends_with(http.request.uri.path, "/checkout")
    id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
      sample: 023e105f4ecef8ad9ca31a8372d0c353
    value:
      description:
        - The Content Security Policy to apply.
      returned: when Cloudflare returns it
      type: str
      sample: script-src 'none';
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
    "name": "page_shield_policy",
    "fields": {"action": {"nocase": True}, "description": {}, "enabled": {}, "expression": {}, "value": {}},
    "create": ["POST", "/zones/{zone_id}/page_shield/policies"],
    "read": ["GET", "/zones/{zone_id}/page_shield/policies/{id}"],
    "update": ["PUT", "/zones/{zone_id}/page_shield/policies/{id}"],
    "delete": ["DELETE", "/zones/{zone_id}/page_shield/policies/{id}"],
    "list": "/zones/{zone_id}/page_shield/policies",
    "match": ["description"],
    "required": ["action", "description", "enabled", "expression", "value"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "id": dict(type="str"),
    "action": dict(type="str", choices=["allow", "log", "add_reporting_directives"]),
    "description": dict(type="str"),
    "enabled": dict(type="bool"),
    "expression": dict(type="str"),
    "value": dict(type="str"),
    "match_on": dict(
        type="list", elements="str", choices=["action", "description", "expression", "value"], default=["description"]
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
