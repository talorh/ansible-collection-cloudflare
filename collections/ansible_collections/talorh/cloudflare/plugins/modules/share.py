#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: share
short_description: Manage Cloudflare resource shares
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Shares configuration, such as Gateway policies and WAF rulesets, with other accounts in your organization.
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
      - The ID of an existing resource share.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  excluded_recipients:
    description:
      - Accounts to exclude from an organization-targeted share. Only allowed when O(recipients) contains no
        account entries. The share owner cannot be excluded. Duplicate entries are ignored.
      - Can't be changed on an existing object. See O(recreate).
    type: list
    elements: dict
    suboptions:
      account_id:
        description:
          - The account to exclude from the organization-targeted share.
        type: str
        required: true
  name:
    description:
      - The name of the share.
      - Required when the object doesn't exist yet.
    type: str
  recipients:
    description:
      - The recipients.
      - Can't be changed on an existing object. See O(recreate).
    type: list
    elements: dict
    suboptions:
      organization_id:
        description:
          - Organization identifier.
        type: str
      recipient_account_id:
        description:
          - The account that will receive the share.
        type: str
  resources:
    description:
      - The resources.
      - Can't be changed on an existing object. See O(recreate).
    type: list
    elements: dict
    suboptions:
      meta:
        description:
          - Settings for the shared resource. Use an empty dictionary if there are none.
        type: dict
        required: true
      resource_account_id:
        description:
          - The account that owns the resource. Must match the O(account_id) in the path.
        type: str
        required: true
      resource_id:
        description:
          - Identifier assigned by the service that owns the shared resource.
        type: str
        required: true
      resource_type:
        description:
          - Resource Type.
        type: str
        choices:
          - custom-ruleset
          - gateway-policy
          - gateway-destination-ip
          - gateway-block-page-settings
          - gateway-extended-email-matching
          - idp-federation-grant
          - trust-grant
        required: true
  tags:
    description:
      - Tags associated with the share.
    type: dict
  match_on:
    description:
      - The options that identify an existing resource share when O(id) isn't set.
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
      - Whether the resource share should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Resource Sharing Read) permission.
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for resource shares
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/fundamentals/organizations/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Share a Gateway policy with the payments account
  talorh.cloudflare.share:
    account_id: Example Bank
    name: baseline-dns-policy
    recipients:
      - recipient_account_id: 023e105f4ecef8ad9ca31a8372d0c353
    resources:
      - resource_type: gateway-policy
        resource_account_id: 9a7806061c88ada191ed06f989cc3dac
        resource_id: f174e90a-fafe-4643-bbbc-4a0ed4fc8415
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
      sample: 023e105f4ecef8ad9ca31a8372d0c353
    account_name:
      description:
        - The display name of an account.
      returned: when Cloudflare returns it
      type: str
      sample: Account A
    associated_recipient_count:
      description:
        - The number of recipients in the 'associated' state. This field is only included when requested via
          the 'include_recipient_counts' parameter.
      returned: when Cloudflare returns it
      type: int
      sample: 10
    associating_recipient_count:
      description:
        - The number of recipients in the 'associating' state. This field is only included when requested via
          the 'include_recipient_counts' parameter.
      returned: when Cloudflare returns it
      type: int
      sample: 1
    created:
      description:
        - When the object was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2023-09-21T18:56:32.624632Z'
    disassociated_recipient_count:
      description:
        - The number of recipients in the 'disassociated' state. This field is only included when requested
          via the 'include_recipient_counts' parameter.
      returned: when Cloudflare returns it
      type: int
      sample: 0
    disassociating_recipient_count:
      description:
        - The number of recipients in the 'disassociating' state. This field is only included when requested
          via the 'include_recipient_counts' parameter.
      returned: when Cloudflare returns it
      type: int
      sample: 0
    excluded_recipients:
      description:
        - Accounts to exclude from an organization-targeted share. Only allowed when V(recipients) contains no
          account entries. The share owner cannot be excluded. Duplicate entries are ignored.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        account_id:
          description:
            - The account to exclude from the organization-targeted share.
          returned: when Cloudflare returns it
          type: str
    id:
      description:
        - Share identifier tag.
      returned: when Cloudflare returns it
      type: str
      sample: 3fd85f74b32742f1bff64a85009dda07
    kind:
      description:
        - The kind.
      returned: when Cloudflare returns it
      type: str
    modified:
      description:
        - When the object was last modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2023-09-21T18:56:32.624632Z'
    name:
      description:
        - The name of the share.
      returned: when Cloudflare returns it
      type: str
      sample: My Shared WAF Managed Rule
    organization_id:
      description:
        - Organization identifier.
      returned: when Cloudflare returns it
      type: str
      sample: 023e105f4ecef8ad9ca31a8372d0c353
    recipients:
      description:
        - The recipients.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        organization_id:
          description:
            - Organization identifier.
          returned: when Cloudflare returns it
          type: str
        recipient_account_id:
          description:
            - The account that will receive the share.
          returned: when Cloudflare returns it
          type: str
    resources:
      description:
        - The resources.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        meta:
          description:
            - Settings for the shared resource. Use an empty dictionary if there are none.
          returned: when Cloudflare returns it
          type: dict
        resource_account_id:
          description:
            - The account that owns the resource. Must match the V(account_id) in the path.
          returned: when Cloudflare returns it
          type: str
        resource_id:
          description:
            - Identifier assigned by the service that owns the shared resource.
          returned: when Cloudflare returns it
          type: str
        resource_type:
          description:
            - Resource Type.
          returned: when Cloudflare returns it
          type: str
    status:
      description:
        - The status.
      returned: when Cloudflare returns it
      type: str
    tags:
      description:
        - Tags associated with the share.
      returned: when Cloudflare returns it
      type: dict
    target_type:
      description:
        - The target type.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "share",
    "fields": {
        "excluded_recipients": {"unordered": True, "hidden": True, "fields": {"account_id": {}}},
        "name": {},
        "recipients": {
            "unordered": True,
            "hidden": True,
            "fields": {"organization_id": {}, "recipient_account_id": {}},
        },
        "resources": {
            "unordered": True,
            "hidden": True,
            "fields": {"meta": {}, "resource_account_id": {}, "resource_id": {}, "resource_type": {"nocase": True}},
        },
        "tags": {"map": True},
    },
    "create": ["POST", "/accounts/{account_id}/shares"],
    "read": ["GET", "/accounts/{account_id}/shares/{id}"],
    "update": ["PUT", "/accounts/{account_id}/shares/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/shares/{id}"],
    "list": "/accounts/{account_id}/shares",
    "match": ["name"],
    "required": ["name"],
    "immutable": ["excluded_recipients", "recipients", "resources"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "excluded_recipients": dict(
        type="list",
        elements="dict",
        options={
            "account_id": dict(type="str", required=True),
        },
    ),
    "name": dict(type="str"),
    "recipients": dict(
        type="list",
        elements="dict",
        options={
            "organization_id": dict(type="str"),
            "recipient_account_id": dict(type="str"),
        },
    ),
    "resources": dict(
        type="list",
        elements="dict",
        options={
            "meta": dict(type="dict", required=True),
            "resource_account_id": dict(type="str", required=True),
            "resource_id": dict(type="str", required=True),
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
                required=True,
            ),
        },
    ),
    "tags": dict(type="dict"),
    "match_on": dict(type="list", elements="str", choices=["name"], default=["name"]),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
