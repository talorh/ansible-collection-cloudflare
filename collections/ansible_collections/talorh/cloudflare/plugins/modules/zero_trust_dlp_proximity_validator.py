#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_dlp_proximity_validator
short_description: Manage Cloudflare DLP word checks
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates checks that a detection only counts when certain words are near it.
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
      - The ID of an existing DLP word check.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  name:
    description:
      - The name of the check.
      - Required when the object doesn't exist yet.
    type: str
  words:
    description:
      - The words to look for.
      - Required when the object doesn't exist yet.
    type: list
    elements: dict
    suboptions:
      weight:
        description:
          - How much the word counts.
        type: str
        choices:
          - strong
          - moderate
          - weak
        required: true
      word:
        description:
          - The word or phrase to look for. Must contain 1–128 characters and is matched case-insensitively.
        type: str
        required: true
  match_on:
    description:
      - The options that identify an existing DLP word check when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
    default:
      - name
  state:
    description:
      - Whether the DLP word check should exist.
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
  - name: Cloudflare documentation for DLP word checks
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/data-loss-prevention/detection-entries/configure-detection-entries/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Look for words about payroll
  talorh.cloudflare.zero_trust_dlp_proximity_validator:
    account_id: Example Bank
    name: Payroll words
    words:
      - word: salary
        weight: strong
      - word: payslip
        weight: moderate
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
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - The ID.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name of the check.
      returned: when Cloudflare returns it
      type: str
      sample: HIPAA context words
    referenced_by:
      description:
        - What currently uses a validator. Deleting a validator that is still in use returns V(409), so check
          this first.
        - Read-only. A validator is attached or detached by updating the detection entry that uses it, not by
          writing this back.
      returned: when Cloudflare returns it
      type: dict
      contains:
        entries:
          description:
            - The detection entries using this validator, ordered by name.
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
            type:
              description:
                - The type of a detection entry.
              returned: when Cloudflare returns it
              type: str
        entry_count:
          description:
            - Number of detection entries this validator is attached to.
          returned: when Cloudflare returns it
          type: int
    updated_at:
      description:
        - The updated at.
      returned: when Cloudflare returns it
      type: str
    words:
      description:
        - The words to look for.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        weight:
          description:
            - How much the word counts.
          returned: when Cloudflare returns it
          type: str
        word:
          description:
            - The word or phrase to look for. Must contain 1–128 characters and is matched case-insensitively.
          returned: when Cloudflare returns it
          type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_dlp_proximity_validator",
    "fields": {"name": {}, "words": {"unordered": True, "fields": {"weight": {"nocase": True}, "word": {}}}},
    "create": ["POST", "/accounts/{account_id}/dlp/validators/proximity_words"],
    "read": ["GET", "/accounts/{account_id}/dlp/validators/proximity_words/{id}"],
    "update": ["PUT", "/accounts/{account_id}/dlp/validators/proximity_words/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/dlp/validators/proximity_words/{id}"],
    "list": "/accounts/{account_id}/dlp/validators/proximity_words",
    "match": ["name"],
    "required": ["name", "words"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "name": dict(type="str"),
    "words": dict(
        type="list",
        elements="dict",
        options={
            "weight": dict(type="str", choices=["strong", "moderate", "weak"], required=True),
            "word": dict(type="str", required=True),
        },
    ),
    "match_on": dict(type="list", elements="str", choices=["name"], default=["name"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
