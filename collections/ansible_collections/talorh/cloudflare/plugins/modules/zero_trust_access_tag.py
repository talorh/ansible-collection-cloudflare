#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_access_tag
short_description: Manage Cloudflare Access tags
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates tags that group applications in the App Launcher.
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
  name:
    description:
      - The name of the tag.
    type: str
    required: true
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
  state:
    description:
      - Whether the tag should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - 'The API token needs the C(Access: Tags Write) permission.'
seealso:
  - name: Cloudflare documentation for Access tags
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/access-controls/applications/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Create a tag for finance applications
  talorh.cloudflare.zero_trust_access_tag:
    account_id: Example Bank
    name: finance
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
    name:
      description:
        - The name of the tag.
      returned: when Cloudflare returns it
      type: str
      sample: engineers
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_access_tag",
    "fields": {"name": {}},
    "create": ["POST", "/accounts/{account_id}/access/tags"],
    "read": ["GET", "/accounts/{account_id}/access/tags/{name}"],
    "delete": ["DELETE", "/accounts/{account_id}/access/tags/{name}"],
    "id": "name",
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "name": dict(type="str", required=True),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
