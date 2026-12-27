#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: ai_search_token
short_description: Manage Cloudflare AI Search tokens
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Saves the API token that AI Search uses to read your content.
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
      - The ID of an existing AI Search token.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  cf_api_id:
    description:
      - The ID of the API token.
      - Required when the object doesn't exist yet.
    type: str
  cf_api_key:
    description:
      - The API token. Cloudflare never returns it.
      - Needed to create or change this, because Cloudflare doesn't return it.
      - Required when the object doesn't exist yet.
    type: str
  legacy:
    description:
      - The legacy.
      - Cloudflare uses V(true) if you never set it.
    type: bool
  name:
    description:
      - The name of the token.
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing AI Search token when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - cf_api_id
      - name
    default:
      - name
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
      - Whether the AI Search token should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(AI Search Write) permission.
seealso:
  - name: Cloudflare documentation for AI Search tokens
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/ai-search/configuration/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Save the token
  talorh.cloudflare.ai_search_token:
    account_id: Example Bank
    name: support-indexing
    cf_api_id: 023e105f4ecef8ad9ca31a8372d0c353
    cf_api_key: '{{ vault_ai_search_token }}'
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
        - The account ID.
      returned: when Cloudflare returns it
      type: str
    cf_api_id:
      description:
        - The ID of the API token.
      returned: when Cloudflare returns it
      type: str
    cf_api_key:
      description:
        - The API token. Cloudflare never returns it.
      returned: when Cloudflare returns it
      type: str
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
    created_by:
      description:
        - The created by.
      returned: when Cloudflare returns it
      type: str
    enabled:
      description:
        - The enabled.
      returned: when Cloudflare returns it
      type: bool
    id:
      description:
        - The ID.
      returned: when Cloudflare returns it
      type: str
    legacy:
      description:
        - The legacy.
      returned: when Cloudflare returns it
      type: bool
    modified_at:
      description:
        - The modified at.
      returned: when Cloudflare returns it
      type: str
    modified_by:
      description:
        - The modified by.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name of the token.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "ai_search_token",
    "fields": {"cf_api_id": {}, "cf_api_key": {"secret": True, "needed": True}, "legacy": {}, "name": {}},
    "create": ["POST", "/accounts/{account_id}/ai-search/tokens"],
    "read": ["GET", "/accounts/{account_id}/ai-search/tokens/{id}"],
    "update": ["PUT", "/accounts/{account_id}/ai-search/tokens/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/ai-search/tokens/{id}"],
    "list": "/accounts/{account_id}/ai-search/tokens",
    "match": ["name"],
    "required": ["cf_api_id", "cf_api_key", "name"],
    "defaults": {"legacy": True},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "cf_api_id": dict(type="str"),
    "cf_api_key": dict(type="str", no_log=True),
    "legacy": dict(type="bool"),
    "name": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["cf_api_id", "name"], default=["name"]),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
