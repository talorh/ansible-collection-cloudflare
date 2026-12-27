#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: magic_transit_cf1_site
short_description: Manage Cloudflare Cloudflare One sites
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Groups the tunnels and connectors of one location, so you can see its health in one place.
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
      - The ID of an existing Cloudflare One site.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  description:
    description:
      - A note about the site.
    type: str
  location:
    description:
      - Where the site is.
    type: dict
    suboptions:
      lat:
        description:
          - Latitude of the CF1 Site.
        type: float
      long:
        description:
          - Longitude of the CF1 Site.
        type: float
      name:
        description:
          - Name of nearest town, city, or village.
        type: str
  name:
    description:
      - The name of the site.
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing Cloudflare One site when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
    default:
      - name
  state:
    description:
      - Whether the Cloudflare One site should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Magic WAN Write) permission.
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for Cloudflare One sites
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-wan/configuration/common-settings/sites/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Add the Sydney data centre
  talorh.cloudflare.magic_transit_cf1_site:
    account_id: Example Bank
    name: sydney
    description: Primary data centre
    location:
      name: Sydney
      lat: -33.8688
      long: 151.2093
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
    created_on:
      description:
        - The created on.
      returned: when Cloudflare returns it
      type: str
    description:
      description:
        - A note about the site.
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
    location:
      description:
        - Where the site is.
      returned: when Cloudflare returns it
      type: dict
      contains:
        lat:
          description:
            - Latitude of the CF1 Site.
          returned: when Cloudflare returns it
          type: float
        long:
          description:
            - Longitude of the CF1 Site.
          returned: when Cloudflare returns it
          type: float
        name:
          description:
            - Name of nearest town, city, or village.
          returned: when Cloudflare returns it
          type: str
    modified_on:
      description:
        - The modified on.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name of the site.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "magic_transit_cf1_site",
    "fields": {"description": {}, "location": {"fields": {"lat": {}, "long": {}, "name": {}}}, "name": {}},
    "create": ["POST", "/accounts/{account_id}/magic/cf1_sites"],
    "read": ["GET", "/accounts/{account_id}/magic/cf1_sites/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/magic/cf1_sites/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/magic/cf1_sites/{id}"],
    "list": "/accounts/{account_id}/magic/cf1_sites",
    "match": ["name"],
    "required": ["name"],
    "body": "list",
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "description": dict(type="str"),
    "location": dict(
        type="dict",
        options={
            "lat": dict(type="float"),
            "long": dict(type="float"),
            "name": dict(type="str"),
        },
    ),
    "name": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["name"], default=["name"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
