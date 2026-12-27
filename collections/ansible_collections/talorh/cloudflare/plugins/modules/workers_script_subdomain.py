#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: workers_script_subdomain
short_description: Manage Cloudflare the workers.dev address of a Worker
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Turns a Worker's `workers.dev` address and preview addresses on or off.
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
  enabled:
    description:
      - Whether the Worker should be available on the workers.dev subdomain.
      - Required when the object doesn't exist yet.
    type: bool
  previews_enabled:
    description:
      - Whether the Worker's Preview URLs should be available on the workers.dev subdomain.
    type: bool
  state:
    description:
      - Whether the workers.dev setting should exist.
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
  - name: Cloudflare documentation for the workers.dev address of a Worker
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/workers/configuration/routing/workers-dev/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Only serve the Worker from our own hostnames
  talorh.cloudflare.workers_script_subdomain:
    account_id: Example Bank
    script_name: orders-api
    enabled: false
    previews_enabled: false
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
    enabled:
      description:
        - Whether the Worker should be available on the workers.dev subdomain.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    previews_enabled:
      description:
        - Whether the Worker's Preview URLs should be available on the workers.dev subdomain.
      returned: when Cloudflare returns it
      type: bool
      sample: false
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "workers_script_subdomain",
    "fields": {"enabled": {}, "previews_enabled": {}},
    "create": ["POST", "/accounts/{account_id}/workers/scripts/{script_name}/subdomain"],
    "read": ["GET", "/accounts/{account_id}/workers/scripts/{script_name}/subdomain"],
    "update": ["POST", "/accounts/{account_id}/workers/scripts/{script_name}/subdomain"],
    "delete": ["DELETE", "/accounts/{account_id}/workers/scripts/{script_name}/subdomain"],
    "required": ["enabled"],
    "gone": {"enabled": [False]},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "script_name": dict(type="str", required=True),
    "enabled": dict(type="bool"),
    "previews_enabled": dict(type="bool"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
