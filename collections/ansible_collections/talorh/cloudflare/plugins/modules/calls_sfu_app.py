#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: calls_sfu_app
short_description: Manage Cloudflare Realtime SFU apps
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates apps for the Cloudflare Realtime SFU, which carries audio, video and data between people.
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
      - The ID of an existing Realtime app.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  name:
    description:
      - The name of the app.
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing Realtime app when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
    default:
      - name
  state:
    description:
      - Whether the Realtime app should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - Cloudflare returns the app's secret only once, when it creates the app. Set C(no_log=true) on the task and
    store the secret straight away.
  - Cloudflare plans to turn off this API on 15 September 2027.
  - The API token needs the C(Calls Write) permission.
seealso:
  - name: Cloudflare documentation for Realtime SFU apps
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/realtime/sfu/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Create an app for video calls
  talorh.cloudflare.calls_sfu_app:
    account_id: Example Bank
    name: video-calls
    state: present
  no_log: true
  register: video_calls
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
    created:
      description:
        - The date and time the item was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-02T02:20:00Z'
    modified:
      description:
        - The date and time the item was last modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-02T02:20:00Z'
    name:
      description:
        - The name of the app.
      returned: when Cloudflare returns it
      type: str
      sample: production-realtime-app
    secret:
      description:
        - Bearer token.
      returned: when Cloudflare returns it
      type: str
    uid:
      description:
        - A Cloudflare-generated unique identifier for a item.
      returned: when Cloudflare returns it
      type: str
      sample: 2a95132c15732412d22c1476fa83f27a
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "calls_sfu_app",
    "fields": {"name": {}},
    "create": ["POST", "/accounts/{account_id}/calls/apps"],
    "read": ["GET", "/accounts/{account_id}/calls/apps/{id}"],
    "update": ["PUT", "/accounts/{account_id}/calls/apps/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/calls/apps/{id}"],
    "list": "/accounts/{account_id}/calls/apps",
    "id": "uid",
    "match": ["name"],
    "required": ["name"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "name": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["name"], default=["name"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
