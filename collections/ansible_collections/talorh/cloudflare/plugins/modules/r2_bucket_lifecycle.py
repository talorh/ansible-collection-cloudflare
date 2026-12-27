#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: r2_bucket_lifecycle
short_description: Manage Cloudflare R2 lifecycle rules
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Deletes old objects or moves them to cheaper storage.
  - This is the complete list of rules.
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
  bucket_name:
    description:
      - The name of the bucket.
    type: str
    required: true
  rules:
    description:
      - Every lifecycle rule. A rule that isn't in the list is removed.
      - Required when the object doesn't exist yet.
    type: list
    elements: dict
    suboptions:
      abort_multipart_uploads_transition:
        description:
          - Transition to abort ongoing multipart uploads.
        type: dict
        suboptions:
          condition:
            description:
              - Condition for lifecycle transitions to apply after an object reaches an age in seconds.
            type: dict
            suboptions:
              max_age:
                description:
                  - The max age.
                type: int
                required: true
              type:
                description:
                  - The type.
                type: str
                choices:
                  - Age
                required: true
      conditions:
        description:
          - Conditions that apply to all transitions of this rule.
        type: dict
        required: true
        suboptions:
          prefix:
            description:
              - Which objects the rule is for, by the start of their name. Use an empty string for all of
                them.
            type: str
            required: true
      delete_objects_transition:
        description:
          - Transition to delete objects.
        type: dict
        suboptions:
          condition:
            description:
              - Condition for lifecycle transitions to apply after an object reaches an age in seconds.
            type: dict
            suboptions:
              date:
                description:
                  - The date.
                type: str
              max_age:
                description:
                  - The max age.
                type: int
              type:
                description:
                  - The type.
                type: str
                choices:
                  - Age
                  - Date
                required: true
      enabled:
        description:
          - Whether or not this rule is in effect.
        type: bool
        required: true
      id:
        description:
          - A name for the rule, which must be unique in the bucket.
        type: str
        required: true
      storage_class_transitions:
        description:
          - Transitions to change the storage class of objects.
        type: list
        elements: dict
        suboptions:
          condition:
            description:
              - Condition for lifecycle transitions to apply after an object reaches an age in seconds.
            type: dict
            required: true
            suboptions:
              date:
                description:
                  - The date.
                type: str
              max_age:
                description:
                  - The max age.
                type: int
              type:
                description:
                  - The type.
                type: str
                choices:
                  - Age
                  - Date
                required: true
          storage_class:
            description:
              - The storage class.
            type: str
            choices:
              - InfrequentAccess
            required: true
  jurisdiction:
    description:
      - The jurisdiction the bucket is in.
    type: str
  state:
    description:
      - Whether the set of lifecycle rules should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - New buckets have a rule that ends unfinished multipart uploads after seven days. Include it in the list if
    you want to keep it.
  - The API token needs the C(Workers R2 Storage Write) permission.
