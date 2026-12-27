#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: stream_webhook
short_description: Manage Cloudflare the Stream webhook
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Sets the address that Cloudflare Stream calls when a video is ready or has failed.
  - An account has one.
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
  notification_url:
    description:
      - The address to call.
    type: str
  state:
    description:
      - Whether the webhook should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The result holds the secret that signs each call. Set C(no_log=true) on the task to keep it out of the
    output.
  - The API token needs the C(Stream Write) permission.
seealso:
  - name: Cloudflare documentation for the Stream webhook
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/stream/manage-video-library/using-webhooks/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Tell our site when a video is ready
  talorh.cloudflare.stream_webhook:
    account_id: Example Bank
    notification_url: https://www.example.com/hooks/stream
    state: present
  no_log: true
  register: stream_webhook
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
        - The account identifier tag.
      returned: when Cloudflare returns it
      type: str
    modified:
      description:
        - The date and time the webhook was last modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-02T02:20:00Z'
    notification_url:
      description:
        - The address to call.
      returned: when Cloudflare returns it
      type: str
      sample: https://example.com
    secret:
      description:
        - The secret used to verify webhook signatures.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "stream_webhook",
    "fields": {"notification_url": {"wire": "notificationUrl"}},
    "create": ["PUT", "/accounts/{account_id}/stream/webhook"],
    "read": ["GET", "/accounts/{account_id}/stream/webhook"],
    "update": ["PUT", "/accounts/{account_id}/stream/webhook"],
    "delete": ["DELETE", "/accounts/{account_id}/stream/webhook"],
    "missing": [10003],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "notification_url": dict(type="str"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
