#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: email_routing_settings
short_description: Configure Cloudflare Email Routing settings
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Changes the Email Routing settings of a zone.
  - Turn on Email Routing with M(talorh.cloudflare.email_routing_dns).
extends_documentation_fragment:
  - talorh.cloudflare.auth
  - talorh.cloudflare.attributes
options:
  zone_id:
    description:
      - The ID or name of the zone.
      - If you leave it out, the module uses the E(CLOUDFLARE_ZONE_ID) environment variable.
    type: str
    required: true
  support_subaddress:
    description:
      - Whether an address also gets mail sent to it with a plus sign, such as V(sales+news@example.com).
      - Required.
    type: bool
notes:
  - The API token needs the C(Zone Settings Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for Email Routing settings
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/email-service/configuration/email-routing-addresses/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Accept addresses with a plus sign
  talorh.cloudflare.email_routing_settings:
    zone_id: example.com
    support_subaddress: true
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - The settings after the module ran.
  returned: success
  type: dict
  contains:
    created:
      description:
        - The date and time the settings have been created.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-02T02:20:00Z'
    enabled:
      description:
        - State of the zone settings for Email Routing.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    id:
      description:
        - Email Routing settings identifier.
      returned: when Cloudflare returns it
      type: str
      sample: 75610dab9e69410a82cf7e400a09ecec
    modified:
      description:
        - The date and time the settings have been modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-02T02:20:00Z'
    name:
      description:
        - Domain of your zone.
      returned: when Cloudflare returns it
      type: str
      sample: example.net
    skip_wizard:
      description:
        - Flag to check if the user skipped the configuration wizard.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    status:
      description:
        - Show the state of your account, and the type or configuration error.
      returned: when Cloudflare returns it
      type: str
      sample: ready
    support_subaddress:
      description:
        - Whether an address also gets mail sent to it with a plus sign, such as V(sales+news@example.com).
      returned: when Cloudflare returns it
      type: bool
      sample: true
    tag:
      description:
        - Email Routing settings tag. (Deprecated, replaced by Email Routing settings identifier).
      returned: when Cloudflare returns it
      type: str
      sample: 75610dab9e69410a82cf7e400a09ecec
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "email_routing_settings",
    "fields": {"support_subaddress": {}},
    "create": ["PATCH", "/zones/{zone_id}/email/routing"],
    "read": ["GET", "/zones/{zone_id}/email/routing"],
    "update": ["PATCH", "/zones/{zone_id}/email/routing"],
    "required": ["support_subaddress"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "support_subaddress": dict(type="bool"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
