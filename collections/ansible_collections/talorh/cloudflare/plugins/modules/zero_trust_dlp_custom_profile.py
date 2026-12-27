#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_dlp_custom_profile
short_description: Manage Cloudflare custom DLP profiles
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Groups the detections you want to use together, so Gateway policies can look for them.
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
  id:
    description:
      - The ID of an existing DLP profile.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  ai_context_enabled:
    description:
      - The AI context enabled.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  allowed_match_count:
    description:
      - How many matches to allow before the profile counts as matched. With V(0), one match is enough.
      - Between 0 and 1000.
    type: int
  confidence_threshold:
    description:
      - How sure Cloudflare has to be. A higher value finds less, with fewer mistakes.
      - Cloudflare uses V(low) if you never set it.
    type: str
    choices:
      - low
      - medium
      - high
      - very_high
  data_classes:
    description:
      - The IDs or names of the data classes in the profile.
    type: list
    elements: str
  data_tags:
    description:
      - The IDs of the data tags in the profile.
    type: list
    elements: str
  description:
    description:
      - The description of the profile.
    type: str
  name:
    description:
      - The name of the profile.
      - Required when the object doesn't exist yet.
    type: str
  ocr_enabled:
    description:
      - Whether to look for text in images.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  sensitivity_levels:
    description:
      - The sensitivity levels in the profile. A level also matches every higher level.
    type: list
    elements: dict
    suboptions:
      group_id:
        description:
          - The group ID.
          - You can use a name in place of an ID.
        type: str
        required: true
      level_id:
        description:
          - The level ID.
          - You can use a name in place of an ID.
        type: str
        required: true
  shared_entries:
    description:
      - The detections in the profile. This is the complete list. Create your own with
        V(talorh.cloudflare.zero_trust_dlp_custom_entry).
    type: list
    elements: dict
    suboptions:
      enabled:
        description:
          - The enabled.
        type: bool
        required: true
      entry_id:
        description:
          - The entry ID.
          - You can use a name in place of an ID.
        type: str
        required: true
      entry_type:
        description:
          - The entry type.
        type: str
        choices:
          - custom
          - predefined
          - integration
          - exact_data
          - document_fingerprint
        required: true
  match_on:
    description:
      - The options that identify an existing DLP profile when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - allowed_match_count
      - confidence_threshold
      - name
    default:
      - name
  state:
    description:
      - Whether the DLP profile should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Zero Trust Write) permission.
