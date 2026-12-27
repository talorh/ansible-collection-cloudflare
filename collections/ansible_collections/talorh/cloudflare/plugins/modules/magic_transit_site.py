#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: magic_transit_site
short_description: Manage Cloudflare Cloudflare WAN sites
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Describes a branch office or data centre that uses a Cloudflare One Appliance.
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
      - The ID of an existing site.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  connector_id:
    description:
      - The ID of the appliance at the site.
    type: str
  description:
    description:
      - The description.
    type: str
  ha_mode:
    description:
      - Whether the site has two appliances.
      - Can't be changed on an existing object. See O(recreate).
    type: bool
  location:
    description:
      - Where the site is.
    type: dict
    suboptions:
      lat:
        description:
          - Latitude.
        type: str
      lon:
        description:
          - Longitude.
        type: str
  name:
    description:
      - The name of the site.
      - Required when the object doesn't exist yet.
    type: str
  secondary_connector_id:
    description:
      - The ID of the second appliance at a high availability site.
    type: str
  match_on:
    description:
      - The options that identify an existing site when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - connector_id
      - name
      - secondary_connector_id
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
      - Whether the site should exist.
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
  - name: Cloudflare documentation for Cloudflare WAN sites
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-wan/configuration/appliance/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Add the Brisbane branch
  talorh.cloudflare.magic_transit_site:
    account_id: Example Bank
    name: brisbane-branch
    description: 1 Example Street
    location:
      lat: '-27.4698'
      lon: '153.0251'
    state: present
  register: brisbane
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
    connector_id:
      description:
        - The ID of the appliance at the site.
      returned: when Cloudflare returns it
      type: str
      sample: ac60d3d0435248289d446cedd870bcf4
    description:
      description:
        - The description.
      returned: when Cloudflare returns it
      type: str
    ha_mode:
      description:
        - Whether the site has two appliances.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
      sample: 023e105f4ecef8ad9ca31a8372d0c353
    location:
      description:
        - Where the site is.
      returned: when Cloudflare returns it
      type: dict
      contains:
        lat:
          description:
            - Latitude.
          returned: when Cloudflare returns it
          type: str
        lon:
          description:
            - Longitude.
          returned: when Cloudflare returns it
          type: str
    name:
      description:
        - The name of the site.
      returned: when Cloudflare returns it
      type: str
      sample: site_1
    secondary_connector_id:
      description:
        - The ID of the second appliance at a high availability site.
      returned: when Cloudflare returns it
      type: str
      sample: 8d67040d3835dbcf46ce29da440dc482
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "magic_transit_site",
    "fields": {
        "connector_id": {},
        "description": {},
        "ha_mode": {},
        "location": {"fields": {"lat": {}, "lon": {}}},
        "name": {},
        "secondary_connector_id": {},
    },
    "create": ["POST", "/accounts/{account_id}/magic/sites"],
    "read": ["GET", "/accounts/{account_id}/magic/sites/{id}"],
    "update": ["PUT", "/accounts/{account_id}/magic/sites/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/magic/sites/{id}"],
    "list": "/accounts/{account_id}/magic/sites",
    "match": ["name"],
    "required": ["name"],
    "immutable": ["ha_mode"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "connector_id": dict(type="str"),
    "description": dict(type="str"),
    "ha_mode": dict(type="bool"),
    "location": dict(
        type="dict",
        options={
            "lat": dict(type="str"),
            "lon": dict(type="str"),
        },
    ),
    "name": dict(type="str"),
    "secondary_connector_id": dict(type="str"),
    "match_on": dict(
        type="list", elements="str", choices=["connector_id", "name", "secondary_connector_id"], default=["name"]
    ),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
