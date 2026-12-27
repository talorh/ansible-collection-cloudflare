#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: share_resource
short_description: Manage Cloudflare shared resources
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Adds another resource to an existing share.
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
      - The ID of an existing shared resource.
      - You only need it to change O(resource_id) and O(resource_type), or when more than one object matches
        O(match_on).
    type: str
  share_id:
    description:
      - The ID or name of the share.
    type: str
    required: true
  meta:
    description:
      - Settings for the shared resource. Use an empty dictionary if there are none.
      - Required when the object doesn't exist yet.
    type: dict
  resource_account_id:
    description:
      - The account that owns the resource. Must match the O(account_id) in the path.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  resource_id:
    description:
      - Identifier assigned by the service that owns the shared resource.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  resource_type:
    description:
      - Resource Type.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - custom-ruleset
      - gateway-policy
      - gateway-destination-ip
      - gateway-block-page-settings
      - gateway-extended-email-matching
      - idp-federation-grant
      - trust-grant
  match_on:
    description:
      - The options that identify an existing shared resource when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - resource_account_id
      - resource_id
      - resource_type
    default:
      - resource_id
      - resource_type
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
  state:
    description:
      - Whether the shared resource should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for shared resources
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/fundamentals/organizations/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Add a ruleset to the share
  talorh.cloudflare.share_resource:
    account_id: Example Bank
    share_id: 3fd85f74b32742f1bff64a85009dda07
    resource_type: custom-ruleset
    resource_account_id: 9a7806061c88ada191ed06f989cc3dac
    resource_id: 2f2feab2026849078ba485f918791bdc
    meta: {}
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
        - Account identifier.
      returned: when Cloudflare returns it
      type: str
    created:
      description:
        - When the object was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2023-09-21T18:56:32.624632Z'
    id:
      description:
        - Share Resource identifier.
      returned: when Cloudflare returns it
      type: str
      sample: 023e105f4ecef8ad9ca31a8372d0c353
    meta:
      description:
        - Settings for the shared resource. Use an empty dictionary if there are none.
      returned: when Cloudflare returns it
      type: dict
    modified:
      description:
        - When the object was last modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2023-09-21T18:56:32.624632Z'
    resource_account_id:
      description:
        - The account that owns the resource. Must match the V(account_id) in the path.
      returned: when Cloudflare returns it
      type: str
      sample: 023e105f4ecef8ad9ca31a8372d0c353
    resource_id:
      description:
        - Identifier assigned by the service that owns the shared resource.
      returned: when Cloudflare returns it
      type: str
      sample: 0a679032-bbb2-4b7e-9acc-dd5c5cb27a17
    resource_type:
      description:
        - Resource Type.
      returned: when Cloudflare returns it
      type: str
    resource_version:
      description:
        - Resource Version.
      returned: when Cloudflare returns it
      type: int
    status:
      description:
        - Resource Status.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "share_resource",
    "fields": {"meta": {}, "resource_account_id": {}, "resource_id": {}, "resource_type": {"nocase": True}},
    "create": ["POST", "/accounts/{account_id}/shares/{share_id}/resources"],
    "read": ["GET", "/accounts/{account_id}/shares/{share_id}/resources/{id}"],
    "update": ["PUT", "/accounts/{account_id}/shares/{share_id}/resources/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/shares/{share_id}/resources/{id}"],
    "list": "/accounts/{account_id}/shares/{share_id}/resources",
    "match": ["resource_id", "resource_type"],
    "query": {"resource_type": "resource_type"},
    "required": ["meta", "resource_account_id", "resource_id", "resource_type"],
    "immutable": ["resource_account_id", "resource_id", "resource_type"],
    "path_refs": {"share_id": "share"},
    "targets": {
        "share": {"label": "resource share", "list": "/accounts/{account_id}/shares", "name": "name", "id": "id"}
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "share_id": dict(type="str", required=True),
    "meta": dict(type="dict"),
    "resource_account_id": dict(type="str"),
    "resource_id": dict(type="str"),
    "resource_type": dict(
        type="str",
        choices=[
            "custom-ruleset",
            "gateway-policy",
            "gateway-destination-ip",
            "gateway-block-page-settings",
            "gateway-extended-email-matching",
            "idp-federation-grant",
            "trust-grant",
        ],
    ),
    "match_on": dict(
        type="list",
        elements="str",
        choices=["resource_account_id", "resource_id", "resource_type"],
        default=["resource_id", "resource_type"],
    ),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