seealso:
  - name: Cloudflare documentation for custom DLP profiles
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/data-loss-prevention/dlp-profiles/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Look for employee numbers
  talorh.cloudflare.zero_trust_dlp_custom_profile:
    account_id: Example Bank
    name: Employee data
    confidence_threshold: medium
    shared_entries:
      - enabled: true
        entry_id: '{{ employee_number.id }}'
        entry_type: custom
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
        - The account ID.
      returned: when Cloudflare returns it
      type: str
    ai_context_enabled:
      description:
        - The AI context enabled.
      returned: when Cloudflare returns it
      type: bool
    allowed_match_count:
      description:
        - How many matches to allow before the profile counts as matched. With V(0), one match is enough.
      returned: when Cloudflare returns it
      type: int
    confidence_threshold:
      description:
        - How sure Cloudflare has to be. A higher value finds less, with fewer mistakes.
      returned: when Cloudflare returns it
      type: str
    created_at:
      description:
        - 'For V(type: custom): When the profile was created.'
      returned: when Cloudflare returns it
      type: str
    data_classes:
      description:
        - The IDs of the data classes in the profile.
      returned: when Cloudflare returns it
      type: list
      elements: str
    data_tags:
      description:
        - The IDs of the data tags in the profile.
      returned: when Cloudflare returns it
      type: list
      elements: str
    description:
      description:
        - The description of the profile.
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - The id of the profile (uuid).
      returned: when Cloudflare returns it
      type: str
    integration_id:
      description:
        - The integration ID.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name of the profile.
      returned: when Cloudflare returns it
      type: str
    ocr_enabled:
      description:
        - Whether to look for text in images.
      returned: when Cloudflare returns it
      type: bool
    open_access:
      description:
        - 'For V(type: predefined): Whether this profile can be accessed by anyone.'
      returned: when Cloudflare returns it
      type: bool
    sensitivity_levels:
      description:
        - The sensitivity levels in the profile. A level also matches every higher level.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        group_id:
          description:
            - The group ID.
          returned: when Cloudflare returns it
          type: str
        level_id:
          description:
            - The level ID.
          returned: when Cloudflare returns it
          type: str
    shared_entries:
      description:
        - The detections in the profile. This is the complete list. Create your own with
          V(talorh.cloudflare.zero_trust_dlp_custom_entry).
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        enabled:
          description:
            - The enabled.
          returned: when Cloudflare returns it
          type: bool
        entry_id:
          description:
            - The entry ID.
          returned: when Cloudflare returns it
          type: str
        entry_type:
          description:
            - The entry type.
          returned: when Cloudflare returns it
          type: str
    type:
      description:
        - The type.
      returned: when Cloudflare returns it
      type: str
    updated_at:
      description:
        - 'For V(type: custom): When the profile was lasted updated.'
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.data_protection import CustomProfile
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "zero_trust_dlp_custom_profile",
    "fields": {
        "ai_context_enabled": {},
        "allowed_match_count": {},
        "confidence_threshold": {},
        "data_classes": {"unordered": True, "ref": "data_class"},
        "data_tags": {"unordered": True},
        "description": {},
        "name": {},
        "ocr_enabled": {},
        "sensitivity_levels": {
            "unordered": True,
            "fields": {"group_id": {"ref": "sensitivity_group"}, "level_id": {"ref": "sensitivity_level"}},
        },
        "shared_entries": {
            "unordered": True,
            "fields": {"enabled": {}, "entry_id": {"ref": "dlp_entry"}, "entry_type": {"nocase": True}},
        },
    },
    "create": ["POST", "/accounts/{account_id}/dlp/profiles/custom"],
    "read": ["GET", "/accounts/{account_id}/dlp/profiles/custom/{id}"],
    "update": ["PUT", "/accounts/{account_id}/dlp/profiles/custom/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/dlp/profiles/custom/{id}"],
    "list": "/accounts/{account_id}/dlp/profiles",
    "match": ["name"],
    "required": ["name"],
    "defaults": {
        "ai_context_enabled": False,
        "allowed_match_count": 0,
        "confidence_threshold": "low",
        "ocr_enabled": False,
    },
    "targets": {
        "data_class": {
            "label": "data class",
            "list": "/accounts/{account_id}/dlp/data_classes",
            "name": "name",
            "id": "id",
        },
        "dlp_entry": {
            "label": "DLP detection",
            "list": "/accounts/{account_id}/dlp/entries",
            "name": "name",
            "id": "id",
        },
        "sensitivity_group": {
            "label": "sensitivity schema",
            "list": "/accounts/{account_id}/dlp/sensitivity_groups",
            "name": "name",
            "id": "id",
        },
        "sensitivity_level": {
            "label": "sensitivity level",
            "list": "/accounts/{account_id}/dlp/sensitivity_groups/{group_id}/levels",
            "name": "name",
            "id": "id",
        },
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "ai_context_enabled": dict(type="bool"),
    "allowed_match_count": dict(type="int"),
    "confidence_threshold": dict(type="str", choices=["low", "medium", "high", "very_high"]),
    "data_classes": dict(type="list", elements="str"),
    "data_tags": dict(type="list", elements="str"),
    "description": dict(type="str"),
    "name": dict(type="str"),
    "ocr_enabled": dict(type="bool"),
    "sensitivity_levels": dict(
        type="list",
        elements="dict",
        options={
            "group_id": dict(type="str", required=True),
            "level_id": dict(type="str", required=True),
        },
    ),
    "shared_entries": dict(
        type="list",
        elements="dict",
        options={
            "enabled": dict(type="bool", required=True),
            "entry_id": dict(type="str", required=True),
            "entry_type": dict(
                type="str",
                choices=["custom", "predefined", "integration", "exact_data", "document_fingerprint"],
                required=True,
            ),
        },
    ),
    "match_on": dict(
        type="list", elements="str", choices=["allowed_match_count", "confidence_threshold", "name"], default=["name"]
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=CustomProfile)


if __name__ == "__main__":
    main()
