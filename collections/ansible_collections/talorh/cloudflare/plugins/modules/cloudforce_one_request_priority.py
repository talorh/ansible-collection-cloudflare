#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: cloudforce_one_request_priority
short_description: Manage Cloudflare Cloudforce One priority intelligence requirements
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Tells Cloudflare's threat research team what matters most to you.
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
      - The ID of an existing priority intelligence requirement.
      - You only need it to change O(requirement), or when more than one object matches O(match_on).
    type: str
  labels:
    description:
      - Words that describe the requirement.
      - Required when the object doesn't exist yet.
    type: list
    elements: str
  priority:
    description:
      - How important it is, where 1 is the most important.
      - Required when the object doesn't exist yet.
    type: int
  requirement:
    description:
      - What you want to know about. The module uses it to find the requirement again.
      - Required when the object doesn't exist yet.
    type: str
  tlp:
    description:
      - Who the answer can be shared with.
      - Required when the object doesn't exist yet.
    type: str
    choices:
      - clear
      - amber
      - amber-strict
      - green
      - red
  match_on:
    description:
      - The options that identify an existing priority intelligence requirement when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - requirement
      - tlp
    default:
      - requirement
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
      - Whether the priority intelligence requirement should exist.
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
  - name: Cloudflare documentation for Cloudforce One priority intelligence requirements
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/security-center/cloudforce-one/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Follow attacks on Australian banks
  talorh.cloudflare.cloudforce_one_request_priority:
    account_id: Example Bank
    labels:
      - DoS
      - CVE
    priority: 1
    requirement: DoS attacks carried out against Australian banks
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
    content:
      description:
        - Request content.
      returned: when Cloudflare returns it
      type: str
    created:
      description:
        - The created.
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - UUID.
      returned: when Cloudflare returns it
      type: str
      sample: f174e90a-fafe-4643-bbbc-4a0ed4fc8415
    labels:
      description:
        - Words that describe the requirement.
      returned: when Cloudflare returns it
      type: list
      elements: str
    message_tokens:
      description:
        - Tokens for the request messages.
      returned: when Cloudflare returns it
      type: int
    priority:
      description:
        - How important it is, where 1 is the most important.
      returned: when Cloudflare returns it
      type: int
      sample: 1
    readable_id:
      description:
        - Readable Request ID.
      returned: when Cloudflare returns it
      type: str
    request:
      description:
        - Requested information from request.
      returned: when Cloudflare returns it
      type: str
    requirement:
      description:
        - What you want to know about. The module uses it to find the requirement again.
      returned: when Cloudflare returns it
      type: str
      sample: DoS attacks carried out by CVEs
    status:
      description:
        - Request Status.
      returned: when Cloudflare returns it
      type: str
    summary:
      description:
        - Brief description of the request.
      returned: when Cloudflare returns it
      type: str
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
    updated:
      description:
        - The updated.
      returned: when Cloudflare returns it
      type: str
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
    "name": "cloudforce_one_request_priority",
    "fields": {
        "labels": {"unordered": True, "hidden": True},
        "priority": {"hidden": True},
        "requirement": {"hidden": True},
        "tlp": {"nocase": True},
    },
    "create": ["POST", "/accounts/{account_id}/cloudforce-one/requests/priority/new"],
    "read": ["GET", "/accounts/{account_id}/cloudforce-one/requests/priority/{id}"],
    "update": ["PUT", "/accounts/{account_id}/cloudforce-one/requests/priority/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/cloudforce-one/requests/priority/{id}"],
    "list": "/accounts/{account_id}/cloudforce-one/requests/priority",
    "match": ["requirement"],
    "required": ["labels", "priority", "requirement", "tlp"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "labels": dict(type="list", elements="str"),
    "priority": dict(type="int"),
    "requirement": dict(type="str"),
    "tlp": dict(type="str", choices=["clear", "amber", "amber-strict", "green", "red"]),
    "match_on": dict(type="list", elements="str", choices=["requirement", "tlp"], default=["requirement"]),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=ListedByPost)


if __name__ == "__main__":
    main()
