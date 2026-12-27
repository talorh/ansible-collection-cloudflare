#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: load_balancer_monitor_group
short_description: Manage Cloudflare load balancing monitor groups
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Combines several monitors, so a pool is only healthy when all the important checks pass.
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
      - The ID of an existing monitor group.
      - You only need it to change O(description), or when more than one object matches O(match_on).
    type: str
  description:
    description:
      - A name for the group. The module uses it to find the group again.
      - Required when the object doesn't exist yet.
    type: str
  members:
    description:
      - The monitors in the group.
      - Required when the object doesn't exist yet.
    type: list
    elements: dict
    suboptions:
      enabled:
        description:
          - Whether this monitor is enabled in the group.
        type: bool
        required: true
      monitor_id:
        description:
          - The ID or name of the monitor.
        type: str
        required: true
      monitoring_only:
        description:
          - Whether this monitor is used for monitoring only (does not affect pool health).
        type: bool
        required: true
      must_be_healthy:
        description:
          - Whether this monitor must be healthy for the pool to be considered healthy.
        type: bool
        required: true
  match_on:
    description:
      - The options that identify an existing monitor group when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - description
    default:
      - description
  state:
    description:
      - Whether the monitor group should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - 'The API token needs the C(Load Balancing: Monitors and Pools Write) permission.'
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for load balancing monitor groups
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/load-balancing/monitors/monitor-groups/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Check the website and its login service together
  talorh.cloudflare.load_balancer_monitor_group:
    account_id: Example Bank
    description: Website and login
    members:
      - monitor_id: f1aba936b94213e5b8dca0c0dbf1f9cc
        enabled: true
        monitoring_only: false
        must_be_healthy: true
      - monitor_id: 0123456789abcdef0123456789abcdef
        enabled: true
        monitoring_only: true
        must_be_healthy: false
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
        - The timestamp of when the monitor group was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    description:
      description:
        - A name for the group. The module uses it to find the group again.
      returned: when Cloudflare returns it
      type: str
      sample: Primary datacenter monitors
    id:
      description:
        - The ID of the Monitor Group to use for checking the health of origins within this pool.
      returned: when Cloudflare returns it
      type: str
    members:
      description:
        - The monitors in the group.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        created_at:
          description:
            - The timestamp of when the monitor was added to the group.
          returned: when Cloudflare returns it
          type: str
        enabled:
          description:
            - Whether this monitor is enabled in the group.
          returned: when Cloudflare returns it
          type: bool
        monitor_id:
          description:
            - The ID of the monitor.
          returned: when Cloudflare returns it
          type: str
        monitoring_only:
          description:
            - Whether this monitor is used for monitoring only (does not affect pool health).
          returned: when Cloudflare returns it
          type: bool
        must_be_healthy:
          description:
            - Whether this monitor must be healthy for the pool to be considered healthy.
          returned: when Cloudflare returns it
          type: bool
        updated_at:
          description:
            - The timestamp of when the monitor group member was last updated.
          returned: when Cloudflare returns it
          type: str
    modified_on:
      description:
        - The timestamp of when the monitor group was last updated.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "load_balancer_monitor_group",
    "fields": {
        "description": {},
        "members": {
            "unordered": True,
            "fields": {"enabled": {}, "monitor_id": {"ref": "monitor"}, "monitoring_only": {}, "must_be_healthy": {}},
        },
    },
    "create": ["POST", "/accounts/{account_id}/load_balancers/monitor_groups"],
    "read": ["GET", "/accounts/{account_id}/load_balancers/monitor_groups/{id}"],
    "update": ["PUT", "/accounts/{account_id}/load_balancers/monitor_groups/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/load_balancers/monitor_groups/{id}"],
    "list": "/accounts/{account_id}/load_balancers/monitor_groups",
    "match": ["description"],
    "required": ["description", "members"],
    "targets": {
        "monitor": {
            "label": "load balancing monitor",
            "list": "/accounts/{account_id}/load_balancers/monitors",
            "name": "description",
            "id": "id",
        }
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "description": dict(type="str"),
    "members": dict(
        type="list",
        elements="dict",
        options={
            "enabled": dict(type="bool", required=True),
            "monitor_id": dict(type="str", required=True),
            "monitoring_only": dict(type="bool", required=True),
            "must_be_healthy": dict(type="bool", required=True),
        },
    ),
    "match_on": dict(type="list", elements="str", choices=["description"], default=["description"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
