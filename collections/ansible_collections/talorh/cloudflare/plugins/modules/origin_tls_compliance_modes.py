#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: origin_tls_compliance_modes
short_description: Manage Cloudflare origin TLS compliance modes
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Limits the key exchanges Cloudflare uses with your origin to ones that meet a standard, such as FIPS or
    post-quantum.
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
  value:
    description:
      - The standards to follow. An empty list has no limits.
      - Required when the object doesn't exist yet.
    type: list
    elements: str
  state:
    description:
      - Whether the origin TLS compliance setting should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Zone Settings Write) permission.
seealso:
  - name: Cloudflare documentation for origin TLS compliance modes
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-to-origin/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Only use FIPS-approved key exchanges to the origin
  talorh.cloudflare.origin_tls_compliance_modes:
    zone_id: example.com
    value:
      - fips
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
    editable:
      description:
        - Whether the setting is editable.
      returned: when Cloudflare returns it
      type: bool
    modified_on:
      description:
        - Last time this setting was modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    value:
      description:
        - The standards to follow. An empty list has no limits.
      returned: when Cloudflare returns it
      type: list
      elements: str
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "origin_tls_compliance_modes",
    "fields": {"value": {"unordered": True}},
    "create": ["PUT", "/zones/{zone_id}/settings/origin_tls_compliance_modes"],
    "read": ["GET", "/zones/{zone_id}/settings/origin_tls_compliance_modes"],
    "update": ["PUT", "/zones/{zone_id}/settings/origin_tls_compliance_modes"],
    "delete": ["DELETE", "/zones/{zone_id}/settings/origin_tls_compliance_modes"],
    "required": ["value"],
    "gone": {"value": [[]]},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "value": dict(type="list", elements="str"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
