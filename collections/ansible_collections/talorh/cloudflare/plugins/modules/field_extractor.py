#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: field_extractor
short_description: Manage Cloudflare field extractors
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Defines custom fields that Cloudflare takes from requests, so your rules can use them by name.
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
  extractor:
    description:
      - The name of the extractor.
    type: str
    required: true
  rules:
    description:
      - The rules.
      - Required when the object doesn't exist yet.
    type: list
    elements: dict
    suboptions:
      description:
        description:
          - The description.
        type: str
      fields:
        description:
          - The fields.
        type: list
        elements: dict
        required: true
        suboptions:
          expression:
            description:
              - The expression.
            type: str
            required: true
          name:
            description:
              - The name.
            type: str
            required: true
      ref:
        description:
          - The ref.
        type: str
        required: true
  state:
    description:
      - Whether the field extractor should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Account Rulesets Write) permission.
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for field extractors
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/ruleset-engine/rules-language/fields/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Take the tenant name from a header
  talorh.cloudflare.field_extractor:
    account_id: Example Bank
    extractor: http_request
    rules:
      - ref: tenant
        description: Tenant header
        fields:
          - name: tenant
            expression: http.request.headers["x-tenant"][0]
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
    account_id:
      description:
        - Cloudflare account ID.
      returned: when Cloudflare returns it
      type: str
    rules:
      description:
        - The rules.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        description:
          description:
            - The description.
          returned: when Cloudflare returns it
          type: str
        fields:
          description:
            - The fields.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            expression:
              description:
                - The expression.
              returned: when Cloudflare returns it
              type: str
            name:
              description:
                - The name.
              returned: when Cloudflare returns it
              type: str
        ref:
          description:
            - The ref.
          returned: when Cloudflare returns it
          type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "field_extractor",
    "fields": {
        "rules": {"fields": {"description": {}, "fields": {"fields": {"expression": {}, "name": {}}}, "ref": {}}}
    },
    "create": ["PUT", "/accounts/{account_id}/field_extractors/{extractor}"],
    "read": ["GET", "/accounts/{account_id}/field_extractors/{extractor}"],
    "update": ["PUT", "/accounts/{account_id}/field_extractors/{extractor}"],
    "delete": ["DELETE", "/accounts/{account_id}/field_extractors/{extractor}"],
    "required": ["rules"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "extractor": dict(type="str", required=True),
    "rules": dict(
        type="list",
        elements="dict",
        options={
            "description": dict(type="str"),
            "fields": dict(
                type="list",
                elements="dict",
                required=True,
                options={
                    "expression": dict(type="str", required=True),
                    "name": dict(type="str", required=True),
                },
            ),
            "ref": dict(type="str", required=True),
        },
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
