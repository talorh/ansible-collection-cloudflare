#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: d1_database
short_description: Manage Cloudflare D1 databases
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates serverless SQL databases for Workers.
  - Deleting a database deletes its data.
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
      - The ID of an existing D1 database.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  jurisdiction:
    description:
      - Where the data must stay. It overrides the location hint.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - eu
      - fedramp
      - us
  name:
    description:
      - The name of the database.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  primary_location_hint:
    description:
      - Where to put the primary copy. Cloudflare only uses this when it creates the database.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - wnam
      - enam
      - weur
      - eeur
      - apac
      - oc
  read_replication:
    description:
      - Whether Cloudflare keeps read-only copies closer to your visitors.
    type: dict
    suboptions:
      mode:
        description:
          - The read replication mode for the database. Use 'auto' to create replicas and allow D1
            automatically place them around the world, or 'disabled' to not use any database replicas (it can
            take a few hours for all replicas to be deleted).
        type: str
        choices:
          - auto
          - disabled
        required: true
  match_on:
    description:
      - The options that identify an existing D1 database when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - jurisdiction
      - name
    default:
      - name
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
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
      - Whether the D1 database should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(D1 Write) permission.
seealso:
  - name: Cloudflare documentation for D1 databases
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/d1/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Create the orders database
  talorh.cloudflare.d1_database:
    account_id: Example Bank
    name: orders
    primary_location_hint: oc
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
        - Account identifier tag.
      returned: when Cloudflare returns it
      type: str
    created_at:
      description:
        - Specifies the timestamp the resource was created as an ISO8601 string.
      returned: when Cloudflare returns it
      type: str
      sample: '2022-11-15T18:25:44.442097Z'
    file_size:
      description:
        - The D1 database's size, in bytes.
      returned: when Cloudflare returns it
      type: float
      sample: 12
    jurisdiction:
      description:
        - Where the data must stay. It overrides the location hint.
      returned: when Cloudflare returns it
      type: str
      sample: eu
    name:
      description:
        - The name of the database.
      returned: when Cloudflare returns it
      type: str
      sample: my-database
    num_tables:
      description:
        - The number of tables in the D1 database. This count is no longer accurate and should not be relied
          upon.
      returned: when Cloudflare returns it
      type: float
      sample: 12
    primary_location_hint:
      description:
        - Where to put the primary copy. Cloudflare only uses this when it creates the database.
      returned: when Cloudflare returns it
      type: str
    read_replication:
      description:
        - Whether Cloudflare keeps read-only copies closer to your visitors.
      returned: when Cloudflare returns it
      type: dict
      contains:
        mode:
          description:
            - The read replication mode for the database. Use 'auto' to create replicas and allow D1
              automatically place them around the world, or 'disabled' to not use any database replicas (it
              can take a few hours for all replicas to be deleted).
          returned: when Cloudflare returns it
          type: str
    uuid:
      description:
        - D1 database identifier (UUID).
      returned: when Cloudflare returns it
      type: str
      sample: xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx
    version:
      description:
        - The version.
      returned: when Cloudflare returns it
      type: str
      sample: production
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "d1_database",
    "fields": {
        "jurisdiction": {"nocase": True},
        "name": {},
        "primary_location_hint": {"hidden": True, "nocase": True},
        "read_replication": {"fields": {"mode": {"nocase": True}}},
    },
    "create": ["POST", "/accounts/{account_id}/d1/database"],
    "read": ["GET", "/accounts/{account_id}/d1/database/{id}"],
    "update": ["PUT", "/accounts/{account_id}/d1/database/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/d1/database/{id}"],
    "list": "/accounts/{account_id}/d1/database",
    "id": "uuid",
    "match": ["name"],
    "query": {"name": "name"},
    "required": ["name"],
    "immutable": ["jurisdiction", "name", "primary_location_hint"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "jurisdiction": dict(type="str", choices=["eu", "fedramp", "us"]),
    "name": dict(type="str"),
    "primary_location_hint": dict(type="str", choices=["wnam", "enam", "weur", "eeur", "apac", "oc"]),
    "read_replication": dict(
        type="dict",
        options={
            "mode": dict(type="str", choices=["auto", "disabled"], required=True),
        },
    ),
    "match_on": dict(type="list", elements="str", choices=["jurisdiction", "name"], default=["name"]),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
