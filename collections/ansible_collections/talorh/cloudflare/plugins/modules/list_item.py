#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: list_item
short_description: Manage Cloudflare custom list items
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Adds, changes or removes one item in a custom list and leaves the others alone.
  - Set exactly one of O(ip), O(asn), O(hostname) and O(redirect).
  - To load many items at once use M(talorh.cloudflare.list), which is much faster.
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
      - The ID of an existing list item.
      - The module ignores it, and finds the item by its value.
    type: str
  list_id:
    description:
      - The ID or name of the list.
    type: str
    required: true
  asn:
    description:
      - An autonomous system number.
    type: int
  comment:
    description:
      - A note about the item.
    type: str
  hostname:
    description:
      - A hostname.
    type: dict
    suboptions:
      exclude_exact_hostname:
        description:
          - Only applies to wildcard hostnames (e.g., *.example.com). When true (default), the rule blocks
            only subdomains. When false, the rule blocks both the root domain and subdomains.
        type: bool
      url_hostname:
        description:
          - The URL hostname.
        type: str
        required: true
  ip:
    description:
      - An IPv4 or IPv6 address, or a CIDR range.
    type: str
  redirect:
    description:
      - A redirect from one URL to another.
    type: dict
    suboptions:
      include_subdomains:
        description:
          - The include subdomains.
          - Cloudflare uses V(false) if you never set it.
        type: bool
      preserve_path_suffix:
        description:
          - The preserve path suffix.
          - Cloudflare uses V(false) if you never set it.
        type: bool
      preserve_query_string:
        description:
          - The preserve query string.
          - Cloudflare uses V(false) if you never set it.
        type: bool
      source_url:
        description:
          - The source URL.
        type: str
        required: true
      status_code:
        description:
          - The status code.
          - Cloudflare uses V(301) if you never set it.
        type: int
        choices:
          - 301
          - 302
          - 307
          - 308
      subpath_matching:
        description:
          - The subpath matching.
          - Cloudflare uses V(false) if you never set it.
        type: bool
      target_url:
        description:
          - The target URL.
        type: str
        required: true
  state:
    description:
      - Whether the list item should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Account Filter Lists Edit) permission.
seealso:
  - name: Cloudflare documentation for custom list items
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/waf/tools/lists/custom-lists/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Block an address during an incident
  talorh.cloudflare.list_item:
    account_id: Example Bank
    list_id: 2c0fc9fa937b11eaa1b71c4d701ab86e
    ip: 203.0.113.7
    comment: INC-1042
    state: present
- name: Unblock it again
  talorh.cloudflare.list_item:
    account_id: Example Bank
    list_id: 2c0fc9fa937b11eaa1b71c4d701ab86e
    ip: 203.0.113.7
    state: absent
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
        - The Account ID for this resource.
      returned: when Cloudflare returns it
      type: str
    asn:
      description:
        - An autonomous system number.
      returned: when Cloudflare returns it
      type: int
    comment:
      description:
        - A note about the item.
      returned: when Cloudflare returns it
      type: str
    created_on:
      description:
        - The RFC 3339 timestamp of when the item was created.
      returned: when Cloudflare returns it
      type: str
    hostname:
      description:
        - A hostname.
      returned: when Cloudflare returns it
      type: dict
      contains:
        exclude_exact_hostname:
          description:
            - Only applies to wildcard hostnames (e.g., *.example.com). When true (default), the rule blocks
              only subdomains. When false, the rule blocks both the root domain and subdomains.
          returned: when Cloudflare returns it
          type: bool
        url_hostname:
          description:
            - The URL hostname.
          returned: when Cloudflare returns it
          type: str
    id:
      description:
        - The unique ID of the item in the List.
      returned: when Cloudflare returns it
      type: str
    ip:
      description:
        - An IPv4 or IPv6 address, or a CIDR range.
      returned: when Cloudflare returns it
      type: str
    modified_on:
      description:
        - The RFC 3339 timestamp of when the item was last modified.
      returned: when Cloudflare returns it
      type: str
    operation_id:
      description:
        - The unique operation ID of the asynchronous action.
      returned: when Cloudflare returns it
      type: str
    redirect:
      description:
        - A redirect from one URL to another.
      returned: when Cloudflare returns it
      type: dict
      contains:
        include_subdomains:
          description:
            - The include subdomains.
          returned: when Cloudflare returns it
          type: bool
        preserve_path_suffix:
          description:
            - The preserve path suffix.
          returned: when Cloudflare returns it
          type: bool
        preserve_query_string:
          description:
            - The preserve query string.
          returned: when Cloudflare returns it
          type: bool
        source_url:
          description:
            - The source URL.
          returned: when Cloudflare returns it
          type: str
        status_code:
          description:
            - The status code.
          returned: when Cloudflare returns it
          type: int
        subpath_matching:
          description:
            - The subpath matching.
          returned: when Cloudflare returns it
          type: bool
        target_url:
          description:
            - The target URL.
          returned: when Cloudflare returns it
          type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.lists import ListItem
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "list_item",
    "fields": {
        "asn": {},
        "comment": {},
        "hostname": {"fields": {"exclude_exact_hostname": {}, "url_hostname": {}}},
        "ip": {},
        "redirect": {
            "fields": {
                "include_subdomains": {},
                "preserve_path_suffix": {},
                "preserve_query_string": {},
                "source_url": {},
                "status_code": {},
                "subpath_matching": {},
                "target_url": {},
            }
        },
    },
    "create": ["POST", "/accounts/{account_id}/rules/lists/{list_id}/items"],
    "read": ["GET", "/accounts/{account_id}/rules/lists/{list_id}/items/{id}"],
    "update": ["POST", "/accounts/{account_id}/rules/lists/{list_id}/items"],
    "delete": ["DELETE", "/accounts/{account_id}/rules/lists/{list_id}/items"],
    "list": "/accounts/{account_id}/rules/lists/{list_id}/items",
    "id": "item_id",
    "match": ["ip"],
    "path_refs": {"list_id": "list"},
    "targets": {
        "list": {"label": "custom list", "list": "/accounts/{account_id}/rules/lists", "name": "name", "id": "id"}
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "list_id": dict(type="str", required=True),
    "asn": dict(type="int"),
    "comment": dict(type="str"),
    "hostname": dict(
        type="dict",
        options={
            "exclude_exact_hostname": dict(type="bool"),
            "url_hostname": dict(type="str", required=True),
        },
    ),
    "ip": dict(type="str"),
    "redirect": dict(
        type="dict",
        options={
            "include_subdomains": dict(type="bool"),
            "preserve_path_suffix": dict(type="bool"),
            "preserve_query_string": dict(type="bool"),
            "source_url": dict(type="str", required=True),
            "status_code": dict(type="int", choices=[301, 302, 307, 308]),
            "subpath_matching": dict(type="bool"),
            "target_url": dict(type="str", required=True),
        },
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=ListItem)


if __name__ == "__main__":
    main()
