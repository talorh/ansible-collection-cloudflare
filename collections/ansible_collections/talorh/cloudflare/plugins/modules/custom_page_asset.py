#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: custom_page_asset
short_description: Manage Cloudflare custom error assets
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Stores a page on Cloudflare so custom error rules can serve it when your origin is down.
extends_documentation_fragment:
  - talorh.cloudflare.auth
  - talorh.cloudflare.attributes
options:
  account_id:
    description:
      - The ID or name of the account.
      - Set this for an account, or O(zone_id) instead. Exactly one is required.
    type: str
  zone_id:
    description:
      - The ID or name of the zone.
      - Set this for a zone, or O(account_id) instead. Exactly one is required.
    type: str
  name:
    description:
      - The name of the asset. Rules refer to it by this name.
    type: str
    required: true
  description:
    description:
      - What the asset is for.
      - Required when the object doesn't exist yet.
    type: str
  url:
    description:
      - Where Cloudflare fetches the page from.
      - Required when the object doesn't exist yet.
    type: str
  state:
    description:
      - Whether the custom error asset should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - Cloudflare only fetches the page when the asset is created or changed. Change O(url) or O(description) to
    fetch it again.
  - The API token needs at least one of these permissions, depending on what you manage - C(Account Custom
    Pages Write), C(Custom Pages Write).
  - Available on these zone plans - Pro, Business, Enterprise.
seealso:
  - name: Cloudflare documentation for custom error assets
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/rules/custom-errors/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Store the maintenance page
  talorh.cloudflare.custom_page_asset:
    zone_id: example.com
    name: maintenance
    description: Shown during planned work
    url: https://static.example.com/errors/maintenance.html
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
        - The Account ID to use for this endpoint. Mutually exclusive with the Zone ID.
      returned: when Cloudflare returns it
      type: str
    description:
      description:
        - What the asset is for.
      returned: when Cloudflare returns it
      type: str
      sample: Custom 500 error page
    last_updated:
      description:
        - The last updated.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    name:
      description:
        - The name of the asset. Rules refer to it by this name.
      returned: when Cloudflare returns it
      type: str
      sample: my_custom_error_page
    size_bytes:
      description:
        - The size of the asset content in bytes.
      returned: when Cloudflare returns it
      type: int
      sample: 1024
    url:
      description:
        - Where Cloudflare fetches the page from.
      returned: when Cloudflare returns it
      type: str
      sample: https://example.com/error.html
    zone_id:
      description:
        - The Zone ID to use for this endpoint. Mutually exclusive with the Account ID.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module

DEFINITION = {
    "name": "custom_page_asset",
    "fields": {"description": {}, "url": {}, "name": {}},
    "create": ["POST", "/{scope}/custom_pages/assets"],
    "read": ["GET", "/{scope}/custom_pages/assets/{name}"],
    "update": ["PUT", "/{scope}/custom_pages/assets/{name}"],
    "delete": ["DELETE", "/{scope}/custom_pages/assets/{name}"],
    "required": ["description", "url"],
}

ARGUMENT_SPEC = {
    "account_id": dict(type="str"),
    "zone_id": dict(type="str"),
    "name": dict(type="str", required=True),
    "description": dict(type="str"),
    "url": dict(type="str"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(
        DEFINITION,
        ARGUMENT_SPEC,
        mutually_exclusive=[("account_id", "zone_id")],
        required_one_of=[("account_id", "zone_id")],
    )


if __name__ == "__main__":
    main()
