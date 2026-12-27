#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zone_hold
short_description: Manage Cloudflare zone holds
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Stops anyone else from adding your domain to another Cloudflare account.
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
  hold_after:
    description:
      - Pause the hold until this time, such as V(2027-01-31T15:56:36Z).
    type: str
  include_subdomains:
    description:
      - Whether the hold also covers subdomains and domains that belong to SSL for SaaS.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  state:
    description:
      - Whether the zone hold should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Zone Write) permission.
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for zone holds
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/fundamentals/account/account-security/zone-holds/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Hold the domain and its subdomains
  talorh.cloudflare.zone_hold:
    zone_id: example.com
    include_subdomains: true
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
    hold:
      description:
        - The hold.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    hold_after:
      description:
        - Pause the hold until this time, such as V(2027-01-31T15:56:36Z).
      returned: when Cloudflare returns it
      type: str
      sample: '2023-01-31T15:56:36+00:00'
    include_subdomains:
      description:
        - Whether the hold also covers subdomains and domains that belong to SSL for SaaS.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.accounts import ZoneHold
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "zone_hold",
    "fields": {"hold_after": {}, "include_subdomains": {}},
    "create": ["POST", "/zones/{zone_id}/hold"],
    "read": ["GET", "/zones/{zone_id}/hold"],
    "update": ["PATCH", "/zones/{zone_id}/hold"],
    "delete": ["DELETE", "/zones/{zone_id}/hold"],
    "defaults": {"include_subdomains": False},
    "gone": {"hold": [False]},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "hold_after": dict(type="str"),
    "include_subdomains": dict(type="bool"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=ZoneHold)


if __name__ == "__main__":
    main()
