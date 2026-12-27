#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: custom_pages
short_description: Configure Cloudflare custom error and challenge pages
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Replaces Cloudflare's own error and challenge pages with ones you host.
extends_documentation_fragment:
  - talorh.cloudflare.auth
  - talorh.cloudflare.attributes
options:
  account_id:
    description:
      - The ID or name of the account.
      - Set this for an account, or O(zone_id) instead. Exactly one is required.
    type: str
  zone_id:
    description:
      - The ID or name of the zone.
      - Set this for a zone, or O(account_id) instead. Exactly one is required.
    type: str
  identifier:
    description:
      - The page to replace.
    type: str
    choices:
      - 1000_errors
      - 500_errors
      - basic_challenge
      - country_challenge
      - ip_block
      - managed_challenge
      - ratelimit_block
      - under_attack
      - waf_block
      - waf_challenge
    required: true
  url:
    description:
      - Where Cloudflare fetches your page from.
    type: str
  page_state:
    description:
      - V(customized) uses the page at O(url). V(default) goes back to Cloudflare's page.
      - Required.
    type: str
    choices:
      - default
      - customized
notes:
  - The API token needs at least one of these permissions, depending on what you manage - C(Account Custom
    Pages Write), C(Custom Pages Write).
  - Available on these zone plans - Pro, Business, Enterprise.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for custom error and challenge pages
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/rules/custom-errors/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Use our own page when the WAF blocks a request
  talorh.cloudflare.custom_pages:
    zone_id: example.com
    identifier: waf_block
    page_state: customized
    url: https://static.example.com/errors/blocked.html
- name: Go back to Cloudflare's page for every zone in the account
  talorh.cloudflare.custom_pages:
    account_id: Example Bank
    identifier: waf_block
    page_state: default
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
        - The Account ID to use for this endpoint. Mutually exclusive with the Zone ID.
      returned: when Cloudflare returns it
      type: str
    created_on:
      description:
        - The created on.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    description:
      description:
        - The description.
      returned: when Cloudflare returns it
      type: str
      sample: Basic Challenge
    modified_on:
      description:
        - The modified on.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    preview_target:
      description:
        - The preview target.
      returned: when Cloudflare returns it
      type: str
      sample: block:basic-sec-captcha
    required_tokens:
      description:
        - The required tokens.
      returned: when Cloudflare returns it
      type: list
      elements: str
    url:
      description:
        - Where Cloudflare fetches your page from.
      returned: when Cloudflare returns it
      type: str
      sample: http://www.example.com
    zone_id:
      description:
        - The Zone ID to use for this endpoint. Mutually exclusive with the Account ID.
      returned: when Cloudflare returns it
      type: str
    page_state:
      description:
        - V(customized) uses the page at V(url). V(default) goes back to Cloudflare's page.
      returned: when Cloudflare returns it
      type: str
      sample: default
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module

DEFINITION = {
    "name": "custom_pages",
    "fields": {"url": {}, "page_state": {"wire": "state", "nocase": True}},
    "create": ["PUT", "/{scope}/custom_pages/{identifier}"],
    "read": ["GET", "/{scope}/custom_pages/{identifier}"],
    "update": ["PUT", "/{scope}/custom_pages/{identifier}"],
    "required": ["page_state"],
}

ARGUMENT_SPEC = {
    "account_id": dict(type="str"),
    "zone_id": dict(type="str"),
    "identifier": dict(
        type="str",
        choices=[
            "1000_errors",
            "500_errors",
            "basic_challenge",
            "country_challenge",
            "ip_block",
            "managed_challenge",
            "ratelimit_block",
            "under_attack",
            "waf_block",
            "waf_challenge",
        ],
        required=True,
    ),
    "url": dict(type="str"),
    "page_state": dict(type="str", choices=["default", "customized"]),
}


def main():
    run_module(
        DEFINITION,
        ARGUMENT_SPEC,
        mutually_exclusive=[("account_id", "zone_id")],
        required_one_of=[("account_id", "zone_id")],
    )


if __name__ == "__main__":
    main()
