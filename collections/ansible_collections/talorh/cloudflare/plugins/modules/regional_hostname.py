#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: regional_hostname
short_description: Manage Cloudflare regional hostnames
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Makes sure that HTTPS traffic for a hostname is only decrypted in one region (Regional Services).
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
  hostname:
    description:
      - The hostname. A wildcard covers one level.
    type: str
    required: true
  region_key:
    description:
      - The region, such as V(eu), V(au) or V(isoeu).
      - Required when the object doesn't exist yet.
    type: str
  routing:
    description:
      - How traffic reaches the region.
      - Cloudflare uses V(dns) if you never set it.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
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
      - Whether the regional hostname should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(DNS Write) permission.
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for regional hostnames
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/data-localization/regional-services/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Only decrypt payment traffic in Australia
  talorh.cloudflare.regional_hostname:
    zone_id: example.com
    hostname: payments.example.com
    region_key: au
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
    created_on:
      description:
        - When the regional hostname was created.
      returned: when Cloudflare returns it
      type: str
    hostname:
      description:
        - The hostname. A wildcard covers one level.
      returned: when Cloudflare returns it
      type: str
      sample: foo.example.com
    region_key:
      description:
        - The region, such as V(eu), V(au) or V(isoeu).
      returned: when Cloudflare returns it
      type: str
      sample: ca
    routing:
      description:
        - How traffic reaches the region.
      returned: when Cloudflare returns it
      type: str
      sample: dns
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "regional_hostname",
    "fields": {"region_key": {}, "routing": {"hidden": True}, "hostname": {}},
    "create": ["POST", "/zones/{zone_id}/addressing/regional_hostnames"],
    "read": ["GET", "/zones/{zone_id}/addressing/regional_hostnames/{hostname}"],
    "update": ["PATCH", "/zones/{zone_id}/addressing/regional_hostnames/{hostname}"],
    "delete": ["DELETE", "/zones/{zone_id}/addressing/regional_hostnames/{hostname}"],
    "required": ["region_key"],
    "immutable": ["routing"],
    "defaults": {"routing": "dns"},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "hostname": dict(type="str", required=True),
    "region_key": dict(type="str", no_log=False),
    "routing": dict(type="str"),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
