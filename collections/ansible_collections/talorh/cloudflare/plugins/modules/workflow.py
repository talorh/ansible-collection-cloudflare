#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: workflow
short_description: Manage Cloudflare Workflows
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Registers a class in a Worker as a Workflow, which runs jobs of many steps and retries the ones that fail.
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
  workflow_name:
    description:
      - The name of the Workflow.
    type: str
    required: true
  class_name:
    description:
      - The name of the class in the Worker.
      - Required when the object doesn't exist yet.
    type: str
  concurrency:
    description:
      - The concurrency.
    type: dict
    suboptions:
      limit:
        description:
          - Maximum number of instances of this workflow that can run concurrently. Additional instances are
            queued and started as running instances complete. Must not exceed the account concurrency limit.
          - Between 1 and 9007199254740991.
        type: int
  default_retention:
    description:
      - Default retention applied to instances of this version when they do not set their own retention.
    type: dict
    suboptions:
      error_retention:
        description:
          - Specifies the duration in milliseconds or as a string like '5 minutes'.
        type: raw
      success_retention:
        description:
          - Specifies the duration in milliseconds or as a string like '5 minutes'.
        type: raw
  jurisdiction:
    description:
      - Jurisdiction where instances of this workflow run and store data. Can only be set when the workflow is
        created and cannot be changed afterwards; omit it to keep the existing jurisdiction.
    type: str
    choices:
      - eu
      - fedramp
      - us
  limits:
    description:
      - The limits.
    type: dict
    suboptions:
      steps:
        description:
          - The steps.
          - Between 1 and 9007199254740991.
        type: int
  schedules:
    description:
      - The schedules.
    type: list
    elements: dict
    suboptions:
      cron:
        description:
          - The cron.
        type: str
        required: true
  script_name:
    description:
      - The name of the Worker.
      - Required when the object doesn't exist yet.
    type: str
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
      - Whether the Workflow should exist.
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
  - name: Cloudflare documentation for Workflows
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/workflows/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Register the order workflow
  talorh.cloudflare.workflow:
    account_id: Example Bank
    workflow_name: process-order
    class_name: ProcessOrder
    script_name: orders-api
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
    class_name:
      description:
        - The name of the class in the Worker.
      returned: when Cloudflare returns it
      type: str
    concurrency:
      description:
        - The concurrency.
      returned: when Cloudflare returns it
      type: dict
      contains:
        limit:
          description:
            - Maximum number of instances of this workflow that can run concurrently. Additional instances are
              queued and started as running instances complete. Must not exceed the account concurrency limit.
          returned: when Cloudflare returns it
          type: int
    created_on:
      description:
        - The created on.
      returned: when Cloudflare returns it
      type: str
    default_retention:
      description:
        - Default retention applied to instances of this version when they do not set their own retention.
      returned: when Cloudflare returns it
      type: dict
      contains:
        error_retention:
          description:
            - Specifies the duration in milliseconds or as a string like '5 minutes'.
          returned: when Cloudflare returns it
          type: raw
        success_retention:
          description:
            - Specifies the duration in milliseconds or as a string like '5 minutes'.
          returned: when Cloudflare returns it
          type: raw
    instances:
      description:
        - The instances.
      returned: when Cloudflare returns it
      type: dict
    is_deleted:
      description:
        - The is deleted.
      returned: when Cloudflare returns it
      type: float
    jurisdiction:
      description:
        - Jurisdiction where instances of this workflow run and store data. Can only be set when the workflow
          is created and cannot be changed afterwards; omit it to keep the existing jurisdiction.
      returned: when Cloudflare returns it
      type: str
    limits:
      description:
        - The limits.
      returned: when Cloudflare returns it
      type: dict
      contains:
        steps:
          description:
            - The steps.
          returned: when Cloudflare returns it
          type: int
    modified_on:
      description:
        - The modified on.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name.
      returned: when Cloudflare returns it
      type: str
    schedules:
      description:
        - The schedules.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        cron:
          description:
            - The cron.
          returned: when Cloudflare returns it
          type: str
    script_deleted:
      description:
        - Whether the bound Worker was deleted, leaving this Workflow inactive.
      returned: when Cloudflare returns it
      type: bool
    script_name:
      description:
        - The name of the Worker.
      returned: when Cloudflare returns it
      type: str
    terminator_running:
      description:
        - The terminator running.
      returned: when Cloudflare returns it
      type: float
    triggered_on:
      description:
        - The triggered on.
      returned: when Cloudflare returns it
      type: str
    version_id:
      description:
        - The version ID.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "workflow",
    "fields": {
        "class_name": {},
        "concurrency": {"hidden": True, "fields": {"limit": {}}},
        "default_retention": {"hidden": True, "fields": {"error_retention": {}, "success_retention": {}}},
        "jurisdiction": {"hidden": True, "nocase": True},
        "limits": {"hidden": True, "fields": {"steps": {}}},
        "schedules": {"unordered": True, "fields": {"cron": {}}},
        "script_name": {},
    },
    "create": ["PUT", "/accounts/{account_id}/workflows/{workflow_name}"],
    "read": ["GET", "/accounts/{account_id}/workflows/{workflow_name}"],
    "update": ["PUT", "/accounts/{account_id}/workflows/{workflow_name}"],
    "delete": ["DELETE", "/accounts/{account_id}/workflows/{workflow_name}"],
    "required": ["class_name", "script_name"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "workflow_name": dict(type="str", required=True),
    "class_name": dict(type="str"),
    "concurrency": dict(
        type="dict",
        options={
            "limit": dict(type="int"),
        },
    ),
    "default_retention": dict(
        type="dict",
        options={
            "error_retention": dict(type="raw"),
            "success_retention": dict(type="raw"),
        },
    ),
    "jurisdiction": dict(type="str", choices=["eu", "fedramp", "us"]),
    "limits": dict(
        type="dict",
        options={
            "steps": dict(type="int"),
        },
    ),
    "schedules": dict(
        type="list",
        elements="dict",
        options={
            "cron": dict(type="str", required=True),
        },
    ),
    "script_name": dict(type="str"),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
