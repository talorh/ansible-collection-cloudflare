#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_resource_library_application
short_description: Manage Cloudflare applications in the application library
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Adds your own applications to the library, so you can choose them by name in Gateway policies.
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
      - The ID of an existing library application.
      - You only need it to change O(human_id), or when more than one object matches O(match_on).
    type: str
  category_id:
    description:
      - The number of the application's category.
      - Between 1 and 4294967295.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: int
  hostnames:
    description:
      - The hostnames of the application.
    type: list
    elements: str
  human_id:
    description:
      - A short name without spaces, such as V(examplePayroll).
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  ip_subnets:
    description:
      - The addresses of the application.
    type: list
    elements: str
  name:
    description:
      - The name of the application.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  port_protocols:
    description:
      - The ports of the application, such as V(tcp/443).
    type: list
    elements: str
  support_domains:
    description:
      - Other domains the application uses, for example for its images.
    type: list
    elements: str
  match_on:
    description:
      - The options that identify an existing library application when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - category_id
      - human_id
      - name
    default:
      - human_id
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
  state:
    description:
      - Whether the library application should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Resource Library Write) permission.
seealso:
  - name: Cloudflare documentation for applications in the application library
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/team-and-resources/app-library/custom-applications/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Add the payroll application
  talorh.cloudflare.zero_trust_resource_library_application:
    account_id: Example Bank
    human_id: examplePayroll
    name: Example payroll
    category_id: 9
    hostnames:
      - payroll.example.com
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
    application_confidence_score:
      description:
        - Confidence score for the application. Returns -1 when no score is available.
      returned: when Cloudflare returns it
      type: float
      sample: 0.92
    application_score_composition:
      description:
        - Returns the score composition breakdown for the application.
      returned: when Cloudflare returns it
      type: str
    application_source:
      description:
        - Returns the application source.
      returned: when Cloudflare returns it
      type: str
      sample: cloudflare
    application_type:
      description:
        - Returns the application type.
      returned: when Cloudflare returns it
      type: str
      sample: Human Resources
    application_type_description:
      description:
        - Returns the application type description.
      returned: when Cloudflare returns it
      type: str
      sample: Applications used to manage employees and workforce tools.
    category_id:
      description:
        - The number of the application's category.
      returned: when Cloudflare returns it
      type: int
      sample: 12
    created_at:
      description:
        - Returns the application creation time.
      returned: when Cloudflare returns it
      type: str
      sample: '2025-01-01T00:00:00Z'
    gen_ai_score:
      description:
        - GenAI score for the application. Returns -1 when no score is available.
      returned: when Cloudflare returns it
      type: float
      sample: 1.5
    hostnames:
      description:
        - The hostnames of the application.
      returned: when Cloudflare returns it
      type: list
      elements: str
    human_id:
      description:
        - A short name without spaces, such as V(examplePayroll).
      returned: when Cloudflare returns it
      type: str
      sample: HR
    id:
      description:
        - Numeric identifier for the application.
      returned: when Cloudflare returns it
      type: int
      sample: 498
    ip_subnets:
      description:
        - The addresses of the application.
      returned: when Cloudflare returns it
      type: list
      elements: str
    name:
      description:
        - The name of the application.
      returned: when Cloudflare returns it
      type: str
      sample: HR
    port_protocols:
      description:
        - The ports of the application, such as V(tcp/443).
      returned: when Cloudflare returns it
      type: list
      elements: str
    support_domains:
      description:
        - Other domains the application uses, for example for its images.
      returned: when Cloudflare returns it
      type: list
      elements: str
    supported:
      description:
        - Cloudflare products that support this application.
      returned: when Cloudflare returns it
      type: list
      elements: str
    updated_at:
      description:
        - Returns the application update time.
      returned: when Cloudflare returns it
      type: str
      sample: '2025-01-01T00:00:00Z'
    version:
      description:
        - Returns the application version.
      returned: when Cloudflare returns it
      type: str
      sample: '2025-01-01T00:00:00Z'
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_resource_library_application",
    "fields": {
        "category_id": {},
        "hostnames": {"unordered": True},
        "human_id": {},
        "ip_subnets": {"unordered": True},
        "name": {},
        "port_protocols": {"unordered": True},
        "support_domains": {"unordered": True},
    },
    "create": ["POST", "/accounts/{account_id}/resource-library/applications"],
    "read": ["GET", "/accounts/{account_id}/resource-library/applications/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/resource-library/applications/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/resource-library/applications/{id}"],
    "list": "/accounts/{account_id}/resource-library/applications",
    "match": ["human_id"],
    "required": ["human_id", "name", "category_id"],
    "immutable": ["category_id", "human_id", "name"],
    "list_query": {"limit": 250},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "category_id": dict(type="int"),
    "hostnames": dict(type="list", elements="str"),
    "human_id": dict(type="str"),
    "ip_subnets": dict(type="list", elements="str"),
    "name": dict(type="str"),
    "port_protocols": dict(type="list", elements="str"),
    "support_domains": dict(type="list", elements="str"),
    "match_on": dict(type="list", elements="str", choices=["category_id", "human_id", "name"], default=["human_id"]),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
