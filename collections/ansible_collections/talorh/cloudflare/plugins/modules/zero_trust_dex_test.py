#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_dex_test
short_description: Manage Cloudflare Digital Experience Monitoring tests
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Tests from your devices whether an application can be reached, and how quickly.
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
      - The ID of an existing DEX test.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  data:
    description:
      - The configuration object which contains the details for the WARP client to conduct the test.
      - Required when the object doesn't exist yet.
    type: dict
    suboptions:
      host:
        description:
          - The address to test, such as V(https://intranet.example.com).
        type: str
      kind:
        description:
          - The kind of test, which is V(http) or V(traceroute).
        type: str
      method:
        description:
          - The HTTP method, which is V(GET).
        type: str
  description:
    description:
      - Additional details about the test.
    type: str
  enabled:
    description:
      - Determines whether or not the test is active.
      - Required when the object doesn't exist yet.
    type: bool
  interval:
    description:
      - How often to run the test, such as V(30m).
      - Required when the object doesn't exist yet.
    type: str
  name:
    description:
      - The name of the test.
      - Required when the object doesn't exist yet.
    type: str
  target_policies:
    description:
      - DEX rules targeted by this test.
    type: list
    elements: dict
    suboptions:
      id:
        description:
          - The id of the DEX rule.
          - You can use a name in place of an ID.
        type: str
        required: true
  match_on:
    description:
      - The options that identify an existing DEX test when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - interval
      - name
    default:
      - name
  state:
    description:
      - Whether the DEX test should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Cloudflare DEX Write) permission.
seealso:
  - name: Cloudflare documentation for Digital Experience Monitoring tests
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/insights/dex/tests/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Test the intranet every half an hour
  talorh.cloudflare.zero_trust_dex_test:
    account_id: Example Bank
    name: Intranet
    enabled: true
    interval: 30m
    data:
      host: https://intranet.example.com
      kind: http
      method: GET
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
        - Unique identifier linked to an account.
      returned: when Cloudflare returns it
      type: str
    data:
      description:
        - The configuration object which contains the details for the WARP client to conduct the test.
      returned: when Cloudflare returns it
      type: dict
      contains:
        host:
          description:
            - The address to test, such as V(https://intranet.example.com).
          returned: when Cloudflare returns it
          type: str
        kind:
          description:
            - The kind of test, which is V(http) or V(traceroute).
          returned: when Cloudflare returns it
          type: str
        method:
          description:
            - The HTTP method, which is V(GET).
          returned: when Cloudflare returns it
          type: str
    description:
      description:
        - Additional details about the test.
      returned: when Cloudflare returns it
      type: str
      sample: Checks the dash endpoint every 30 minutes
    enabled:
      description:
        - Determines whether or not the test is active.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    interval:
      description:
        - How often to run the test, such as V(30m).
      returned: when Cloudflare returns it
      type: str
      sample: 30m
    name:
      description:
        - The name of the test.
      returned: when Cloudflare returns it
      type: str
      sample: HTTP dash health check
    target_policies:
      description:
        - DEX rules targeted by this test.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        default:
          description:
            - Whether the DEX rule is the account default.
          returned: when Cloudflare returns it
          type: bool
        id:
          description:
            - The id of the DEX rule.
          returned: when Cloudflare returns it
          type: str
        name:
          description:
            - The name of the DEX rule.
          returned: when Cloudflare returns it
          type: str
    targeted:
      description:
        - The targeted.
      returned: when Cloudflare returns it
      type: bool
    test_id:
      description:
        - The unique identifier for the test.
      returned: when Cloudflare returns it
      type: str
      sample: 372e67954025e0ba6aaa6d586b9e0b59
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.zero_trust import DexTest
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "zero_trust_dex_test",
    "fields": {
        "data": {"fields": {"host": {}, "kind": {}, "method": {}}},
        "description": {},
        "enabled": {},
        "interval": {"duration": True},
        "name": {},
        "target_policies": {"unordered": True, "fields": {"id": {"ref": "dex_rule"}}},
    },
    "create": ["POST", "/accounts/{account_id}/dex/devices/dex_tests"],
    "read": ["GET", "/accounts/{account_id}/dex/devices/dex_tests/{id}"],
    "update": ["PUT", "/accounts/{account_id}/dex/devices/dex_tests/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/dex/devices/dex_tests/{id}"],
    "list": "/accounts/{account_id}/dex/devices/dex_tests",
    "id": "test_id",
    "match": ["name"],
    "required": ["data", "enabled", "interval", "name"],
    "targets": {
        "dex_rule": {"label": "DEX rule", "list": "/accounts/{account_id}/dex/rules", "name": "name", "id": "id"}
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "data": dict(
        type="dict",
        options={
            "host": dict(type="str"),
            "kind": dict(type="str"),
            "method": dict(type="str"),
        },
    ),
    "description": dict(type="str"),
    "enabled": dict(type="bool"),
    "interval": dict(type="str"),
    "name": dict(type="str"),
    "target_policies": dict(
        type="list",
        elements="dict",
        options={
            "id": dict(type="str", required=True),
        },
    ),
    "match_on": dict(type="list", elements="str", choices=["interval", "name"], default=["name"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=DexTest)


if __name__ == "__main__":
    main()
