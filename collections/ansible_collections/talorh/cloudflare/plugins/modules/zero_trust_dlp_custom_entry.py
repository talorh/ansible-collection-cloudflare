#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_dlp_custom_entry
short_description: Manage Cloudflare custom DLP detections
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates detections that look for your own kinds of sensitive data, using a regular expression.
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
      - The ID of an existing DLP detection.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  description:
    description:
      - The description.
    type: str
  enabled:
    description:
      - The enabled.
      - Required when the object doesn't exist yet.
    type: bool
  name:
    description:
      - The name of the detection.
      - Required when the object doesn't exist yet.
    type: str
  pattern:
    description:
      - The pattern.
      - Required when the object doesn't exist yet.
    type: dict
    suboptions:
      regex:
        description:
          - The regular expression to look for. Cloudflare only accepts one with a limited length, so use
            V({1,10}) and not V(+) or V(*).
        type: str
        required: true
      validation:
        description:
          - Set V(luhn) to check the last digit too, as payment cards do.
          - Deprecated by Cloudflare. This attribute is deprecated.
        type: str
        choices:
          - luhn
  profile_id:
    description:
      - The ID or name of a custom profile to add the detection to. It's better to add it with
        V(shared_entries) in the profile.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  validator_ids:
    description:
      - Validators the new entry should reference, by id, at most 10.
      - You can use a name in place of an ID.
    type: list
    elements: str
  match_on:
    description:
      - The options that identify an existing DLP detection when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
    default:
      - name
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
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
      - Whether the DLP detection should exist.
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
  - name: Cloudflare documentation for custom DLP detections
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/data-loss-prevention/detection-entries/configure-detection-entries/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Look for employee numbers
  talorh.cloudflare.zero_trust_dlp_custom_entry:
    account_id: Example Bank
    name: Employee number
    enabled: true
    pattern:
      regex: EMP-[0-9]{6}
    state: present
  register: employee_number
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
    case_sensitive:
      description:
        - 'For V(type: exact_data): Only applies to custom word lists. Determines if the words should be
          matched in a case-sensitive manner Cannot be set to false if secret is true.'
      returned: when Cloudflare returns it
      type: bool
    confidence:
      description:
        - The confidence.
      returned: when Cloudflare returns it
      type: dict
      contains:
        ai_context_available:
          description:
            - Indicates whether this entry has AI remote service validation.
          returned: when Cloudflare returns it
          type: bool
        available:
          description:
            - Indicates whether this entry has any form of validation that is not an AI remote service.
          returned: when Cloudflare returns it
          type: bool
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
    deprecated:
      description:
        - 'For V(type: predefined): Whether this entry is deprecated for new use. This is computed from the
          static catalog and emitted only when true.'
      returned: when Cloudflare returns it
      type: bool
    description:
      description:
        - The description.
      returned: when Cloudflare returns it
      type: str
    enabled:
      description:
        - The enabled.
      returned: when Cloudflare returns it
      type: bool
    id:
      description:
        - The ID.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name of the detection.
      returned: when Cloudflare returns it
      type: str
    pattern:
      description:
        - The pattern.
      returned: when Cloudflare returns it
      type: dict
      contains:
        regex:
          description:
            - The regular expression to look for. Cloudflare only accepts one with a limited length, so use
              V({1,10}) and not V(+) or V(*).
          returned: when Cloudflare returns it
          type: str
        validation:
          description:
            - Set V(luhn) to check the last digit too, as payment cards do.
          returned: when Cloudflare returns it
          type: str
    profile_id:
      description:
        - The ID of a custom profile to add the detection to. It's better to add it with V(shared_entries) in
          the profile.
      returned: when Cloudflare returns it
      type: str
    profiles:
      description:
        - The profiles.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        id:
          description:
            - The ID.
          returned: when Cloudflare returns it
          type: str
        name:
          description:
            - The name.
          returned: when Cloudflare returns it
          type: str
    secret:
      description:
        - The secret.
      returned: when Cloudflare returns it
      type: bool
    type:
      description:
        - The type.
      returned: when Cloudflare returns it
      type: str
    updated_at:
      description:
        - The updated at.
      returned: when Cloudflare returns it
      type: str
    upload_status:
      description:
        - The upload status.
      returned: when Cloudflare returns it
      type: str
    validator_ids:
      description:
        - Validators the new entry should reference, by id, at most 10.
      returned: when Cloudflare returns it
      type: list
      elements: str
    variant:
      description:
        - 'For V(type: predefined): A Predefined AI prompt classification topic entry.'
      returned: when Cloudflare returns it
      type: dict
      contains:
        description:
          description:
            - 'For V(type: PromptTopic): A customer-facing explanation of what this predefined AI prompt topic
              represents.'
            - 'For V(type: General): A customer-facing explanation of what this predefined entry represents.'
          returned: when Cloudflare returns it
          type: str
        topic_type:
          description:
            - The topic type.
          returned: when Cloudflare returns it
          type: str
        type:
          description:
            - The type.
          returned: when Cloudflare returns it
          type: str
    word_list:
      description:
        - The word list.
      returned: when Cloudflare returns it
      type: list
      elements: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_dlp_custom_entry",
    "fields": {
        "description": {},
        "enabled": {},
        "name": {},
        "pattern": {"fields": {"regex": {}, "validation": {"nocase": True}}},
        "profile_id": {"hidden": True, "ref": "dlp_profile"},
        "validator_ids": {"unordered": True, "ref": "word_check"},
    },
    "create": ["POST", "/accounts/{account_id}/dlp/entries"],
    "read": ["GET", "/accounts/{account_id}/dlp/entries/{id}"],
    "update": ["PUT", "/accounts/{account_id}/dlp/entries/custom/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/dlp/entries/{id}"],
    "list": "/accounts/{account_id}/dlp/entries",
    "match": ["name"],
    "required": ["enabled", "name", "pattern"],
    "immutable": ["profile_id"],
    "targets": {
        "dlp_profile": {
            "label": "DLP profile",
            "list": "/accounts/{account_id}/dlp/profiles",
            "name": "name",
            "id": "id",
            "list_query": {"all": True},
        },
        "word_check": {
            "label": "DLP word check",
            "list": "/accounts/{account_id}/dlp/validators/proximity_words",
            "name": "name",
            "id": "id",
        },
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "description": dict(type="str"),
    "enabled": dict(type="bool"),
    "name": dict(type="str"),
    "pattern": dict(
        type="dict",
        options={
            "regex": dict(type="str", required=True),
            "validation": dict(type="str", choices=["luhn"]),
        },
    ),
    "profile_id": dict(type="str"),
    "validator_ids": dict(type="list", elements="str"),
    "match_on": dict(type="list", elements="str", choices=["name"], default=["name"]),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
