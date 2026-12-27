#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: turnstile_widget
short_description: Manage Cloudflare Turnstile widgets
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates widgets that check visitors are human without a puzzle.
  - The result includes the site key for your pages and the secret for your server.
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
      - The ID of an existing Turnstile widget.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  bot_fight_mode:
    description:
      - If bot_fight_mode is set to V(true), Cloudflare issues computationally expensive challenges in
        response to malicious bots (ENT only).
    type: bool
  clearance_level:
    description:
      - If Turnstile is embedded on a Cloudflare site and the widget should grant challenge clearance, this
        setting can determine the clearance level to be set.
    type: str
    choices:
      - no_clearance
      - jschallenge
      - managed
      - interactive
  domains:
    description:
      - The domains that can show the widget.
      - Required when the object doesn't exist yet.
    type: list
    elements: str
  ephemeral_id:
    description:
      - Return the Ephemeral ID in /siteverify (ENT only).
    type: bool
  mode:
    description:
      - Widget Mode.
      - Required when the object doesn't exist yet.
    type: str
    choices:
      - non-interactive
      - invisible
      - managed
  name:
    description:
      - A name for the widget.
      - Required when the object doesn't exist yet.
    type: str
  offlabel:
    description:
      - Do not show any Cloudflare branding on the widget (ENT only).
      - Cloudflare uses V(false) if you never set it.
    type: bool
  region:
    description:
      - Region where this widget can be used. This cannot be changed after creation.
      - Cloudflare uses V(world) if you never set it.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - world
      - china
  match_on:
    description:
      - The options that identify an existing Turnstile widget when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - clearance_level
      - mode
      - name
      - region
    default:
      - name
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
  state:
    description:
      - Whether the Turnstile widget should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The result holds the widget's secret. Set C(no_log=true) on the task if you don't want it in the job
    output.
  - The API token needs the C(Turnstile Sites Write) permission.
seealso:
  - name: Cloudflare documentation for Turnstile widgets
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/turnstile/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Protect the sign-up form
  talorh.cloudflare.turnstile_widget:
    account_id: Example Bank
    name: Sign-up form
    mode: managed
    domains:
      - example.com
    state: present
  no_log: true
  register: signup_widget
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
    bot_fight_mode:
      description:
        - If bot_fight_mode is set to V(true), Cloudflare issues computationally expensive challenges in
          response to malicious bots (ENT only).
      returned: when Cloudflare returns it
      type: bool
      sample: false
    clearance_level:
      description:
        - If Turnstile is embedded on a Cloudflare site and the widget should grant challenge clearance, this
          setting can determine the clearance level to be set.
      returned: when Cloudflare returns it
      type: str
      sample: interactive
    created_on:
      description:
        - When the widget was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.123123Z'
    deployed_via:
      description:
        - Origin that created this widget, recorded at creation time and immutable afterward. Server-derived
          from the create request; not client-settable. Omitted from the response for widgets created before
          this field existed.
      returned: when Cloudflare returns it
      type: str
      sample: wrangler
    domains:
      description:
        - The domains that can show the widget.
      returned: when Cloudflare returns it
      type: list
      elements: str
    ephemeral_id:
      description:
        - Return the Ephemeral ID in /siteverify (ENT only).
      returned: when Cloudflare returns it
      type: bool
      sample: false
    last_modified_via:
      description:
        - Origin of the most recent mutation (create, update, delete, or secret rotation). Server-derived; not
          client-settable. Omitted for widgets last mutated before this field existed.
      returned: when Cloudflare returns it
      type: str
      sample: dashboard
    mode:
      description:
        - Widget Mode.
      returned: when Cloudflare returns it
      type: str
      sample: invisible
    modified_on:
      description:
        - When the widget was modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.123123Z'
    name:
      description:
        - A name for the widget.
      returned: when Cloudflare returns it
      type: str
      sample: blog.cloudflare.com login form
    offlabel:
      description:
        - Do not show any Cloudflare branding on the widget (ENT only).
      returned: when Cloudflare returns it
      type: bool
      sample: false
    region:
      description:
        - Region where this widget can be used. This cannot be changed after creation.
      returned: when Cloudflare returns it
      type: str
    secret:
      description:
        - Secret key for this widget.
      returned: when Cloudflare returns it
      type: str
    sitekey:
      description:
        - Widget item identifier tag.
      returned: when Cloudflare returns it
      type: str
      sample: 0x4AAF00AAAABn0R22HWm-YUc
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "turnstile_widget",
    "fields": {
        "bot_fight_mode": {},
        "clearance_level": {"nocase": True},
        "domains": {"unordered": True},
        "ephemeral_id": {},
        "mode": {"nocase": True},
        "name": {},
        "offlabel": {},
        "region": {"nocase": True},
    },
    "create": ["POST", "/accounts/{account_id}/challenges/widgets"],
    "read": ["GET", "/accounts/{account_id}/challenges/widgets/{id}"],
    "update": ["PUT", "/accounts/{account_id}/challenges/widgets/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/challenges/widgets/{id}"],
    "list": "/accounts/{account_id}/challenges/widgets",
    "id": "sitekey",
    "match": ["name"],
    "required": ["domains", "mode", "name"],
    "immutable": ["region"],
    "defaults": {"offlabel": False, "region": "world"},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "bot_fight_mode": dict(type="bool"),
    "clearance_level": dict(type="str", choices=["no_clearance", "jschallenge", "managed", "interactive"]),
    "domains": dict(type="list", elements="str"),
    "ephemeral_id": dict(type="bool"),
    "mode": dict(type="str", choices=["non-interactive", "invisible", "managed"]),
    "name": dict(type="str"),
    "offlabel": dict(type="bool"),
    "region": dict(type="str", choices=["world", "china"]),
    "match_on": dict(
        type="list", elements="str", choices=["clearance_level", "mode", "name", "region"], default=["name"]
    ),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
