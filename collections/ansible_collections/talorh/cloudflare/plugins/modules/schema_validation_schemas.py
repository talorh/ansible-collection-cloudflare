#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: schema_validation_schemas
short_description: Manage Cloudflare API schemas
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Uploads an OpenAPI schema, so Cloudflare can check that requests to your API match it.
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
      - The ID of an existing API schema.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  kind:
    description:
      - The kind of schema.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - openapi_v3
  name:
    description:
      - The name of the schema.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  source:
    description:
      - The schema itself as text.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  validation_enabled:
    description:
      - Whether requests are checked against this schema.
      - Required when the object doesn't exist yet.
    type: bool
  match_on:
    description:
      - The options that identify an existing API schema when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - kind
      - name
      - source
    default:
      - name
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
  state:
    description:
      - Whether the API schema should exist.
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
  - name: Cloudflare documentation for API schemas
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/api-shield/security/schema-validation/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Upload the payments API schema
  talorh.cloudflare.schema_validation_schemas:
    zone_id: example.com
    name: payments-api
    kind: openapi_v3
    source: '{{ lookup(''ansible.builtin.file'', ''files/payments-openapi.yaml'') }}'
    validation_enabled: true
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
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
    kind:
      description:
        - The kind of schema.
      returned: when Cloudflare returns it
      type: str
      sample: openapi_v3
    name:
      description:
        - The name of the schema.
      returned: when Cloudflare returns it
      type: str
      sample: petstore schema
    schema_id:
      description:
        - A unique identifier of this schema.
      returned: when Cloudflare returns it
      type: str
    source:
      description:
        - The schema itself as text.
      returned: when Cloudflare returns it
      type: str
      sample: <schema file contents>
    validation_enabled:
      description:
        - Whether requests are checked against this schema.
      returned: when Cloudflare returns it
      type: bool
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
    "name": "schema_validation_schemas",
    "fields": {"kind": {"nocase": True}, "name": {}, "source": {}, "validation_enabled": {}},
    "create": ["POST", "/zones/{zone_id}/schema_validation/schemas"],
    "read": ["GET", "/zones/{zone_id}/schema_validation/schemas/{id}"],
    "update": ["PATCH", "/zones/{zone_id}/schema_validation/schemas/{id}"],
    "delete": ["DELETE", "/zones/{zone_id}/schema_validation/schemas/{id}"],
    "list": "/zones/{zone_id}/schema_validation/schemas",
    "id": "schema_id",
    "match": ["name"],
    "required": ["kind", "name", "source", "validation_enabled"],
    "immutable": ["kind", "name", "source"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "id": dict(type="str"),
    "kind": dict(type="str", choices=["openapi_v3"]),
    "name": dict(type="str"),
    "source": dict(type="str"),
    "validation_enabled": dict(type="bool"),
    "match_on": dict(type="list", elements="str", choices=["kind", "name", "source"], default=["name"]),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
