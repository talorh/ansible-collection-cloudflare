#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: workers_for_platforms_dispatch_namespace
short_description: Manage Cloudflare Workers for Platforms namespaces
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates namespaces that hold the Workers of your own customers.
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
      - The name of the namespace.
      - Required when the object doesn't exist yet.
    type: str
    required: true
  trusted_workers:
    description:
      - Whether the Workers in the namespace can share a cache and see request details they normally can't.
    type: bool
  state:
    description:
      - Whether the dispatch namespace should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Workers Scripts Write) permission.
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for Workers for Platforms namespaces
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-for-platforms/workers-for-platforms/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Create a namespace for customer Workers
  talorh.cloudflare.workers_for_platforms_dispatch_namespace:
    account_id: Example Bank
    name: customers-production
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
    created_by:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
      sample: 023e105f4ecef8ad9ca31a8372d0c353
    created_on:
      description:
        - When the script was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2017-01-01T00:00:00Z'
    modified_by:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
      sample: 023e105f4ecef8ad9ca31a8372d0c353
    modified_on:
      description:
        - When the script was last modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2017-01-01T00:00:00Z'
    name:
      description:
        - The name of the namespace.
      returned: when Cloudflare returns it
      type: str
    namespace_id:
      description:
        - API Resource UUID tag.
      returned: when Cloudflare returns it
      type: str
      sample: f174e90a-fafe-4643-bbbc-4a0ed4fc8415
    namespace_name:
      description:
        - Name of the Workers for Platforms dispatch namespace.
      returned: when Cloudflare returns it
      type: str
      sample: my-dispatch-namespace
    script_count:
      description:
        - The current number of scripts in this Dispatch Namespace.
      returned: when Cloudflare returns it
      type: int
      sample: 800
    trusted_workers:
      description:
        - Whether the Workers in the namespace can share a cache and see request details they normally can't.
      returned: when Cloudflare returns it
      type: bool
      sample: false
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.workers import DispatchNamespace
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "workers_for_platforms_dispatch_namespace",
    "fields": {"trusted_workers": {}, "name": {"hidden": True}},
    "create": ["POST", "/accounts/{account_id}/workers/dispatch/namespaces"],
    "read": ["GET", "/accounts/{account_id}/workers/dispatch/namespaces/{name}"],
    "update": ["PATCH", "/accounts/{account_id}/workers/dispatch/namespaces/{name}"],
    "delete": ["DELETE", "/accounts/{account_id}/workers/dispatch/namespaces/{name}"],
    "list": "/accounts/{account_id}/workers/dispatch/namespaces",
    "id": "namespace_id",
    "required": ["name"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "name": dict(type="str", required=True),
    "trusted_workers": dict(type="bool"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=DispatchNamespace)


if __name__ == "__main__":
    main()
