#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: web_analytics_site
short_description: Manage Cloudflare Web Analytics sites
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Measures page views and load times without cookies.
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
      - The ID of an existing Web Analytics site.
      - You only need it to change O(host), or when more than one object matches O(match_on).
    type: str
  auto_install:
    description:
      - Whether Cloudflare adds the script to your pages. Only works for proxied sites.
    type: bool
  enabled:
    description:
      - Whether to measure the site.
    type: bool
  host:
    description:
      - The hostname to measure. Use this for sites that aren't proxied by Cloudflare.
    type: str
  lite:
    description:
      - Whether to leave out visitors from the European Union.
    type: bool
  zone_tag:
    description:
      - The ID of a zone in the account. Use this for sites that are.
    type: str
  match_on:
    description:
      - The options that identify an existing Web Analytics site when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - host
    default:
      - host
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
      - Whether the Web Analytics site should exist.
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
  - name: Cloudflare documentation for Web Analytics sites
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/web-analytics/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Measure a site on another provider
  talorh.cloudflare.web_analytics_site:
    account_id: Example Bank
    host: blog.example.com
    auto_install: false
    state: present
  register: blog_analytics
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
    auto_install:
      description:
        - Whether Cloudflare adds the script to your pages. Only works for proxied sites.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    created:
      description:
        - The created.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    enabled:
      description:
        - Whether to measure the site.
      returned: when Cloudflare returns it
      type: bool
    host:
      description:
        - The hostname to measure. Use this for sites that aren't proxied by Cloudflare.
      returned: when Cloudflare returns it
      type: str
    lite:
      description:
        - Whether to leave out visitors from the European Union.
      returned: when Cloudflare returns it
      type: bool
    rules:
      description:
        - A list of rules.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        created:
          description:
            - The created.
          returned: when Cloudflare returns it
          type: str
        host:
          description:
            - The hostname the rule will be applied to.
          returned: when Cloudflare returns it
          type: str
        id:
          description:
            - The Web Analytics rule identifier.
          returned: when Cloudflare returns it
          type: str
        inclusive:
          description:
            - Whether the rule includes or excludes traffic from being measured.
          returned: when Cloudflare returns it
          type: bool
        is_paused:
          description:
            - Whether the rule is paused or not.
          returned: when Cloudflare returns it
          type: bool
        paths:
          description:
            - The paths the rule will be applied to.
          returned: when Cloudflare returns it
          type: list
          elements: str
        priority:
          description:
            - The priority.
          returned: when Cloudflare returns it
          type: float
    ruleset:
      description:
        - The ruleset.
      returned: when Cloudflare returns it
      type: dict
      contains:
        enabled:
          description:
            - Whether the ruleset is enabled.
          returned: when Cloudflare returns it
          type: bool
        id:
          description:
            - The Web Analytics ruleset identifier.
          returned: when Cloudflare returns it
          type: str
        zone_name:
          description:
            - The zone name.
          returned: when Cloudflare returns it
          type: str
        zone_tag:
          description:
            - The zone identifier.
          returned: when Cloudflare returns it
          type: str
    site_tag:
      description:
        - The Web Analytics site identifier.
      returned: when Cloudflare returns it
      type: str
      sample: 023e105f4ecef8ad9ca31a8372d0c353
    site_token:
      description:
        - The Web Analytics site token.
      returned: when Cloudflare returns it
      type: str
      sample: 023e105f4ecef8ad9ca31a8372d0c353
    snippet:
      description:
        - Encoded JavaScript snippet.
      returned: when Cloudflare returns it
      type: str
      sample: '<!-- Cloudflare Web Analytics --><script type=''module''
        src=''https://static.cloudflareinsights.com/beacon.min.js'' data-cf-beacon=''{"token":
        "bc40a2d1b5834453aba85c1b9a3054da"}''></script><!-- End Cloudflare Web Analytics -->'
    zone_tag:
      description:
        - The ID of a zone in the account. Use this for sites that are.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.delivery import AnalyticsSite
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "web_analytics_site",
    "fields": {
        "auto_install": {},
        "enabled": {"hidden": True},
        "host": {"hidden": True, "nocase": True},
        "lite": {"hidden": True},
        "zone_tag": {"hidden": True},
    },
    "create": ["POST", "/accounts/{account_id}/rum/site_info"],
    "read": ["GET", "/accounts/{account_id}/rum/site_info/{id}"],
    "update": ["PUT", "/accounts/{account_id}/rum/site_info/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/rum/site_info/{id}"],
    "list": "/accounts/{account_id}/rum/site_info/list",
    "id": "site_tag",
    "match": ["host"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "auto_install": dict(type="bool"),
    "enabled": dict(type="bool"),
    "host": dict(type="str"),
    "lite": dict(type="bool"),
    "zone_tag": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["host"], default=["host"]),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=AnalyticsSite)


if __name__ == "__main__":
    main()
