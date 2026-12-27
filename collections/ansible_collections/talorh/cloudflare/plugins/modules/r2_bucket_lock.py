#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: r2_bucket_lock
short_description: Manage Cloudflare R2 bucket locks
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Stops objects from being deleted or overwritten for a set time, for example to meet record-keeping rules.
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
      - Every lock. A lock that isn't in the list is removed.
      - Required when the object doesn't exist yet.
    type: list
    elements: dict
    suboptions:
      condition:
        description:
          - Condition to apply a lock rule to an object for how long in seconds.
        type: dict
        required: true
        suboptions:
          date:
            description:
              - The date.
            type: str
          max_age_seconds:
            description:
              - The max age seconds.
            type: int
          type:
            description:
              - The type.
            type: str
            choices:
              - Age
              - Date
              - Indefinite
            required: true
      enabled:
        description:
          - Whether or not this rule is in effect.
        type: bool
        required: true
      id:
        description:
          - A name for the lock, which must be unique in the bucket.
        type: str
        required: true
      prefix:
        description:
          - Which objects to lock, by the start of their name. Leave it out for all of them.
        type: str
  jurisdiction:
    description:
      - The jurisdiction the bucket is in.
    type: str
  state:
    description:
      - Whether the set of bucket locks should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Workers R2 Storage Write) permission.
seealso:
  - name: Cloudflare documentation for R2 bucket locks
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/r2/buckets/bucket-locks/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Keep audit logs for seven years
  talorh.cloudflare.r2_bucket_lock:
    account_id: Example Bank
    bucket_name: example-logs
    rules:
      - id: audit
        enabled: true
        prefix: audit/
        condition:
          type: Age
          max_age_seconds: 220752000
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
        - Every lock. A lock that isn't in the list is removed.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        condition:
          description:
            - Condition to apply a lock rule to an object for how long in seconds.
          returned: when Cloudflare returns it
          type: dict
          contains:
            date:
              description:
                - The date.
              returned: when Cloudflare returns it
              type: str
            max_age_seconds:
              description:
                - The max age seconds.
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
            - A name for the lock, which must be unique in the bucket.
          returned: when Cloudflare returns it
          type: str
        prefix:
          description:
            - Which objects to lock, by the start of their name. Leave it out for all of them.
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
    "name": "r2_bucket_lock",
    "fields": {
        "rules": {
            "unordered": True,
            "fields": {
                "condition": {
                    "fields": {"date": {}, "max_age_seconds": {"wire": "maxAgeSeconds"}, "type": {"nocase": True}}
                },
                "enabled": {},
                "id": {},
                "prefix": {},
            },
        },
        "jurisdiction": {},
    },
    "create": ["PUT", "/accounts/{account_id}/r2/buckets/{bucket_name}/lock"],
    "read": ["GET", "/accounts/{account_id}/r2/buckets/{bucket_name}/lock"],
    "update": ["PUT", "/accounts/{account_id}/r2/buckets/{bucket_name}/lock"],
    "delete": ["DELETE", "/accounts/{account_id}/r2/buckets/{bucket_name}/lock"],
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
            "condition": dict(
                type="dict",
                required=True,
                options={
                    "date": dict(type="str"),
                    "max_age_seconds": dict(type="int"),
                    "type": dict(type="str", choices=["Age", "Date", "Indefinite"], required=True),
                },
            ),
            "enabled": dict(type="bool", required=True),
            "id": dict(type="str", required=True),
            "prefix": dict(type="str"),
        },
    ),
    "jurisdiction": dict(type="str"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
