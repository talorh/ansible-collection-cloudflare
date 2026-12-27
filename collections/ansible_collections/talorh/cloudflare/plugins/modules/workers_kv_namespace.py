#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: workers_kv_namespace
short_description: Manage Cloudflare Workers KV namespaces
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates namespaces for Workers KV, a key-value store that is fast to read everywhere.
  - Deleting a namespace deletes its data.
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
      - The ID of an existing KV namespace.
      - You only need it to change O(title), or when more than one object matches O(match_on).
    type: str
  jurisdiction:
    description:
      - Specify the jurisdiction to restrict the KV namespace to durably store data within. Can only be set at
        namespace creation time.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - eu
      - fedramp
      - us
  mode:
    description:
      - The mode of the Workers KV namespace. Specify V(instant) when creating a namespace to create a KV
        Instant namespace. Omit this field when creating a namespace to create a classic namespace. Currently,
        V(instant) is the only supported explicit value.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - instant
  title:
    description:
      - The name of the namespace.
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing KV namespace when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - jurisdiction
      - mode
      - title
    default:
      - title
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
  state:
    description:
      - Whether the KV namespace should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Workers KV Storage Write) permission.
seealso:
  - name: Cloudflare documentation for Workers KV namespaces
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/kv/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Create a namespace for settings
  talorh.cloudflare.workers_kv_namespace:
    account_id: Example Bank
    title: app-settings
    state: present
  register: settings_namespace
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
        - ID of the Cloudflare account that owns the Workers KV namespaces.
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - ID of the Workers KV namespace.
      returned: when Cloudflare returns it
      type: str
      sample: 0f2ac74b498b48028cb68387c421e279
    jurisdiction:
      description:
        - Specify the jurisdiction to restrict the KV namespace to durably store data within. Can only be set
          at namespace creation time.
      returned: when Cloudflare returns it
      type: str
      sample: eu
    mode:
      description:
        - The mode of the Workers KV namespace. Specify V(instant) when creating a namespace to create a KV
          Instant namespace. Omit this field when creating a namespace to create a classic namespace.
          Currently, V(instant) is the only supported explicit value.
      returned: when Cloudflare returns it
      type: str
      sample: instant
    supports_url_encoding:
      description:
        - True if keys written on the URL will be URL-decoded before storing. For example, if set to "true", a
          key written on the URL as "%3F" will be stored as "?".
      returned: when Cloudflare returns it
      type: bool
      sample: true
    title:
      description:
        - The name of the namespace.
      returned: when Cloudflare returns it
      type: str
      sample: My Own Namespace
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "workers_kv_namespace",
    "fields": {"jurisdiction": {"nocase": True}, "mode": {"nocase": True}, "title": {}},
    "create": ["POST", "/accounts/{account_id}/storage/kv/namespaces"],
    "read": ["GET", "/accounts/{account_id}/storage/kv/namespaces/{id}"],
    "update": ["PUT", "/accounts/{account_id}/storage/kv/namespaces/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/storage/kv/namespaces/{id}"],
    "list": "/accounts/{account_id}/storage/kv/namespaces",
    "match": ["title"],
    "required": ["title"],
    "immutable": ["jurisdiction", "mode"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "jurisdiction": dict(type="str", choices=["eu", "fedramp", "us"]),
    "mode": dict(type="str", choices=["instant"]),
    "title": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["jurisdiction", "mode", "title"], default=["title"]),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
