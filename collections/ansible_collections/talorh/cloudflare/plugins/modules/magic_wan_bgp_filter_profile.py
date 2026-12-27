#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: magic_wan_bgp_filter_profile
short_description: Manage Cloudflare BGP filter profiles
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Chooses which routes a tunnel accepts or announces over BGP.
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
      - The ID of an existing BGP filter profile.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  description:
    description:
      - Description of the filter profile.
    type: str
  match_action:
    description:
      - Action to take when a route matches one of the targets in this profile.
      - Required when the object doesn't exist yet.
    type: str
    choices:
      - allow
      - deny
  name:
    description:
      - Friendly name for the filter profile.
      - Required when the object doesn't exist yet.
    type: str
  targets:
    description:
      - 'List of CIDR prefixes. Each entry may carry an optional suffix that specifies which prefix lengths to
        match relative to the prefix length N: ''{X,Y}'' matches prefix lengths in the inclusive range [X, Y]
        where N <= X <= Y <= max (max is 32 for IPv4, 128 for IPv6), ''{X}'' matches exactly length X
        (equivalent to {X,X}), ''+'' is shorthand for {N, max} (the prefix and all more-specific subnets,
        including at length N itself; valid even when N is the maximum length). Omit the suffix to match the
        prefix exactly at length N.'
      - Required when the object doesn't exist yet.
    type: list
    elements: str
  match_on:
    description:
      - The options that identify an existing BGP filter profile when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - match_action
      - name
    default:
      - name
  state:
    description:
      - Whether the BGP filter profile should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs at least one of these permissions, depending on what you manage - C(Magic Transit
    Write), C(Magic WAN Write).
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for BGP filter profiles
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-wan/configuration/how-to/configure-routes/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Only accept the Sydney networks
  talorh.cloudflare.magic_wan_bgp_filter_profile:
    account_id: Example Bank
    name: sydney-networks
    match_action: allow
    targets:
      - 10.20.0.0/16
      - 10.21.0.0/16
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
        - Description of the filter profile.
      returned: when Cloudflare returns it
      type: str
      sample: Allowed corporate subnets from on-premises
    id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
      sample: c4a7362d577a6c3019a474fd6f485821
    match_action:
      description:
        - Action to take when a route matches one of the targets in this profile.
      returned: when Cloudflare returns it
      type: str
      sample: allow
    modified_on:
      description:
        - The modified on.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - Friendly name for the filter profile.
      returned: when Cloudflare returns it
      type: str
      sample: Allowed On-Prem Imports
    targets:
      description:
        - 'List of CIDR prefixes. Each entry may carry an optional suffix that specifies which prefix lengths
          to match relative to the prefix length N: ''{X,Y}'' matches prefix lengths in the inclusive range
          [X, Y] where N <= X <= Y <= max (max is 32 for IPv4, 128 for IPv6), ''{X}'' matches exactly length X
          (equivalent to {X,X}), ''+'' is shorthand for {N, max} (the prefix and all more-specific subnets,
          including at length N itself; valid even when N is the maximum length). Omit the suffix to match the
          prefix exactly at length N.'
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
    "name": "magic_wan_bgp_filter_profile",
    "fields": {"description": {}, "match_action": {"nocase": True}, "name": {}, "targets": {"unordered": True}},
    "create": ["POST", "/accounts/{account_id}/magic/bgp/filter_profiles"],
    "read": ["GET", "/accounts/{account_id}/magic/bgp/filter_profiles/{id}"],
    "update": ["PUT", "/accounts/{account_id}/magic/bgp/filter_profiles/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/magic/bgp/filter_profiles/{id}"],
    "list": "/accounts/{account_id}/magic/bgp/filter_profiles",
    "match": ["name"],
    "required": ["match_action", "name", "targets"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "description": dict(type="str"),
    "match_action": dict(type="str", choices=["allow", "deny"]),
    "name": dict(type="str"),
    "targets": dict(type="list", elements="str"),
    "match_on": dict(type="list", elements="str", choices=["match_action", "name"], default=["name"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
