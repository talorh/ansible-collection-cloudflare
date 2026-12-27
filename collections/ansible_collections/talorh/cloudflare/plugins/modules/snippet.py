#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: snippet
short_description: Manage Cloudflare Snippets
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Uploads small pieces of JavaScript that run on Cloudflare.
  - Use M(talorh.cloudflare.snippet_rules) to choose the requests they run for.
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
  snippet_name:
    description:
      - The name of the snippet. Use lowercase letters, numbers and underscores.
    type: str
    required: true
  files:
    description:
      - The files of the snippet.
      - Required when the object doesn't exist yet.
    type: list
    elements: dict
    suboptions:
      name:
        description:
          - The name of the file.
        type: str
        required: true
      content:
        description:
          - The JavaScript code.
        type: str
        required: true
  main_module:
    description:
      - The name of the file that runs first.
      - Required when the object doesn't exist yet.
    type: str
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
      - Whether the snippet should exist.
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
  - name: Cloudflare documentation for Snippets
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/rules/snippets/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Upload a snippet that adds a header
  talorh.cloudflare.snippet:
    zone_id: example.com
    snippet_name: add_header
    main_module: main.js
    files:
      - name: main.js
        content: '{{ lookup(''ansible.builtin.file'', ''files/add_header.js'') }}'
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
    created_on:
      description:
        - Indicates when the snippet was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2000-01-01T00:00:00.000000Z'
    files:
      description:
        - The files of the snippet.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        name:
          description:
            - The name of the file.
          returned: when Cloudflare returns it
          type: str
        content:
          description:
            - The JavaScript code.
          returned: when Cloudflare returns it
          type: str
    modified_on:
      description:
        - Indicates when the snippet was last modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2000-01-01T00:00:00.000000Z'
    zone_id:
      description:
        - Use this field to specify the unique ID of the zone.
      returned: when Cloudflare returns it
      type: str
    main_module:
      description:
        - The name of the file that runs first.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.delivery import Snippet
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "snippet",
    "fields": {"files": {"unordered": True, "fields": {"name": {}, "content": {}}}, "main_module": {"hidden": True}},
    "create": ["PUT", "/zones/{zone_id}/snippets/{snippet_name}"],
    "read": ["GET", "/zones/{zone_id}/snippets/{snippet_name}"],
    "update": ["PUT", "/zones/{zone_id}/snippets/{snippet_name}"],
    "delete": ["DELETE", "/zones/{zone_id}/snippets/{snippet_name}"],
    "required": ["files", "main_module"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "snippet_name": dict(type="str", required=True),
    "files": dict(
        type="list",
        elements="dict",
        options={
            "name": dict(type="str", required=True),
            "content": dict(type="str", required=True),
        },
    ),
    "main_module": dict(type="str"),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=Snippet)


if __name__ == "__main__":
    main()
