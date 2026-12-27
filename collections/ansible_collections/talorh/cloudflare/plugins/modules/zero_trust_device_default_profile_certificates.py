#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_device_default_profile_certificates
short_description: Configure Cloudflare client certificates for devices
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Gives every device with the Cloudflare One Client a client certificate for a zone.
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
  enabled:
    description:
      - Whether devices get a client certificate.
      - Required.
    type: bool
notes:
  - The API token needs the C(SSL and Certificates Write) permission.
  - Available on these zone plans - Enterprise.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for client certificates for devices
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/user-side-certificates/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Give devices a client certificate
  talorh.cloudflare.zero_trust_device_default_profile_certificates:
    zone_id: example.com
    enabled: true
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - The settings after the module ran.
  returned: success
  type: dict
  contains:
    enabled:
      description:
        - Whether devices get a client certificate.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    zone_id:
      description:
        - The zone ID.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_device_default_profile_certificates",
    "fields": {"enabled": {}},
    "create": ["PATCH", "/zones/{zone_id}/devices/policy/certificates"],
    "read": ["GET", "/zones/{zone_id}/devices/policy/certificates"],
    "update": ["PATCH", "/zones/{zone_id}/devices/policy/certificates"],
    "required": ["enabled"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "enabled": dict(type="bool"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