seealso:
  - name: Cloudflare documentation for R2 lifecycle rules
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/r2/buckets/object-lifecycles/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Delete logs after 90 days
  talorh.cloudflare.r2_bucket_lifecycle:
    account_id: Example Bank
    bucket_name: example-logs
    rules:
      - id: expire-logs
        enabled: true
        conditions:
          prefix: http/
        delete_objects_transition:
          condition:
            type: Age
            max_age: 7776000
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
        - Cloudflare account ID that owns the R2 resource.
      returned: when Cloudflare returns it
      type: str
    rules:
      description:
        - Every lifecycle rule. A rule that isn't in the list is removed.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        abort_multipart_uploads_transition:
          description:
            - Transition to abort ongoing multipart uploads.
          returned: when Cloudflare returns it
          type: dict
          contains:
            condition:
              description:
                - Condition for lifecycle transitions to apply after an object reaches an age in seconds.
              returned: when Cloudflare returns it
              type: dict
              contains:
                max_age:
                  description:
                    - The max age.
                  returned: when Cloudflare returns it
                  type: int
                type:
                  description:
                    - The type.
                  returned: when Cloudflare returns it
                  type: str
        conditions:
          description:
            - Conditions that apply to all transitions of this rule.
          returned: when Cloudflare returns it
          type: dict
          contains:
            prefix:
              description:
                - Which objects the rule is for, by the start of their name. Use an empty string for all of
                  them.
              returned: when Cloudflare returns it
              type: str
        delete_objects_transition:
          description:
            - Transition to delete objects.
          returned: when Cloudflare returns it
          type: dict
          contains:
            condition:
              description:
                - Condition for lifecycle transitions to apply after an object reaches an age in seconds.
              returned: when Cloudflare returns it
              type: dict
              contains:
                date:
                  description:
                    - The date.
                  returned: when Cloudflare returns it
                  type: str
                max_age:
                  description:
                    - The max age.
                  returned: when Cloudflare returns it
                  type: int
                type:
                  description:
                    - The type.
                  returned: when Cloudflare returns it
                  type: str
        enabled:
          description:
            - Whether or not this rule is in effect.
          returned: when Cloudflare returns it
          type: bool
        id:
          description:
            - A name for the rule, which must be unique in the bucket.
          returned: when Cloudflare returns it
          type: str
        storage_class_transitions:
          description:
            - Transitions to change the storage class of objects.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            condition:
              description:
                - Condition for lifecycle transitions to apply after an object reaches an age in seconds.
              returned: when Cloudflare returns it
              type: dict
              contains:
                date:
                  description:
                    - The date.
                  returned: when Cloudflare returns it
                  type: str
                max_age:
                  description:
                    - The max age.
                  returned: when Cloudflare returns it
                  type: int
                type:
                  description:
                    - The type.
                  returned: when Cloudflare returns it
                  type: str
            storage_class:
              description:
                - The storage class.
              returned: when Cloudflare returns it
              type: str
    jurisdiction:
      description:
        - The jurisdiction the bucket is in.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "r2_bucket_lifecycle",
    "fields": {
        "rules": {
            "unordered": True,
            "fields": {
                "abort_multipart_uploads_transition": {
                    "wire": "abortMultipartUploadsTransition",
                    "fields": {"condition": {"fields": {"max_age": {"wire": "maxAge"}, "type": {"nocase": True}}}},
                },
                "conditions": {"fields": {"prefix": {}}},
                "delete_objects_transition": {
                    "wire": "deleteObjectsTransition",
                    "fields": {
                        "condition": {"fields": {"date": {}, "max_age": {"wire": "maxAge"}, "type": {"nocase": True}}}
                    },
                },
                "enabled": {},
                "id": {},
                "storage_class_transitions": {
                    "wire": "storageClassTransitions",
                    "fields": {
                        "condition": {"fields": {"date": {}, "max_age": {"wire": "maxAge"}, "type": {"nocase": True}}},
                        "storage_class": {"wire": "storageClass", "nocase": True},
                    },
                },
            },
        },
        "jurisdiction": {},
    },
    "create": ["PUT", "/accounts/{account_id}/r2/buckets/{bucket_name}/lifecycle"],
    "read": ["GET", "/accounts/{account_id}/r2/buckets/{bucket_name}/lifecycle"],
    "update": ["PUT", "/accounts/{account_id}/r2/buckets/{bucket_name}/lifecycle"],
    "delete": ["PUT", "/accounts/{account_id}/r2/buckets/{bucket_name}/lifecycle", {"rules": []}],
    "required": ["rules"],
    "option_headers": {"jurisdiction": "cf-r2-jurisdiction"},
    "gone": {"rules": [[], None]},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "bucket_name": dict(type="str", required=True),
    "rules": dict(
        type="list",
        elements="dict",
        options={
            "abort_multipart_uploads_transition": dict(
                type="dict",
                options={
                    "condition": dict(
                        type="dict",
                        options={
                            "max_age": dict(type="int", required=True),
                            "type": dict(type="str", choices=["Age"], required=True),
                        },
                    ),
                },
            ),
            "conditions": dict(
                type="dict",
                required=True,
                options={
                    "prefix": dict(type="str", required=True),
                },
            ),
            "delete_objects_transition": dict(
                type="dict",
                options={
                    "condition": dict(
                        type="dict",
                        options={
                            "date": dict(type="str"),
                            "max_age": dict(type="int"),
                            "type": dict(type="str", choices=["Age", "Date"], required=True),
                        },
                    ),
                },
            ),
            "enabled": dict(type="bool", required=True),
            "id": dict(type="str", required=True),
            "storage_class_transitions": dict(
                type="list",
                elements="dict",
                options={
                    "condition": dict(
                        type="dict",
                        required=True,
                        options={
                            "date": dict(type="str"),
                            "max_age": dict(type="int"),
                            "type": dict(type="str", choices=["Age", "Date"], required=True),
                        },
                    ),
                    "storage_class": dict(type="str", choices=["InfrequentAccess"], required=True),
                },
            ),
        },
    ),
    "jurisdiction": dict(type="str"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
