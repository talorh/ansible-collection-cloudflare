#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: organization_profile
short_description: Configure Cloudflare organization profiles
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Changes the contact details of an organization.
extends_documentation_fragment:
  - talorh.cloudflare.auth
  - talorh.cloudflare.attributes
options:
  organization_id:
    description:
      - The organization ID.
    type: str
    required: true
  business_address:
    description:
      - The business address.
    type: str
  business_email:
    description:
      - The business email.
    type: str
  business_name:
    description:
      - The business name.
    type: str
  business_phone:
    description:
      - The business phone.
    type: str
  external_metadata:
    description:
      - The external metadata.
    type: str
notes:
  - Available on these zone plans - Enterprise.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for organization profiles
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/fundamentals/organizations/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Update the contact email
  talorh.cloudflare.organization_profile:
    organization_id: a7b9c3d2e8f4e2f1a1b2c3d4e5f60718
    business_name: Example Bank
    business_email: cloud@example.com
    business_phone: '+61255500100'
    business_address: 1 Example St Sydney
    external_metadata: ''
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - The settings after the module ran.
  returned: success
  type: dict
  contains:
    business_address:
      description:
        - The business address.
      returned: when Cloudflare returns it
      type: str
    business_email:
      description:
        - The business email.
      returned: when Cloudflare returns it
      type: str
    business_name:
      description:
        - The business name.
      returned: when Cloudflare returns it
      type: str
    business_phone:
      description:
        - The business phone.
      returned: when Cloudflare returns it
      type: str
    external_metadata:
      description:
        - The external metadata.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module

DEFINITION = {
    "name": "organization_profile",
    "fields": {
        "business_address": {},
        "business_email": {},
        "business_name": {},
        "business_phone": {},
        "external_metadata": {},
    },
    "create": ["PUT", "/organizations/{organization_id}/profile"],
    "read": ["GET", "/organizations/{organization_id}/profile"],
    "update": ["PUT", "/organizations/{organization_id}/profile"],
}

ARGUMENT_SPEC = {
    "organization_id": dict(type="str", required=True),
    "business_address": dict(type="str"),
    "business_email": dict(type="str"),
    "business_name": dict(type="str"),
    "business_phone": dict(type="str"),
    "external_metadata": dict(type="str"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
