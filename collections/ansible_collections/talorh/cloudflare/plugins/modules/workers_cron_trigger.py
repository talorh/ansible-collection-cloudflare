#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: workers_cron_trigger
short_description: Manage Cloudflare Workers cron triggers
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Runs a Worker on a schedule.
  - This is the complete list of schedules.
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
  script_name:
    description:
      - The name of the Worker.
    type: str
    required: true
  schedules:
    description:
      - Every schedule. A schedule that isn't in the list is removed.
      - Required when the object doesn't exist yet.
    type: list
    elements: dict
    suboptions:
      cron:
        description:
          - A cron expression in UTC, such as V(0 3 * * *).
        type: str
        required: true
  state:
    description:
      - Whether the list of cron triggers should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Workers Scripts Write) permission.
seealso:
  - name: Cloudflare documentation for Workers cron triggers
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/workers/configuration/cron-triggers/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Run the clean-up every night at 03:00 UTC
  talorh.cloudflare.workers_cron_trigger:
    account_id: Example Bank
    script_name: orders-cleanup
    schedules:
      - cron: 0 3 * * *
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
    schedules:
      description:
        - Every schedule. A schedule that isn't in the list is removed.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        created_on:
          description:
            - The created on.
          returned: when Cloudflare returns it
          type: str
        cron:
          description:
            - A cron expression in UTC, such as V(0 3 * * *).
          returned: when Cloudflare returns it
          type: str
        modified_on:
          description:
            - The modified on.
          returned: when Cloudflare returns it
          type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "workers_cron_trigger",
    "fields": {"schedules": {"unordered": True, "fields": {"cron": {}}}},
    "create": ["PUT", "/accounts/{account_id}/workers/scripts/{script_name}/schedules"],
    "read": ["GET", "/accounts/{account_id}/workers/scripts/{script_name}/schedules"],
    "update": ["PUT", "/accounts/{account_id}/workers/scripts/{script_name}/schedules"],
    "delete": ["PUT", "/accounts/{account_id}/workers/scripts/{script_name}/schedules", []],
    "required": ["schedules"],
    "gone": {"schedules": [[]]},
    "whole": "schedules",
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "script_name": dict(type="str", required=True),
    "schedules": dict(
        type="list",
        elements="dict",
        options={
            "cron": dict(type="str", required=True),
        },
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
