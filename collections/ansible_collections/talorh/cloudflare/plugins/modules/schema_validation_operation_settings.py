#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: schema_validation_operation_settings
short_description: Manage Cloudflare schema validation settings of an API endpoint
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Overrides what happens to requests that don't match the schema, for one endpoint.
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
  operation_id:
    description:
      - The ID of the endpoint from V(api_shield_operation).
    type: str
    required: true
  mitigation_action:
    description:
      - When set, this applies a mitigation action to this operation.
      - V("log") - log request when request does not conform to schema for this operation.
      - V("block") - deny access to the site when request does not conform to schema for this operation.
      - V("none") - will skip mitigation for this operation.
      - V(null) - clears any mitigation action.
      - Required when the object doesn't exist yet.
    type: str
    choices:
      - log
      - block
      - none
  state:
    description:
      - Whether the endpoint schema validation setting should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs at least one of these permissions, depending on what you manage - C(Account API
    Gateway), C(Account API Gateway Read), C(Domain API Gateway), C(Domain API Gateway Read).
seealso:
  - name: Cloudflare documentation for schema validation settings of an API endpoint
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/api-shield/security/schema-validation/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Block bad requests to one endpoint
  talorh.cloudflare.schema_validation_operation_settings:
    zone_id: example.com
    operation_id: f174e90a-fafe-4643-bbbc-4a0ed4fc8415
    mitigation_action: block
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
    mitigation_action:
      description:
        - When set, this applies a mitigation action to this operation.
        - V("log") - log request when request does not conform to schema for this operation.
      returned: when Cloudflare returns it
      type: str
      sample: block
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "schema_validation_operation_settings",
    "fields": {"mitigation_action": {"nocase": True}},
    "create": ["PUT", "/zones/{zone_id}/schema_validation/settings/operations/{operation_id}"],
    "read": ["GET", "/zones/{zone_id}/schema_validation/settings/operations/{operation_id}"],
    "update": ["PUT", "/zones/{zone_id}/schema_validation/settings/operations/{operation_id}"],
    "delete": ["DELETE", "/zones/{zone_id}/schema_validation/settings/operations/{operation_id}"],
    "required": ["mitigation_action"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "operation_id": dict(type="str", required=True),
    "mitigation_action": dict(type="str", choices=["log", "block", "none"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
