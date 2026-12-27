#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: user
short_description: Configure Cloudflare user profiles
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Changes the profile of the user whose credentials the module uses.
extends_documentation_fragment:
  - talorh.cloudflare.auth
  - talorh.cloudflare.attributes
options:
  country:
    description:
      - The country in which the user lives.
    type: str
  first_name:
    description:
      - User's first name.
    type: str
  last_name:
    description:
      - User's last name.
    type: str
  telephone:
    description:
      - User's telephone number.
    type: str
  zipcode:
    description:
      - The user's postcode or ZIP code.
    type: str
notes:
  - The API token needs the C(User Details Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for user profiles
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/fundamentals/user-profiles/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Set the name on the automation user
  talorh.cloudflare.user:
    first_name: Ansible
    last_name: Automation
    country: AU
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - The settings after the module ran.
  returned: success
  type: dict
  contains:
    betas:
      description:
        - Lists the betas that the user is participating in.
      returned: when Cloudflare returns it
      type: list
      elements: str
    country:
      description:
        - The country in which the user lives.
      returned: when Cloudflare returns it
      type: str
      sample: US
    email:
      description:
        - Current email address of the user.
      returned: when Cloudflare returns it
      type: str
      sample: alice@example.com
    first_name:
      description:
        - User's first name.
      returned: when Cloudflare returns it
      type: str
      sample: John
    has_business_zones:
      description:
        - Indicates whether user has any business zones.
      returned: when Cloudflare returns it
      type: bool
    has_enterprise_zones:
      description:
        - Indicates whether user has any enterprise zones.
      returned: when Cloudflare returns it
      type: bool
    has_pro_zones:
      description:
        - Indicates whether user has any pro zones.
      returned: when Cloudflare returns it
      type: bool
    id:
      description:
        - Identifier of the user.
      returned: when Cloudflare returns it
      type: str
      sample: 6d7f2f5f5b1d4a0e9081fdc98d432fd1
    last_name:
      description:
        - User's last name.
      returned: when Cloudflare returns it
      type: str
      sample: Appleseed
    organizations:
      description:
        - The organizations.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        id:
          description:
            - Identifier.
          returned: when Cloudflare returns it
          type: str
        name:
          description:
            - Organization name.
          returned: when Cloudflare returns it
          type: str
        permissions:
          description:
            - Access permissions for this User.
          returned: when Cloudflare returns it
          type: list
          elements: str
        roles:
          description:
            - List of roles that a user has within an organization.
          returned: when Cloudflare returns it
          type: list
          elements: str
        status:
          description:
            - Whether the user is a member of the organization or has an invitation pending.
          returned: when Cloudflare returns it
          type: str
    suspended:
      description:
        - Indicates whether user has been suspended.
      returned: when Cloudflare returns it
      type: bool
    telephone:
      description:
        - User's telephone number.
      returned: when Cloudflare returns it
      type: str
      sample: +1 123-123-1234
    two_factor_authentication_enabled:
      description:
        - Indicates whether two-factor authentication is enabled for the user account. Does not apply to API
          authentication.
      returned: when Cloudflare returns it
      type: bool
    two_factor_authentication_locked:
      description:
        - Indicates whether two-factor authentication is required by one of the accounts that the user is a
          member of.
      returned: when Cloudflare returns it
      type: bool
    zipcode:
      description:
        - The user's postcode or ZIP code.
      returned: when Cloudflare returns it
      type: str
      sample: '12345'
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module

DEFINITION = {
    "name": "user",
    "fields": {"country": {}, "first_name": {}, "last_name": {}, "telephone": {}, "zipcode": {}},
    "create": ["PATCH", "/user"],
    "read": ["GET", "/user"],
    "update": ["PATCH", "/user"],
}

ARGUMENT_SPEC = {
    "country": dict(type="str"),
    "first_name": dict(type="str"),
    "last_name": dict(type="str"),
    "telephone": dict(type="str"),
    "zipcode": dict(type="str"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
