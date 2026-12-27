#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: cloudforce_one_request
short_description: Manage Cloudflare Cloudforce One requests
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Asks Cloudflare's threat research team a question.
  - Needs a Cloudforce One subscription.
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
      - The ID of an existing request for information.
      - You only need it to change O(summary), or when more than one object matches O(match_on).
    type: str
  content:
    description:
      - The question in full.
      - Required when the object doesn't exist yet.
    type: str
  priority:
    description:
      - How urgent the request is, such as V(routine), V(high) or V(urgent).
    type: str
  request_type:
    description:
      - The kind of request, such as V(Victomology). The API lists the kinds you can use.
      - Required when the object doesn't exist yet.
    type: str
  summary:
    description:
      - A short title. The module uses it to find the request again.
      - Required when the object doesn't exist yet.
    type: str
  tlp:
    description:
      - Who the answer can be shared with.
    type: str
    choices:
      - clear
      - amber
      - amber-strict
      - green
      - red
  match_on:
    description:
      - The options that identify an existing request for information when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - content
      - summary
      - tlp
    default:
      - summary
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
      - Whether the request for information should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Cloudforce One Write) permission.
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for Cloudforce One requests
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/security-center/cloudforce-one/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Ask about a phishing campaign
  talorh.cloudflare.cloudforce_one_request:
    account_id: Example Bank
    summary: Phishing campaign against our customers
    content: What do you know about the group behind login-example.com?
    request_type: Threat Detection and Prevention
    priority: routine
    tlp: amber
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
        - Identifier.
      returned: when Cloudflare returns it
      type: str
    completed:
      description:
        - The completed.
      returned: when Cloudflare returns it
      type: str
      sample: '2022-04-01T05:20:00Z'
    content:
      description:
        - The question in full.
      returned: when Cloudflare returns it
      type: str
      sample: What regions were most effected by the recent DoS?
    created:
      description:
        - The created.
      returned: when Cloudflare returns it
      type: str
      sample: '2022-04-01T05:20:00Z'
    id:
      description:
        - UUID.
      returned: when Cloudflare returns it
      type: str
      sample: f174e90a-fafe-4643-bbbc-4a0ed4fc8415
    message_tokens:
      description:
        - Tokens for the request messages.
      returned: when Cloudflare returns it
      type: int
      sample: 1
    priority:
      description:
        - How urgent the request is, such as V(routine), V(high) or V(urgent).
      returned: when Cloudflare returns it
      type: str
      sample: '2022-04-01T05:20:00Z'
    readable_id:
      description:
        - Readable Request ID.
      returned: when Cloudflare returns it
      type: str
      sample: RFI-2022-000001
    request:
      description:
        - Requested information from request.
      returned: when Cloudflare returns it
      type: str
      sample: Victomology
    request_type:
      description:
        - The kind of request, such as V(Victomology). The API lists the kinds you can use.
      returned: when Cloudflare returns it
      type: str
    status:
      description:
        - Request Status.
      returned: when Cloudflare returns it
      type: str
    summary:
      description:
        - A short title. The module uses it to find the request again.
      returned: when Cloudflare returns it
      type: str
      sample: DoS attack
    tlp:
      description:
        - Who the answer can be shared with.
      returned: when Cloudflare returns it
      type: str
    tokens:
      description:
        - Tokens for the request.
      returned: when Cloudflare returns it
      type: int
      sample: 16
    updated:
      description:
        - The updated.
      returned: when Cloudflare returns it
      type: str
      sample: '2022-04-01T05:20:00Z'
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.security import ListedByPost
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "cloudforce_one_request",
    "fields": {
        "content": {},
        "priority": {"hidden": True},
        "request_type": {"hidden": True},
        "summary": {},
        "tlp": {"nocase": True},
    },
    "create": ["POST", "/accounts/{account_id}/cloudforce-one/requests/new"],
    "read": ["GET", "/accounts/{account_id}/cloudforce-one/requests/{id}"],
    "update": ["PUT", "/accounts/{account_id}/cloudforce-one/requests/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/cloudforce-one/requests/{id}"],
    "list": "/accounts/{account_id}/cloudforce-one/requests",
    "match": ["summary"],
    "required": ["summary", "content", "request_type"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "content": dict(type="str"),
    "priority": dict(type="str"),
    "request_type": dict(type="str"),
    "summary": dict(type="str"),
    "tlp": dict(type="str", choices=["clear", "amber", "amber-strict", "green", "red"]),
    "match_on": dict(type="list", elements="str", choices=["content", "summary", "tlp"], default=["summary"]),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=ListedByPost)


if __name__ == "__main__":
    main()
