#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: list
short_description: Manage Cloudflare custom lists
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates lists of IP addresses, hostnames, ASNs or redirects that rules can refer to by name.
  - When you set O(items) they replace everything in the list.
  - Use M(talorh.cloudflare.list_item) to add single items to a list that others also change.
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
      - The ID of an existing custom list.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  description:
    description:
      - What the list is for.
    type: str
  items:
    description:
      - Every item in the list. Leave it out to leave the items alone, or use an empty list to remove them
        all.
    type: list
    elements: dict
    suboptions:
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
              - Only applies to wildcard hostnames (e.g., *.example.com). When true (default), only subdomains
                are blocked. When false, both the root domain and subdomains are blocked.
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
            type: bool
          preserve_path_suffix:
            description:
              - The preserve path suffix.
            type: bool
          preserve_query_string:
            description:
              - The preserve query string.
            type: bool
          source_url:
            description:
              - The source URL.
            type: str
            required: true
          status_code:
            description:
              - The status code.
            type: int
            choices:
              - 301
              - 302
              - 307
              - 308
          subpath_matching:
            description:
              - The subpath matching.
            type: bool
          target_url:
            description:
              - The target URL.
            type: str
            required: true
  kind:
    description:
      - What the list holds.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - ip
      - redirect
      - hostname
      - asn
  name:
    description:
      - The name of the list. Rules refer to it as V($name).
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  match_on:
    description:
      - The options that identify an existing custom list when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - kind
      - name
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
      - Whether the custom list should exist.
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
  - name: Cloudflare documentation for custom lists
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/waf/tools/lists/custom-lists/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Keep a list of office addresses
  talorh.cloudflare.list:
    account_id: Example Bank
    name: offices
    kind: ip
    description: Office internet addresses
    items:
      - ip: 192.0.2.0/24
        comment: Sydney
      - ip: 198.51.100.0/24
        comment: Melbourne
    state: present
- name: Keep a list of redirects
  talorh.cloudflare.list:
    account_id: Example Bank
    name: campaign_redirects
    kind: redirect
    items:
      - redirect:
          source_url: example.com/summer
          target_url: https://www.example.com/campaigns/summer
          status_code: 302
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
        - The Account ID for this resource.
      returned: when Cloudflare returns it
      type: str
    created_on:
      description:
        - The RFC 3339 timestamp of when the list was created.
      returned: when Cloudflare returns it
      type: str
    description:
      description:
        - What the list is for.
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - The unique ID of the list.
      returned: when Cloudflare returns it
      type: str
    items:
      description:
        - Every item in the list. Leave it out to leave the items alone, or use an empty list to remove them
          all.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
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
        hostname:
          description:
            - A hostname.
          returned: when Cloudflare returns it
          type: dict
          contains:
            exclude_exact_hostname:
              description:
                - Only applies to wildcard hostnames (e.g., *.example.com). When true (default), only
                  subdomains are blocked. When false, both the root domain and subdomains are blocked.
              returned: when Cloudflare returns it
              type: bool
            url_hostname:
              description:
                - The URL hostname.
              returned: when Cloudflare returns it
              type: str
        ip:
          description:
            - An IPv4 or IPv6 address, or a CIDR range.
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
    kind:
      description:
        - What the list holds.
      returned: when Cloudflare returns it
      type: str
    modified_on:
      description:
        - The RFC 3339 timestamp of when the list was last modified.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name of the list. Rules refer to it as V($name).
      returned: when Cloudflare returns it
      type: str
    num_items:
      description:
        - The number of items in the list.
      returned: when Cloudflare returns it
      type: float
    num_referencing_filters:
      description:
        - The number of L(filters, https://developers.cloudflare.com/api/resources/filters/) referencing the
          list.
      returned: when Cloudflare returns it
      type: float
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.lists import List
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "list",
    "fields": {
        "description": {},
        "items": {
            "unordered": True,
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
        },
        "kind": {"nocase": True},
        "name": {},
    },
    "create": ["POST", "/accounts/{account_id}/rules/lists"],
    "read": ["GET", "/accounts/{account_id}/rules/lists/{id}"],
    "update": ["PUT", "/accounts/{account_id}/rules/lists/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/rules/lists/{id}"],
    "list": "/accounts/{account_id}/rules/lists",
    "match": ["name"],
    "required": ["kind", "name"],
    "immutable": ["kind", "name"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "description": dict(type="str"),
    "items": dict(
        type="list",
        elements="dict",
        options={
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
        },
    ),
    "kind": dict(type="str", choices=["ip", "redirect", "hostname", "asn"]),
    "name": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["kind", "name"], default=["name"]),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=List)


if __name__ == "__main__":
    main()
