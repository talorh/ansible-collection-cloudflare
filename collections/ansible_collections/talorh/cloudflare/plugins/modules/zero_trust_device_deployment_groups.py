#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_device_deployment_groups
short_description: Manage Cloudflare client version groups
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Chooses which version of the Cloudflare One Client each group of devices gets.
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
      - The ID of an existing version group.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  name:
    description:
      - The name of the group.
      - Required when the object doesn't exist yet.
    type: str
  policy_ids:
    description:
      - The IDs or names of the device profiles in the group.
    type: list
    elements: str
  version_config:
    description:
      - Contains at least one version configuration.
      - Required when the object doesn't exist yet.
    type: list
    elements: dict
    suboptions:
      target_environment:
        description:
          - The target environment for the client version (e.g., windows, macos).
        type: str
        required: true
      version:
        description:
          - The specific client version to deploy.
        type: str
        required: true
  match_on:
    description:
      - The options that identify an existing version group when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
    default:
      - name
  state:
    description:
      - Whether the version group should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Zero Trust Write) permission.
seealso:
  - name: Cloudflare documentation for client version groups
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Try a new version on the IT team first
  talorh.cloudflare.zero_trust_device_deployment_groups:
    account_id: Example Bank
    name: Early adopters
    policy_ids:
      - '{{ it_team.id }}'
    version_config:
      - target_environment: windows
        version: 2026.9.558.0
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
        - The account ID.
      returned: when Cloudflare returns it
      type: str
    created_at:
      description:
        - The RFC3339Nano timestamp when the deployment group was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2026-02-14T13:17:00.123456789Z'
    id:
      description:
        - The ID of the deployment group.
      returned: when Cloudflare returns it
      type: str
      sample: 550e8400-e29b-41d4-a716-446655440000
    name:
      description:
        - The name of the group.
      returned: when Cloudflare returns it
      type: str
      sample: Engineering Ring 0
    policy_ids:
      description:
        - The IDs of the device profiles in the group.
      returned: when Cloudflare returns it
      type: list
      elements: str
    updated_at:
      description:
        - The RFC3339Nano timestamp when the deployment group was last updated.
      returned: when Cloudflare returns it
      type: str
      sample: '2026-02-14T13:17:00.123456789Z'
    version_config:
      description:
        - Contains at least one version configuration.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        target_environment:
          description:
            - The target environment for the client version (e.g., windows, macos).
          returned: when Cloudflare returns it
          type: str
        version:
          description:
            - The specific client version to deploy.
          returned: when Cloudflare returns it
          type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_device_deployment_groups",
    "fields": {
        "name": {},
        "policy_ids": {"unordered": True, "ref": "device_profile"},
        "version_config": {"unordered": True, "fields": {"target_environment": {}, "version": {}}},
    },
    "create": ["POST", "/accounts/{account_id}/devices/deployment-groups"],
    "read": ["GET", "/accounts/{account_id}/devices/deployment-groups/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/devices/deployment-groups/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/devices/deployment-groups/{id}"],
    "list": "/accounts/{account_id}/devices/deployment-groups",
    "match": ["name"],
    "required": ["name", "version_config"],
    "targets": {
        "device_profile": {
            "label": "device profile",
            "list": "/accounts/{account_id}/devices/policies",
            "name": "name",
            "id": "policy_id",
        }
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "name": dict(type="str"),
    "policy_ids": dict(type="list", elements="str"),
    "version_config": dict(
        type="list",
        elements="dict",
        options={
            "target_environment": dict(type="str", required=True),
            "version": dict(type="str", required=True),
        },
    ),
    "match_on": dict(type="list", elements="str", choices=["name"], default=["name"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
