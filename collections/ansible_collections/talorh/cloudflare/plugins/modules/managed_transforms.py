#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: managed_transforms
short_description: Manage Cloudflare Managed Transforms
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Turns on ready-made header changes, such as adding the visitor's location or removing X-Powered-By.
  - Transforms you don't list are left alone.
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
  managed_request_headers:
    description:
      - Changes to requests before they reach your origin.
    type: list
    elements: dict
    suboptions:
      enabled:
        description:
          - Whether the transform is on.
        type: bool
        required: true
      id:
        description:
          - The name of the transform.
        type: str
        required: true
  managed_response_headers:
    description:
      - Changes to responses before they reach the visitor.
    type: list
    elements: dict
    suboptions:
      enabled:
        description:
          - Whether the transform is on.
        type: bool
        required: true
      id:
        description:
          - The name of the transform.
        type: str
        required: true
  state:
    description:
      - Whether the set of Managed Transforms should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - Deleting turns every Managed Transform off.
  - The API token needs at least one of these permissions, depending on what you manage - C(Managed headers
    Write), C(Transform Rules Write).
seealso:
  - name: Cloudflare documentation for Managed Transforms
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/rules/transform/managed-transforms/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Send the visitor's location to the origin and add security headers
  talorh.cloudflare.managed_transforms:
    zone_id: example.com
    managed_request_headers:
      - id: add_visitor_location_headers
        enabled: true
    managed_response_headers:
      - id: add_security_headers
        enabled: true
      - id: remove_x-powered-by_header
        enabled: true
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
    managed_request_headers:
      description:
        - Changes to requests before they reach your origin.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        enabled:
          description:
            - Whether the transform is on.
          returned: when Cloudflare returns it
          type: bool
        id:
          description:
            - The name of the transform.
          returned: when Cloudflare returns it
          type: str
    managed_response_headers:
      description:
        - Changes to responses before they reach the visitor.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        enabled:
          description:
            - Whether the transform is on.
          returned: when Cloudflare returns it
          type: bool
        id:
          description:
            - The name of the transform.
          returned: when Cloudflare returns it
          type: str
    zone_id:
      description:
        - The unique ID of the zone.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "managed_transforms",
    "fields": {
        "managed_request_headers": {"unordered": True, "by": "id", "fields": {"enabled": {}, "id": {}}},
        "managed_response_headers": {"unordered": True, "by": "id", "fields": {"enabled": {}, "id": {}}},
    },
    "create": ["PATCH", "/zones/{zone_id}/managed_headers"],
    "read": ["GET", "/zones/{zone_id}/managed_headers"],
    "update": ["PATCH", "/zones/{zone_id}/managed_headers"],
    "delete": ["DELETE", "/zones/{zone_id}/managed_headers"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "managed_request_headers": dict(
        type="list",
        elements="dict",
        options={
            "enabled": dict(type="bool", required=True),
            "id": dict(type="str", required=True),
        },
    ),
    "managed_response_headers": dict(
        type="list",
        elements="dict",
        options={
            "enabled": dict(type="bool", required=True),
            "id": dict(type="str", required=True),
        },
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
