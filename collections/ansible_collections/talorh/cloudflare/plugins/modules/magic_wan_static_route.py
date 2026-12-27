#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: magic_wan_static_route
short_description: Manage Cloudflare static routes
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Tells Cloudflare which tunnel leads to a network of yours.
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
      - The ID of an existing static route.
      - You only need it to change O(prefix) and O(nexthop), or when more than one object matches O(match_on).
    type: str
  description:
    description:
      - An optional human provided description of the static route.
    type: str
  nexthop:
    description:
      - The address of your router inside the tunnel.
      - Required when the object doesn't exist yet.
    type: str
  prefix:
    description:
      - The network, such as V(10.20.0.0/16).
      - Required when the object doesn't exist yet.
    type: str
  priority:
    description:
      - Which route to prefer. The lowest number wins.
      - Required when the object doesn't exist yet.
    type: int
  scope:
    description:
      - Limits the route to some Cloudflare data centres or regions.
    type: dict
    suboptions:
      colo_names:
        description:
          - List of colo names for the ECMP scope.
        type: list
        elements: str
      colo_regions:
        description:
          - List of colo regions for the ECMP scope.
        type: list
        elements: str
  weight:
    description:
      - How to share traffic between routes with the same priority.
    type: int
  match_on:
    description:
      - The options that identify an existing static route when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - nexthop
      - prefix
    default:
      - prefix
      - nexthop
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
      - Whether the static route should exist.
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
  - name: Cloudflare documentation for static routes
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-wan/configuration/how-to/configure-routes/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Send the Sydney network through its tunnel
  talorh.cloudflare.magic_wan_static_route:
    account_id: Example Bank
    prefix: 10.20.0.0/16
    nexthop: 10.213.0.8
    priority: 100
    description: Sydney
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
        - When the route was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2017-06-14T00:00:00Z'
    description:
      description:
        - An optional human provided description of the static route.
      returned: when Cloudflare returns it
      type: str
      sample: New route for new prefix 203.0.113.1
    id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
      sample: 023e105f4ecef8ad9ca31a8372d0c353
    modified:
      description:
        - The modified.
      returned: when Cloudflare returns it
      type: bool
    modified_on:
      description:
        - When the route was last modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2017-06-14T05:20:00Z'
    modified_route:
      description:
        - The modified route.
      returned: when Cloudflare returns it
      type: dict
      contains:
        created_on:
          description:
            - When the route was created.
          returned: when Cloudflare returns it
          type: str
        description:
          description:
            - An optional human provided description of the static route.
          returned: when Cloudflare returns it
          type: str
        id:
          description:
            - Identifier.
          returned: when Cloudflare returns it
          type: str
        modified_on:
          description:
            - When the route was last modified.
          returned: when Cloudflare returns it
          type: str
        nexthop:
          description:
            - The next-hop IP Address for the static route.
          returned: when Cloudflare returns it
          type: str
        prefix:
          description:
            - IP Prefix in Classless Inter-Domain Routing format.
          returned: when Cloudflare returns it
          type: str
        priority:
          description:
            - Priority of the static route.
          returned: when Cloudflare returns it
          type: int
        scope:
          description:
            - Used only for ECMP routes.
          returned: when Cloudflare returns it
          type: dict
          contains:
            colo_names:
              description:
                - List of colo names for the ECMP scope.
              returned: when Cloudflare returns it
              type: list
              elements: str
            colo_regions:
              description:
                - List of colo regions for the ECMP scope.
              returned: when Cloudflare returns it
              type: list
              elements: str
        weight:
          description:
            - Optional weight of the ECMP scope - if provided.
          returned: when Cloudflare returns it
          type: int
    nexthop:
      description:
        - The address of your router inside the tunnel.
      returned: when Cloudflare returns it
      type: str
      sample: 203.0.113.1
    prefix:
      description:
        - The network, such as V(10.20.0.0/16).
      returned: when Cloudflare returns it
      type: str
      sample: 192.0.2.0/24
    priority:
      description:
        - Which route to prefer. The lowest number wins.
      returned: when Cloudflare returns it
      type: int
    scope:
      description:
        - Limits the route to some Cloudflare data centres or regions.
      returned: when Cloudflare returns it
      type: dict
      contains:
        colo_names:
          description:
            - List of colo names for the ECMP scope.
          returned: when Cloudflare returns it
          type: list
          elements: str
        colo_regions:
          description:
            - List of colo regions for the ECMP scope.
          returned: when Cloudflare returns it
          type: list
          elements: str
    weight:
      description:
        - How to share traffic between routes with the same priority.
      returned: when Cloudflare returns it
      type: int
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.network import MagicResource
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "magic_wan_static_route",
    "fields": {
        "description": {"hidden": True},
        "nexthop": {"hidden": True},
        "prefix": {"hidden": True},
        "priority": {"hidden": True},
        "scope": {"hidden": True, "fields": {"colo_names": {}, "colo_regions": {}}},
        "weight": {"hidden": True},
    },
    "create": ["POST", "/accounts/{account_id}/magic/routes"],
    "read": ["GET", "/accounts/{account_id}/magic/routes/{id}"],
    "update": ["PUT", "/accounts/{account_id}/magic/routes/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/magic/routes/{id}"],
    "list": "/accounts/{account_id}/magic/routes",
    "match": ["prefix", "nexthop"],
    "required": ["nexthop", "prefix", "priority"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "description": dict(type="str"),
    "nexthop": dict(type="str"),
    "prefix": dict(type="str"),
    "priority": dict(type="int"),
    "scope": dict(
        type="dict",
        options={
            "colo_names": dict(type="list", elements="str"),
            "colo_regions": dict(type="list", elements="str"),
        },
    ),
    "weight": dict(type="int"),
    "match_on": dict(type="list", elements="str", choices=["nexthop", "prefix"], default=["prefix", "nexthop"]),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=MagicResource)


if __name__ == "__main__":
    main()
