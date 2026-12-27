#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_access_custom_page
short_description: Manage Cloudflare Access custom pages
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Uploads your own version of the page people see when Access refuses them.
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
      - The ID of an existing Access page.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  contract_version:
    description:
      - Contract version of the page's Liquid template. Present (>= 1) marks a sanitized template; absent or 0
        marks a legacy page served verbatim.
    type: int
  custom_html:
    description:
      - The HTML of the page.
      - Required when the object doesn't exist yet.
    type: str
  name:
    description:
      - The name of the page.
      - Required when the object doesn't exist yet.
    type: str
  type:
    description:
      - Custom page type.
      - Required when the object doesn't exist yet.
    type: str
    choices:
      - identity_denied
      - forbidden
      - login
      - interstitial
  match_on:
    description:
      - The options that identify an existing Access page when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - contract_version
      - custom_html
      - name
      - type
    default:
      - name
  state:
    description:
      - Whether the Access page should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - 'The API token needs the C(Access: Custom Pages Write) permission.'
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for Access custom pages
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/reusable-components/custom-pages/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Show our own page to people without access
  talorh.cloudflare.zero_trust_access_custom_page:
    account_id: Example Bank
    name: No access
    type: forbidden
    custom_html: '{{ lookup(''ansible.builtin.file'', ''files/no-access.html'') }}'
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
    contract_version:
      description:
        - Contract version of the page's Liquid template. Present (>= 1) marks a sanitized template; absent or
          0 marks a legacy page served verbatim.
      returned: when Cloudflare returns it
      type: int
    custom_html:
      description:
        - The HTML of the page.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name of the page.
      returned: when Cloudflare returns it
      type: str
    type:
      description:
        - Custom page type.
      returned: when Cloudflare returns it
      type: str
    uid:
      description:
        - UUID.
      returned: when Cloudflare returns it
      type: str
      sample: f174e90a-fafe-4643-bbbc-4a0ed4fc8415
    warnings:
      description:
        - Advisory validation findings returned when creating or updating a template. Omitted when empty.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        message:
          description:
            - Human-readable description of the finding.
          returned: when Cloudflare returns it
          type: str
        ref:
          description:
            - Optional pointer to the part of the template the finding refers to.
          returned: when Cloudflare returns it
          type: str
        tier:
          description:
            - The validation tier that produced the finding (e.g. html, liquid).
          returned: when Cloudflare returns it
          type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.access import CustomPage
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "zero_trust_access_custom_page",
    "fields": {"contract_version": {}, "custom_html": {}, "name": {}, "type": {"nocase": True}},
    "create": ["POST", "/accounts/{account_id}/access/custom_pages"],
    "read": ["GET", "/accounts/{account_id}/access/custom_pages/{id}"],
    "update": ["PUT", "/accounts/{account_id}/access/custom_pages/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/access/custom_pages/{id}"],
    "list": "/accounts/{account_id}/access/custom_pages",
    "id": "uid",
    "match": ["name"],
    "required": ["custom_html", "name", "type"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "contract_version": dict(type="int"),
    "custom_html": dict(type="str"),
    "name": dict(type="str"),
    "type": dict(type="str", choices=["identity_denied", "forbidden", "login", "interstitial"]),
    "match_on": dict(
        type="list", elements="str", choices=["contract_version", "custom_html", "name", "type"], default=["name"]
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=CustomPage)


if __name__ == "__main__":
    main()
