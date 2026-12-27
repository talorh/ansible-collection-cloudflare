#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: snippet_rules
short_description: Manage Cloudflare Snippet rules
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Sets the complete list of rules that decide which requests run a snippet.
  - A rule that isn't in the list is removed.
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
  rules:
    description:
      - Every Snippet rule, in order.
      - Required when the object doesn't exist yet.
    type: list
    elements: dict
    suboptions:
      description:
        description:
          - Provide an informative description of the rule.
        type: str
      enabled:
        description:
          - Whether the rule runs.
          - Cloudflare uses V(false) if you never set it.
        type: bool
      expression:
        description:
          - Which requests run the snippet, in the Rules language.
        type: str
        required: true
      snippet_name:
        description:
          - The snippet to run.
        type: str
        required: true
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
      - Whether the list of Snippet rules should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Snippets Write) permission.
  - Available on these zone plans - Pro, Business, Enterprise.
seealso:
  - name: Cloudflare documentation for Snippet rules
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/rules/snippets/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Run the snippet on the shop
  talorh.cloudflare.snippet_rules:
    zone_id: example.com
    rules:
      - snippet_name: add_header
        description: Shop pages
        enabled: true
        expression: starts_with(http.request.uri.path, "/shop/")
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
    rules:
      description:
        - Every Snippet rule, in order.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        description:
          description:
            - Provide an informative description of the rule.
          returned: when Cloudflare returns it
          type: str
        enabled:
          description:
            - Whether the rule runs.
          returned: when Cloudflare returns it
          type: bool
        expression:
          description:
            - Which requests run the snippet, in the Rules language.
          returned: when Cloudflare returns it
          type: str
        id:
          description:
            - Specify the unique ID of the rule.
          returned: when Cloudflare returns it
          type: str
        last_updated:
          description:
            - Specify the timestamp of when the rule was last modified.
          returned: when Cloudflare returns it
          type: str
        snippet_name:
          description:
            - The snippet to run.
          returned: when Cloudflare returns it
          type: str
    zone_id:
      description:
        - Use this field to specify the unique ID of the zone.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "snippet_rules",
    "fields": {
        "rules": {
            "hidden": True,
            "fields": {
                "description": {"kept": True},
                "enabled": {"default": False},
                "expression": {},
                "snippet_name": {},
            },
        }
    },
    "create": ["PUT", "/zones/{zone_id}/snippets/snippet_rules"],
    "read": ["GET", "/zones/{zone_id}/snippets/snippet_rules"],
    "update": ["PUT", "/zones/{zone_id}/snippets/snippet_rules"],
    "delete": ["DELETE", "/zones/{zone_id}/snippets/snippet_rules"],
    "required": ["rules"],
    "missing": [10003],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "rules": dict(
        type="list",
        elements="dict",
        options={
            "description": dict(type="str"),
            "enabled": dict(type="bool"),
            "expression": dict(type="str", required=True),
            "snippet_name": dict(type="str", required=True),
        },
    ),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
