#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: leaked_credential_check_rule
short_description: Manage Cloudflare leaked credentials detection locations
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Tells Cloudflare where your sign-in requests hold the username and password, when it can't find them by
    itself.
extends_documentation_fragment:
  - talorh.cloudflare.auth
  - talorh.cloudflare.attributes
options:
  zone_id:
    description:
      - The ID or name of the zone.
      - If you leave it out, the module uses the E(CLOUDFLARE_ZONE_ID) environment variable.
    type: str
    required: true
  id:
    description:
      - The ID of an existing detection location.
      - You only need it to change O(username) and O(password), or when more than one object matches
        O(match_on).
    type: str
  password:
    description:
      - The expression that finds the password.
      - Required when the object doesn't exist yet.
    type: str
  username:
    description:
      - The expression that finds the username.
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing detection location when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - password
      - username
    default:
      - username
      - password
  state:
    description:
      - Whether the detection location should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Zone WAF Write) permission.
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for leaked credentials detection locations
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/waf/detections/leaked-credentials/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Check the fields of our JSON sign-in request
  talorh.cloudflare.leaked_credential_check_rule:
    zone_id: example.com
    username: lookup_json_string(http.request.body.raw, "user")
    password: lookup_json_string(http.request.body.raw, "secret")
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
    id:
      description:
        - Defines the unique ID for this custom detection.
      returned: when Cloudflare returns it
      type: str
      sample: 18a14bafaa8eb1df04ce683ec18c765e
    password:
      description:
        - The expression that finds the password.
      returned: when Cloudflare returns it
      type: str
      sample: lookup_json_string(http.request.body.raw, "secret")
    username:
      description:
        - The expression that finds the username.
      returned: when Cloudflare returns it
      type: str
      sample: lookup_json_string(http.request.body.raw, "user")
    zone_id:
      description:
        - Defines an identifier.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "leaked_credential_check_rule",
    "fields": {"password": {}, "username": {}},
    "create": ["POST", "/zones/{zone_id}/leaked-credential-checks/detections"],
    "read": ["GET", "/zones/{zone_id}/leaked-credential-checks/detections/{id}"],
    "update": ["PUT", "/zones/{zone_id}/leaked-credential-checks/detections/{id}"],
    "delete": ["DELETE", "/zones/{zone_id}/leaked-credential-checks/detections/{id}"],
    "list": "/zones/{zone_id}/leaked-credential-checks/detections",
    "match": ["username", "password"],
    "required": ["username", "password"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "id": dict(type="str"),
    "password": dict(type="str", no_log=False),
    "username": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["password", "username"], default=["username", "password"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
