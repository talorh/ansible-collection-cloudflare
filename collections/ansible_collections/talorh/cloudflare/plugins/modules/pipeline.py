#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: pipeline
short_description: Manage Cloudflare Pipelines
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Reads events from a stream, changes them with SQL and writes them to a sink.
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
      - The ID of an existing pipeline.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  name:
    description:
      - The name of the pipeline. Use letters, numbers and underscores.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  sql:
    description:
      - The SQL statement that moves the events.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  match_on:
    description:
      - The options that identify an existing pipeline when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
      - sql
    default:
      - name
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
  state:
    description:
      - Whether the pipeline should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Pipelines Write) permission.
seealso:
  - name: Cloudflare documentation for Pipelines
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/basin-pipelines/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Store clicks in the bucket
  talorh.cloudflare.pipeline:
    account_id: Example Bank
    name: clicks
    sql: INSERT INTO clicks_bucket SELECT * FROM clicks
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
        - Specifies the public ID of the account.
      returned: when Cloudflare returns it
      type: str
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
    failure_reason:
      description:
        - Indicates the reason for the failure of the Pipeline.
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - Indicates a unique identifier for this pipeline.
      returned: when Cloudflare returns it
      type: str
      sample: 01234567890123457689012345678901
    modified_at:
      description:
        - The modified at.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name of the pipeline. Use letters, numbers and underscores.
      returned: when Cloudflare returns it
      type: str
      sample: my_pipeline
    outdated:
      description:
        - Indicates that a stream or sink has a newer version than the one this pipeline uses. Update Pipeline
          Tables moves the pipeline to the latest versions.
      returned: when Cloudflare returns it
      type: bool
    sql:
      description:
        - The SQL statement that moves the events.
      returned: when Cloudflare returns it
      type: str
      sample: insert into sink select * from source;
    status:
      description:
        - Indicates the current status of the Pipeline.
      returned: when Cloudflare returns it
      type: str
    tables:
      description:
        - List of streams and sinks used by this pipeline.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        id:
          description:
            - Unique identifier for the connection (stream or sink).
          returned: when Cloudflare returns it
          type: str
        latest:
          description:
            - Latest available version of the connection.
          returned: when Cloudflare returns it
          type: int
        name:
          description:
            - Name of the connection.
          returned: when Cloudflare returns it
          type: str
        type:
          description:
            - Type of the connection.
          returned: when Cloudflare returns it
          type: str
        version:
          description:
            - Current version of the connection used by this pipeline.
          returned: when Cloudflare returns it
          type: int
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "pipeline",
    "fields": {"name": {}, "sql": {}},
    "create": ["POST", "/accounts/{account_id}/pipelines/v1/pipelines"],
    "read": ["GET", "/accounts/{account_id}/pipelines/v1/pipelines/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/pipelines/v1/pipelines/{id}"],
    "list": "/accounts/{account_id}/pipelines/v1/pipelines",
    "match": ["name"],
    "query": {"name": "name"},
    "required": ["name", "sql"],
    "immutable": ["name", "sql"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "name": dict(type="str"),
    "sql": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["name", "sql"], default=["name"]),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
