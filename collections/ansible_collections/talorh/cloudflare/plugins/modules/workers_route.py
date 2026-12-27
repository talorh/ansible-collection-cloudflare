#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: workers_route
short_description: Manage Cloudflare Workers routes
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Runs a Worker for requests that match a pattern, in front of your origin server.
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
      - The ID of an existing Workers route.
      - You only need it to change O(pattern), or when more than one object matches O(match_on).
    type: str
  pattern:
    description:
      - The addresses to match, such as V(www.example.com/api/*).
      - Required when the object doesn't exist yet.
    type: str
  script:
    description:
      - The name of the Worker. Leave it out to stop other routes from running a Worker here.
    type: str
  match_on:
    description:
      - The options that identify an existing Workers route when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - pattern
      - script
    default:
      - pattern
  state:
    description:
      - Whether the Workers route should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Workers Routes Write) permission.
seealso:
  - name: Cloudflare documentation for Workers routes
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/workers/configuration/routing/routes/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Run the Worker for the API
  talorh.cloudflare.workers_route:
    zone_id: example.com
    pattern: www.example.com/api/*
    script: orders-api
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
        - Identifier.
      returned: when Cloudflare returns it
      type: str
    pattern:
      description:
        - The addresses to match, such as V(www.example.com/api/*).
      returned: when Cloudflare returns it
      type: str
      sample: example.com/*
    script:
      description:
        - The name of the Worker. Leave it out to stop other routes from running a Worker here.
      returned: when Cloudflare returns it
      type: str
      sample: my-workers-script
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "workers_route",
    "fields": {"pattern": {}, "script": {}},
    "create": ["POST", "/zones/{zone_id}/workers/routes"],
    "read": ["GET", "/zones/{zone_id}/workers/routes/{id}"],
    "update": ["PUT", "/zones/{zone_id}/workers/routes/{id}"],
    "delete": ["DELETE", "/zones/{zone_id}/workers/routes/{id}"],
    "list": "/zones/{zone_id}/workers/routes",
    "match": ["pattern"],
    "required": ["pattern"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "id": dict(type="str"),
    "pattern": dict(type="str"),
    "script": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["pattern", "script"], default=["pattern"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
