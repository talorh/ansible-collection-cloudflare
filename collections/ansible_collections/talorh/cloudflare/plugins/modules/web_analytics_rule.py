#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: web_analytics_rule
short_description: Manage Cloudflare Web Analytics rules
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Chooses which hostnames and paths of a site Web Analytics measures.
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
      - The ID of an existing Web Analytics rule.
      - You only need it to change O(host) and O(paths), or when more than one object matches O(match_on).
    type: str
  ruleset_id:
    description:
      - The ID of the site's ruleset, from the C (ruleset) value that M (talorh.cloudflare.web_analytics_site)
        returns.
    type: str
    required: true
  host:
    description:
      - The hostname to match.
      - Required when the object doesn't exist yet.
    type: str
  inclusive:
    description:
      - Whether to measure the matching pages or leave them out.
    type: bool
  is_paused:
    description:
      - Whether the rule is turned off.
    type: bool
  paths:
    description:
      - The paths to match. You can use wildcards.
      - Required when the object doesn't exist yet.
    type: list
    elements: str
  match_on:
    description:
      - The options that identify an existing Web Analytics rule when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - host
      - paths
    default:
      - host
      - paths
  state:
    description:
      - Whether the Web Analytics rule should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Account Settings Write) permission.
seealso:
  - name: Cloudflare documentation for Web Analytics rules
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/web-analytics/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Don't measure the admin pages
  talorh.cloudflare.web_analytics_rule:
    account_id: Example Bank
    ruleset_id: f174e90a-fafe-4643-bbbc-4a0ed4fc8415
    host: www.example.com
    paths:
      - /admin/*
    inclusive: false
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
    created:
      description:
        - The created.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    host:
      description:
        - The hostname to match.
      returned: when Cloudflare returns it
      type: str
      sample: example.com
    id:
      description:
        - The Web Analytics rule identifier.
      returned: when Cloudflare returns it
      type: str
      sample: f174e90a-fafe-4643-bbbc-4a0ed4fc8415
    inclusive:
      description:
        - Whether to measure the matching pages or leave them out.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    is_paused:
      description:
        - Whether the rule is turned off.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    paths:
      description:
        - The paths to match. You can use wildcards.
      returned: when Cloudflare returns it
      type: list
      elements: str
    priority:
      description:
        - The priority.
      returned: when Cloudflare returns it
      type: float
      sample: 1000
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.delivery import AnalyticsRule
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "web_analytics_rule",
    "fields": {"host": {}, "inclusive": {}, "is_paused": {}, "paths": {"unordered": True}},
    "create": ["POST", "/accounts/{account_id}/rum/v2/{ruleset_id}/rule"],
    "update": ["PUT", "/accounts/{account_id}/rum/v2/{ruleset_id}/rule/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/rum/v2/{ruleset_id}/rule/{id}"],
    "list": "/accounts/{account_id}/rum/v2/{ruleset_id}/rules",
    "match": ["host", "paths"],
    "required": ["host", "paths"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "ruleset_id": dict(type="str", required=True),
    "host": dict(type="str"),
    "inclusive": dict(type="bool"),
    "is_paused": dict(type="bool"),
    "paths": dict(type="list", elements="str"),
    "match_on": dict(type="list", elements="str", choices=["host", "paths"], default=["host", "paths"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=AnalyticsRule)


if __name__ == "__main__":
    main()
