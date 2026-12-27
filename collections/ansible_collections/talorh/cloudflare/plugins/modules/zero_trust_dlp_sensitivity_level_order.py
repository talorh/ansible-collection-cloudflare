#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_dlp_sensitivity_level_order
short_description: Configure Cloudflare the order of DLP sensitivity levels
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Puts the levels of a sensitivity schema in order.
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
  sensitivity_group_id:
    description:
      - The ID or name of the schema.
    type: str
    required: true
  level_ids:
    description:
      - The IDs or names of every level in the schema, from the least to the most sensitive.
      - Required.
    type: list
    elements: str
notes:
  - The API token needs the C(Zero Trust Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for the order of DLP sensitivity levels
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/data-loss-prevention/data-classification/configure-labels-and-templates/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Put the levels in order
  talorh.cloudflare.zero_trust_dlp_sensitivity_level_order:
    account_id: Example Bank
    sensitivity_group_id: '{{ sensitivity.id }}'
    level_ids:
      - '{{ internal.id }}'
      - '{{ confidential.id }}'
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - The settings after the module ran.
  returned: success
  type: dict
  contains:
    account_id:
      description:
        - The account ID.
      returned: when Cloudflare returns it
      type: str
    level_ids:
      description:
        - The IDs of every level in the schema, from the least to the most sensitive.
      returned: when Cloudflare returns it
      type: list
      elements: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_dlp_sensitivity_level_order",
    "fields": {"level_ids": {"ref": "ordered_level"}},
    "create": ["PUT", "/accounts/{account_id}/dlp/sensitivity_groups/{sensitivity_group_id}/level_order"],
    "read": ["GET", "/accounts/{account_id}/dlp/sensitivity_groups/{sensitivity_group_id}/level_order"],
    "update": ["PUT", "/accounts/{account_id}/dlp/sensitivity_groups/{sensitivity_group_id}/level_order"],
    "required": ["level_ids"],
    "path_refs": {"sensitivity_group_id": "sensitivity_group"},
    "targets": {
        "ordered_level": {
            "label": "sensitivity level",
            "list": "/accounts/{account_id}/dlp/sensitivity_groups/{sensitivity_group_id}/levels",
            "name": "name",
            "id": "id",
        },
        "sensitivity_group": {
            "label": "sensitivity schema",
            "list": "/accounts/{account_id}/dlp/sensitivity_groups",
            "name": "name",
            "id": "id",
        },
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "sensitivity_group_id": dict(type="str", required=True),
    "level_ids": dict(type="list", elements="str"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
