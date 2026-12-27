#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: dls_prefix_binding
short_description: Manage Cloudflare Regional Services prefix bindings
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Makes sure that traffic to a range of your own addresses is only decrypted in one region.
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
      - The ID of an existing prefix binding.
      - You only need it to change O(cidr), or when more than one object matches O(match_on).
    type: str
  cidr:
    description:
      - The addresses, which must be inside the prefix.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  prefix_id:
    description:
      - The ID of the prefix.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  region_key:
    description:
      - The region, such as V(eu) or V(au).
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing prefix binding when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - cidr
      - prefix_id
      - region_key
    default:
      - cidr
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
  state:
    description:
      - Whether the prefix binding should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - 'The API token needs the C(DLS: Write) permission.'
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for Regional Services prefix bindings
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/data-localization/regional-services/ip-bindings/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Only decrypt payment traffic in the European Union
  talorh.cloudflare.dls_prefix_binding:
    account_id: Example Bank
    cidr: 192.0.2.0/27
    prefix_id: 2af39739cc4e3b5910c918468bb89828
    region_key: eu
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
        - Identifier of a Cloudflare account.
      returned: when Cloudflare returns it
      type: str
    cidr:
      description:
        - The addresses, which must be inside the prefix.
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - The ID of the binding.
      returned: when Cloudflare returns it
      type: str
    prefix_id:
      description:
        - The ID of the prefix.
      returned: when Cloudflare returns it
      type: str
    region_key:
      description:
        - The region, such as V(eu) or V(au).
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "dls_prefix_binding",
    "fields": {"cidr": {}, "prefix_id": {}, "region_key": {}},
    "create": ["POST", "/accounts/{account_id}/dls/regional_services/prefix_bindings"],
    "read": ["GET", "/accounts/{account_id}/dls/regional_services/prefix_bindings/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/dls/regional_services/prefix_bindings/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/dls/regional_services/prefix_bindings/{id}"],
    "list": "/accounts/{account_id}/dls/regional_services/prefix_bindings",
    "match": ["cidr"],
    "required": ["cidr", "prefix_id", "region_key"],
    "immutable": ["cidr", "prefix_id"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "cidr": dict(type="str"),
    "prefix_id": dict(type="str"),
    "region_key": dict(type="str", no_log=False),
    "match_on": dict(type="list", elements="str", choices=["cidr", "prefix_id", "region_key"], default=["cidr"]),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
