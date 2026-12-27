#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_gateway_pacfile
short_description: Manage Cloudflare Gateway PAC files
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Hosts PAC files, which tell browsers when to use a Gateway proxy endpoint.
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
      - The ID of an existing PAC file.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  contents:
    description:
      - The JavaScript of the PAC file.
      - Required when the object doesn't exist yet.
    type: str
  description:
    description:
      - Detailed description of the PAC file.
    type: str
  name:
    description:
      - The name of the file.
      - Required when the object doesn't exist yet.
    type: str
  slug:
    description:
      - The name of the file in its address.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  match_on:
    description:
      - The options that identify an existing PAC file when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - contents
      - name
      - slug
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
      - Whether the PAC file should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Zero Trust Write) permission.
seealso:
  - name: Cloudflare documentation for Gateway PAC files
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/networks/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Send web traffic to the proxy endpoint
  talorh.cloudflare.zero_trust_gateway_pacfile:
    account_id: Example Bank
    name: Office browsers
    slug: office
    contents: '{{ lookup(''ansible.builtin.file'', ''files/office.pac'') }}'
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
        - Specify the Cloudflare account identifier.
      returned: when Cloudflare returns it
      type: str
    contents:
      description:
        - The JavaScript of the PAC file.
      returned: when Cloudflare returns it
      type: str
      sample: function FindProxyForURL(url, host) { return "DIRECT"; }
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    description:
      description:
        - Detailed description of the PAC file.
      returned: when Cloudflare returns it
      type: str
      sample: PAC file for Devops team
    id:
      description:
        - The ID.
      returned: when Cloudflare returns it
      type: str
      sample: ed35569b41ce4d1facfe683550f54086
    name:
      description:
        - The name of the file.
      returned: when Cloudflare returns it
      type: str
      sample: Devops team
    slug:
      description:
        - The name of the file in its address.
      returned: when Cloudflare returns it
      type: str
      sample: pac_devops
    updated_at:
      description:
        - The updated at.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    url:
      description:
        - Unique URL to download the PAC file.
      returned: when Cloudflare returns it
      type: str
      sample: https://pac.cloudflare-gateway.com/699d98642c564d2e855e9661899b7252/pac_devops
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_gateway_pacfile",
    "fields": {"contents": {}, "description": {}, "name": {}, "slug": {}},
    "create": ["POST", "/accounts/{account_id}/gateway/pacfiles"],
    "read": ["GET", "/accounts/{account_id}/gateway/pacfiles/{id}"],
    "update": ["PUT", "/accounts/{account_id}/gateway/pacfiles/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/gateway/pacfiles/{id}"],
    "list": "/accounts/{account_id}/gateway/pacfiles",
    "match": ["name"],
    "required": ["contents", "name"],
    "immutable": ["slug"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "contents": dict(type="str"),
    "description": dict(type="str"),
    "name": dict(type="str"),
    "slug": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["contents", "name", "slug"], default=["name"]),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
