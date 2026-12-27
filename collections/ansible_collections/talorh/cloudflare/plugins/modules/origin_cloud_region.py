#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: origin_cloud_region
short_description: Manage Cloudflare origin cloud regions
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Tells Smart Tiered Cache which cloud region an anycast or private origin address is really in.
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
  origin_ip:
    description:
      - The address of the origin.
    type: str
    required: true
  region:
    description:
      - The name of the region, as the cloud provider writes it.
      - Required when the object doesn't exist yet.
    type: str
  vendor:
    description:
      - The cloud provider.
      - Required when the object doesn't exist yet.
    type: str
    choices:
      - aws
      - azure
      - gcp
      - oci
  state:
    description:
      - Whether the origin cloud region should exist.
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
  - name: Cloudflare documentation for origin cloud regions
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cache/how-to/tiered-cache/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Say where the origin is
  talorh.cloudflare.origin_cloud_region:
    zone_id: example.com
    origin_ip: 192.0.2.10
    vendor: aws
    region: ap-southeast-2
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
    modified_on:
      description:
        - Time this mapping was last modified.
      returned: when Cloudflare returns it
      type: str
    origin_ip:
      description:
        - The address of the origin.
      returned: when Cloudflare returns it
      type: str
      sample: 192.0.2.1
    region:
      description:
        - The name of the region, as the cloud provider writes it.
      returned: when Cloudflare returns it
      type: str
      sample: us-east-1
    vendor:
      description:
        - The cloud provider.
      returned: when Cloudflare returns it
      type: str
      sample: aws
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "origin_cloud_region",
    "fields": {"region": {}, "vendor": {"nocase": True}, "origin_ip": {}},
    "create": ["PUT", "/zones/{zone_id}/origin/cloud_regions/{origin_ip}"],
    "read": ["GET", "/zones/{zone_id}/origin/cloud_regions/{origin_ip}"],
    "update": ["PUT", "/zones/{zone_id}/origin/cloud_regions/{origin_ip}"],
    "delete": ["DELETE", "/zones/{zone_id}/origin/cloud_regions/{origin_ip}"],
    "required": ["region", "vendor"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "origin_ip": dict(type="str", required=True),
    "region": dict(type="str"),
    "vendor": dict(type="str", choices=["aws", "azure", "gcp", "oci"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
