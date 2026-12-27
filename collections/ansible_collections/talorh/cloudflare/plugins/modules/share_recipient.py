#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: share_recipient
short_description: Manage Cloudflare share recipients
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Adds another account to an existing share.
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
      - The ID of an existing share recipient.
      - You only need it to change O(recipient_account_id), or when more than one object matches O(match_on).
    type: str
  share_id:
    description:
      - The ID or name of the share.
    type: str
    required: true
  recipient_account_id:
    description:
      - The ID of the account that receives the share.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  match_on:
    description:
      - The options that identify an existing share recipient when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - recipient_account_id
    default:
      - recipient_account_id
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
      - Whether the share recipient should exist.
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
  - name: Cloudflare documentation for share recipients
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/fundamentals/organizations/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Also share with the insurance account
  talorh.cloudflare.share_recipient:
    account_id: Example Bank
    share_id: 3fd85f74b32742f1bff64a85009dda07
    recipient_account_id: 023e105f4ecef8ad9ca31a8372d0c353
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
    association_status:
      description:
        - The current state of the recipient relative to the share. The V(desired_association_status) (not
          exposed in the response) tracks the target state set by the API; the background reconciliation
          workflow drives V(current_association_status) toward it.
        - V(associating) — The recipient was recently added; the workflow is pushing shared resources into the
          recipient account.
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
        - Share Recipient identifier tag.
      returned: when Cloudflare returns it
      type: str
      sample: 3fd85f74b32742f1bff64a85009dda07
    modified:
      description:
        - When the object was last modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2023-09-21T18:56:32.624632Z'
    recipient_account_id:
      description:
        - The ID of the account that receives the share.
      returned: when Cloudflare returns it
      type: str
      sample: 023e105f4ecef8ad9ca31a8372d0c353
    resources:
      description:
        - The resources.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        error:
          description:
            - Error from the most recent attempt to apply the resource to the recipient. Empty string when no
              error has been recorded.
          returned: when Cloudflare returns it
          type: str
        resource_id:
          description:
            - Identifier assigned by the service that owns the shared resource.
          returned: when Cloudflare returns it
          type: str
        resource_version:
          description:
            - Resource version applied to the recipient, if reconciliation has occurred.
          returned: when Cloudflare returns it
          type: int
        terminal:
          description:
            - Whether the error is terminal or will be continually retried.
          returned: when Cloudflare returns it
          type: bool
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "share_recipient",
    "fields": {"recipient_account_id": {"wire": "account_id", "hidden": True}},
    "create": ["POST", "/accounts/{account_id}/shares/{share_id}/recipients"],
    "read": ["GET", "/accounts/{account_id}/shares/{share_id}/recipients/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/shares/{share_id}/recipients/{id}"],
    "list": "/accounts/{account_id}/shares/{share_id}/recipients",
    "match": ["recipient_account_id"],
    "required": ["recipient_account_id"],
    "immutable": ["recipient_account_id"],
    "path_refs": {"share_id": "share"},
    "targets": {
        "share": {"label": "resource share", "list": "/accounts/{account_id}/shares", "name": "name", "id": "id"}
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "share_id": dict(type="str", required=True),
    "recipient_account_id": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["recipient_account_id"], default=["recipient_account_id"]),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
