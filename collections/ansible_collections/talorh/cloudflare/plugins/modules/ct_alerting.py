#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: ct_alerting
short_description: Configure Cloudflare Certificate Transparency alerts
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Emails you when a certificate authority issues a certificate for your domain.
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
  emails:
    description:
      - Who to email. Needs a Business or Enterprise plan. Other plans email the account owner.
    type: list
    elements: str
  enabled:
    description:
      - Whether CT alerting is enabled for the zone.
      - Required.
    type: bool
notes:
  - The API token needs the C(SSL and Certificates Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for Certificate Transparency alerts
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/ssl/edge-certificates/additional-options/certificate-transparency-monitoring/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Tell the security team about new certificates
  talorh.cloudflare.ct_alerting:
    zone_id: example.com
    enabled: true
    emails:
      - security@example.com
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - The settings after the module ran.
  returned: success
  type: dict
  contains:
    emails:
      description:
        - Who to email. Needs a Business or Enterprise plan. Other plans email the account owner.
      returned: when Cloudflare returns it
      type: list
      elements: str
    enabled:
      description:
        - Whether CT alerting is enabled for the zone.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "ct_alerting",
    "fields": {"emails": {"unordered": True}, "enabled": {}},
    "create": ["PATCH", "/zones/{zone_id}/ct/alerting"],
    "read": ["GET", "/zones/{zone_id}/ct/alerting"],
    "update": ["PATCH", "/zones/{zone_id}/ct/alerting"],
    "required": ["enabled"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "emails": dict(type="list", elements="str"),
    "enabled": dict(type="bool"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
