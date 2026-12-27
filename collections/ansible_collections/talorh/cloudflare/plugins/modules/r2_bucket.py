#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: r2_bucket
short_description: Manage Cloudflare R2 buckets
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates buckets for object storage without egress fees.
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
  name:
    description:
      - The name of the bucket.
    type: str
    required: true
  jurisdiction:
    description:
      - Where the data must stay. Use the same value in every task for this bucket.
      - Cloudflare uses V(default) if you never set it.
    type: str
    choices:
      - default
      - eu
      - fedramp
      - us
      - fedramp-high
  location:
    description:
      - Where most requests come from. Cloudflare only uses this when it creates the bucket.
    type: str
    choices:
      - apac
      - eeur
      - enam
      - weur
      - wnam
      - oc
  storage_class:
    description:
      - The storage class for new objects.
      - Cloudflare uses V(Standard) if you never set it.
    type: str
    choices:
      - Standard
      - InfrequentAccess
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
      - Whether the R2 bucket should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - Cloudflare refuses to delete a bucket that still has objects in it. Empty it first.
  - The API token needs the C(Workers R2 Storage Write) permission.
seealso:
  - name: Cloudflare documentation for R2 buckets
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/r2/buckets/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Create a bucket for logs that stays in the European Union
  talorh.cloudflare.r2_bucket:
    account_id: Example Bank
    name: example-logs
    jurisdiction: eu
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
    creation_date:
      description:
        - Creation timestamp.
      returned: when Cloudflare returns it
      type: str
    jurisdiction:
      description:
        - Where the data must stay. Use the same value in every task for this bucket.
      returned: when Cloudflare returns it
      type: str
    location:
      description:
        - Where most requests come from. Cloudflare only uses this when it creates the bucket.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name of the bucket.
      returned: when Cloudflare returns it
      type: str
      sample: example-bucket
    storage_class:
      description:
        - The storage class for new objects.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.storage import R2Bucket
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "r2_bucket",
    "fields": {
        "jurisdiction": {"hidden": True, "nocase": True},
        "location": {"nocase": True, "lower": True},
        "storage_class": {"nocase": True},
        "name": {},
    },
    "create": ["POST", "/accounts/{account_id}/r2/buckets"],
    "read": ["GET", "/accounts/{account_id}/r2/buckets/{name}"],
    "update": ["PATCH", "/accounts/{account_id}/r2/buckets/{name}"],
    "delete": ["DELETE", "/accounts/{account_id}/r2/buckets/{name}"],
    "id": "name",
    "defaults": {"jurisdiction": "default", "storage_class": "Standard"},
    "option_headers": {"jurisdiction": "cf-r2-jurisdiction"},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "name": dict(type="str", required=True),
    "jurisdiction": dict(type="str", choices=["default", "eu", "fedramp", "us", "fedramp-high"]),
    "location": dict(type="str", choices=["apac", "eeur", "enam", "weur", "wnam", "oc"]),
    "storage_class": dict(type="str", choices=["Standard", "InfrequentAccess"]),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=R2Bucket)


if __name__ == "__main__":
    main()
