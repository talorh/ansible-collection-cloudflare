#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: cloudforce_one_request_message
short_description: Manage Cloudflare Cloudforce One request messages
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Adds a message to a Cloudforce One request.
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
      - The ID of an existing request message.
      - You only need it to change O(content), or when more than one object matches O(match_on).
    type: str
  request_id:
    description:
      - The ID of the request.
    type: str
    required: true
  content:
    description:
      - The text of the message.
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing request message when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - content
    default:
      - content
  state:
    description:
      - Whether the request message should exist.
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
  - name: Cloudflare documentation for Cloudforce One request messages
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/security-center/cloudforce-one/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Add more detail to a request
  talorh.cloudflare.cloudforce_one_request_message:
    account_id: Example Bank
    request_id: f174e90a-fafe-4643-bbbc-4a0ed4fc8415
    content: We have seen three more domains this morning.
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
    author:
      description:
        - Author of message.
      returned: when Cloudflare returns it
      type: str
      sample: user@domain.com
    content:
      description:
        - The text of the message.
      returned: when Cloudflare returns it
      type: str
      sample: Can you elaborate on the type of DoS that occurred?
    created:
      description:
        - Defines the message creation time.
      returned: when Cloudflare returns it
      type: str
      sample: '2022-01-01T00:00:00Z'
    id:
      description:
        - Message ID.
      returned: when Cloudflare returns it
      type: int
    is_follow_on_request:
      description:
        - Whether the message is a follow-on request.
      returned: when Cloudflare returns it
      type: bool
    updated:
      description:
        - Defines the message last updated time.
      returned: when Cloudflare returns it
      type: str
      sample: '2022-01-01T00:00:00Z'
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
    "name": "cloudforce_one_request_message",
    "fields": {"content": {}},
    "create": ["POST", "/accounts/{account_id}/cloudforce-one/requests/{request_id}/message/new"],
    "update": ["PUT", "/accounts/{account_id}/cloudforce-one/requests/{request_id}/message/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/cloudforce-one/requests/{request_id}/message/{id}"],
    "list": "/accounts/{account_id}/cloudforce-one/requests/{request_id}/message",
    "match": ["content"],
    "required": ["content"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "request_id": dict(type="str", required=True),
    "content": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["content"], default=["content"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=ListedByPost)


if __name__ == "__main__":
    main()
