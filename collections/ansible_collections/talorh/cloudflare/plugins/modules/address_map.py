#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: address_map
short_description: Manage Cloudflare address maps
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Chooses which addresses Cloudflare uses for your zones, for bring your own IP and static IP customers.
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
      - The ID of an existing address map.
      - You only need it to change O(description), or when more than one object matches O(match_on).
    type: str
  default_sni:
    description:
      - The hostname whose certificate Cloudflare serves when a client doesn't send one.
    type: str
  description:
    description:
      - A name for the map. The module uses it to find the map again.
    type: str
  enabled:
    description:
      - Whether the Address Map is enabled or not. Cloudflare's DNS will not respond with IP addresses on an
        Address Map until the map is enabled.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  ips:
    description:
      - The addresses to use. Give at least one of each version you want zones to answer with.
    type: list
    elements: str
  memberships:
    description:
      - The zones or accounts that use the addresses.
    type: list
    elements: dict
    suboptions:
      identifier:
        description:
          - The ID of the zone or account.
        type: str
      kind:
        description:
          - Whether the ID is for a zone or an account.
        type: str
        choices:
          - zone
          - account
  match_on:
    description:
      - The options that identify an existing address map when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - default_sni
      - description
    default:
      - description
  update_secrets:
    description:
      - When to send values that Cloudflare doesn't show again, such as passwords and keys.
      - With V(on_create) they are sent when the object is created, and may be sent along with other changes.
      - With V(always) they are sent on every run, which always reports a change.
    type: str
    choices:
      - on_create
      - always
    default: on_create
  state:
    description:
      - Whether the address map should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Address Maps Write) permission.
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for address maps
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/byoip/address-maps/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Use our own addresses for the main website
  talorh.cloudflare.address_map:
    account_id: Example Bank
    description: Main website
    enabled: true
    ips:
      - 192.0.2.1
      - 2001:db8::1
    memberships:
      - kind: zone
        identifier: 023e105f4ecef8ad9ca31a8372d0c353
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
    can_delete:
      description:
        - If set to false, then the Address Map cannot be deleted via API. This is true for Cloudflare-managed
          maps.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    can_modify_ips:
      description:
        - If set to false, then the IPs on the Address Map cannot be modified via the API. This is true for
          Cloudflare-managed maps.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    default_sni:
      description:
        - The hostname whose certificate Cloudflare serves when a client doesn't send one.
      returned: when Cloudflare returns it
      type: str
      sample: '*.example.com'
    description:
      description:
        - A name for the map. The module uses it to find the map again.
      returned: when Cloudflare returns it
      type: str
      sample: My Ecommerce zones
    enabled:
      description:
        - Whether the Address Map is enabled or not. Cloudflare's DNS will not respond with IP addresses on an
          Address Map until the map is enabled.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    id:
      description:
        - Identifier of an Address Map.
      returned: when Cloudflare returns it
      type: str
      sample: 055817b111884e0227e1be16a0be6ee0
    ips:
      description:
        - The addresses to use. Give at least one of each version you want zones to answer with.
      returned: when Cloudflare returns it
      type: list
      elements: str
    memberships:
      description:
        - The zones or accounts that use the addresses.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        identifier:
          description:
            - The ID of the zone or account.
          returned: when Cloudflare returns it
          type: str
        kind:
          description:
            - Whether the ID is for a zone or an account.
          returned: when Cloudflare returns it
          type: str
    modified_at:
      description:
        - The modified at.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.network import AddressMap
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "address_map",
    "fields": {
        "default_sni": {},
        "description": {},
        "enabled": {},
        "ips": {"unordered": True, "hidden": True},
        "memberships": {"unordered": True, "fields": {"identifier": {}, "kind": {"nocase": True}}},
    },
    "create": ["POST", "/accounts/{account_id}/addressing/address_maps"],
    "read": ["GET", "/accounts/{account_id}/addressing/address_maps/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/addressing/address_maps/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/addressing/address_maps/{id}"],
    "list": "/accounts/{account_id}/addressing/address_maps",
    "match": ["description"],
    "defaults": {"enabled": False},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "default_sni": dict(type="str"),
    "description": dict(type="str"),
    "enabled": dict(type="bool"),
    "ips": dict(type="list", elements="str"),
    "memberships": dict(
        type="list",
        elements="dict",
        options={
            "identifier": dict(type="str"),
            "kind": dict(type="str", choices=["zone", "account"]),
        },
    ),
    "match_on": dict(type="list", elements="str", choices=["default_sni", "description"], default=["description"]),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=AddressMap)


if __name__ == "__main__":
    main()
