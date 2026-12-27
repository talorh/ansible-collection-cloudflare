#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: workers_deployment
short_description: Configure Cloudflare Workers deployments
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Chooses which versions of a Worker get traffic, and how much.
  - Nothing happens when the current deployment already matches.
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
      - The ID of an existing deployment.
      - Without it the module creates a new one on every run.
    type: str
  script_name:
    description:
      - The name of the Worker.
    type: str
    required: true
  code_update_strategy:
    description:
      - Choose whether to apply Durable Object code updates immediately or defer them. When omitted, the
        default strategy applies.
      - Can't be changed once it is set.
    type: dict
    suboptions:
      max_delay:
        description:
          - 'For V(mode: deferred): Set the maximum number of seconds to wait before forcing the update. When
            omitted, the default maximum delay applies.'
          - Between 0 and 86400.
        type: float
      mode:
        description:
          - 'For V(mode: immediate): Apply Durable Object code updates immediately.'
          - 'For V(mode: deferred): Allow active Durable Objects to hibernate before updating their code.'
        type: str
        choices:
          - immediate
          - deferred
        required: true
  strategy:
    description:
      - How to split traffic.
      - Required.
      - Can't be changed once it is set.
    type: str
    choices:
      - percentage
  versions:
    description:
      - The versions that get traffic. The percentages must add up to 100.
      - Required.
      - Can't be changed once it is set.
    type: list
    elements: dict
    suboptions:
      percentage:
        description:
          - Percentage of traffic served by this version.
          - Between 0.01 and 100.
        type: float
        required: true
      version_id:
        description:
          - Identifier of the Worker Version.
        type: str
        required: true
  force:
    description:
      - Whether to deploy even if the newest version is different from the one that was uploaded last.
    type: bool
  message:
    description:
      - A note to save with the deployment.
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
notes:
  - The API token needs the C(Workers Scripts Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
  - Cloudflare can't list these objects, so keep the returned ID and pass it as O(id) next time.
seealso:
  - name: Cloudflare documentation for Workers deployments
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/workers/versions-and-deployments/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Send a tenth of the traffic to the new version
  talorh.cloudflare.workers_deployment:
    account_id: Example Bank
    script_name: orders-api
    strategy: percentage
    versions:
      - version_id: '{{ orders_version.id }}'
        percentage: 10
      - version_id: bcf48806-b317-4351-9ee7-36e7d557d4de
        percentage: 90
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - The settings after the module ran.
  returned: success
  type: dict
  contains:
    account_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
    author_email:
      description:
        - The author email.
      returned: when Cloudflare returns it
      type: str
    code_update_strategy:
      description:
        - Choose whether to apply Durable Object code updates immediately or defer them. When omitted, the
          default strategy applies.
      returned: when Cloudflare returns it
      type: dict
      contains:
        max_delay:
          description:
            - 'For V(mode: deferred): Set the maximum number of seconds to wait before forcing the update.
              When omitted, the default maximum delay applies.'
          returned: when Cloudflare returns it
          type: float
        mode:
          description:
            - 'For V(mode: immediate): Apply Durable Object code updates immediately.'
            - 'For V(mode: deferred): Allow active Durable Objects to hibernate before updating their code.'
          returned: when Cloudflare returns it
          type: str
    created_on:
      description:
        - The created on.
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - The ID.
      returned: when Cloudflare returns it
      type: str
    source:
      description:
        - The source.
      returned: when Cloudflare returns it
      type: str
      sample: api
    strategy:
      description:
        - How to split traffic.
      returned: when Cloudflare returns it
      type: str
    versions:
      description:
        - The versions that get traffic. The percentages must add up to 100.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        percentage:
          description:
            - Percentage of traffic served by this version.
          returned: when Cloudflare returns it
          type: float
        version_id:
          description:
            - Identifier of the Worker Version.
          returned: when Cloudflare returns it
          type: str
    message:
      description:
        - A note to save with the deployment.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.workers import WorkerDeployment
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "workers_deployment",
    "fields": {
        "code_update_strategy": {"hidden": True, "fields": {"max_delay": {}, "mode": {"nocase": True}}},
        "strategy": {"nocase": True},
        "versions": {"unordered": True, "fields": {"percentage": {}, "version_id": {}}},
    },
    "create": ["POST", "/accounts/{account_id}/workers/scripts/{script_name}/deployments"],
    "read": ["GET", "/accounts/{account_id}/workers/scripts/{script_name}/deployments/{id}"],
    "list": "/accounts/{account_id}/workers/scripts/{script_name}/deployments",
    "required": ["strategy", "versions"],
    "immutable": ["code_update_strategy", "strategy", "versions"],
    "path_query": {"force": "force"},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "script_name": dict(type="str", required=True),
    "code_update_strategy": dict(
        type="dict",
        options={
            "max_delay": dict(type="float"),
            "mode": dict(type="str", choices=["immediate", "deferred"], required=True),
        },
    ),
    "strategy": dict(type="str", choices=["percentage"]),
    "versions": dict(
        type="list",
        elements="dict",
        options={
            "percentage": dict(type="float", required=True),
            "version_id": dict(type="str", required=True),
        },
    ),
    "force": dict(type="bool"),
    "message": dict(type="str"),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=WorkerDeployment)


if __name__ == "__main__":
    main()
