#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: account_dns_settings_internal_view
short_description: Manage Cloudflare internal DNS views
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Groups internal DNS zones into a view that Gateway resolver policies can use to answer private queries.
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
      - The ID of an existing internal DNS view.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  name:
    description:
      - The name of the view.
      - Required when the object doesn't exist yet.
    type: str
  zones:
    description:
      - The IDs or names of the internal zones in this view.
      - Required when the object doesn't exist yet.
    type: list
    elements: str
  match_on:
    description:
      - The options that identify an existing internal DNS view when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
    default:
      - name
  state:
    description:
      - Whether the internal DNS view should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(DNS View Write) permission.
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for internal DNS views
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/dns/internal-dns/dns-views/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Create a view for the Sydney office
  talorh.cloudflare.account_dns_settings_internal_view:
    account_id: Example Bank
    name: sydney-office
    zones:
      - 372e67954025e0ba6aaa6d586b9e0b59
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
    created_time:
      description:
        - When the view was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
      sample: 023e105f4ecef8ad9ca31a8372d0c353
    modified_time:
      description:
        - When the view was last modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    name:
      description:
        - The name of the view.
      returned: when Cloudflare returns it
      type: str
      sample: my view
    zones:
      description:
        - The IDs of the internal zones in this view.
      returned: when Cloudflare returns it
      type: list
      elements: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "account_dns_settings_internal_view",
    "fields": {"name": {}, "zones": {"unordered": True, "ref": "zone"}},
    "create": ["POST", "/accounts/{account_id}/dns_settings/views"],
    "read": ["GET", "/accounts/{account_id}/dns_settings/views/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/dns_settings/views/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/dns_settings/views/{id}"],
    "list": "/accounts/{account_id}/dns_settings/views",
    "match": ["name"],
    "query": {"name": "name"},
    "required": ["name", "zones"],
    "targets": {"zone": {"label": "zone", "list": "/zones", "name": "name", "id": "id"}},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "name": dict(type="str"),
    "zones": dict(type="list", elements="str"),
    "match_on": dict(type="list", elements="str", choices=["name"], default=["name"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
