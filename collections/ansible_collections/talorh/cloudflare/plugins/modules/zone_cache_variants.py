#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zone_cache_variants
short_description: Manage Cloudflare Vary for Images
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Keeps a separate cached copy of an image for each format your origin can send.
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
      - The formats your origin can send for each file extension.
      - Required when the object doesn't exist yet.
    type: dict
    suboptions:
      avif:
        description:
          - List of strings with the MIME types of all the variants that should be served for avif.
        type: list
        elements: str
      bmp:
        description:
          - List of strings with the MIME types of all the variants that should be served for bmp.
        type: list
        elements: str
      gif:
        description:
          - List of strings with the MIME types of all the variants that should be served for gif.
        type: list
        elements: str
      jp2:
        description:
          - List of strings with the MIME types of all the variants that should be served for jp2.
        type: list
        elements: str
      jpeg:
        description:
          - List of strings with the MIME types of all the variants that should be served for jpeg.
        type: list
        elements: str
      jpg:
        description:
          - List of strings with the MIME types of all the variants that should be served for jpg.
        type: list
        elements: str
      jpg2:
        description:
          - List of strings with the MIME types of all the variants that should be served for jpg2.
        type: list
        elements: str
      png:
        description:
          - List of strings with the MIME types of all the variants that should be served for png.
        type: list
        elements: str
      tif:
        description:
          - List of strings with the MIME types of all the variants that should be served for tif.
        type: list
        elements: str
      tiff:
        description:
          - List of strings with the MIME types of all the variants that should be served for tiff.
        type: list
        elements: str
      webp:
        description:
          - List of strings with the MIME types of all the variants that should be served for webp.
        type: list
        elements: str
  state:
    description:
      - Whether the Vary for Images setting should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Zone Settings Write) permission.
  - Available on these zone plans - Pro, Business, Enterprise.
seealso:
  - name: Cloudflare documentation for Vary for Images
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cache/advanced-configuration/vary-for-images/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Cache WebP and AVIF copies of JPEG images
  talorh.cloudflare.zone_cache_variants:
    zone_id: example.com
    value:
      jpeg:
        - image/webp
        - image/avif
      jpg:
        - image/webp
        - image/avif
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
        - The formats your origin can send for each file extension.
      returned: when Cloudflare returns it
      type: dict
      contains:
        avif:
          description:
            - List of strings with the MIME types of all the variants that should be served for avif.
          returned: when Cloudflare returns it
          type: list
          elements: str
        bmp:
          description:
            - List of strings with the MIME types of all the variants that should be served for bmp.
          returned: when Cloudflare returns it
          type: list
          elements: str
        gif:
          description:
            - List of strings with the MIME types of all the variants that should be served for gif.
          returned: when Cloudflare returns it
          type: list
          elements: str
        jp2:
          description:
            - List of strings with the MIME types of all the variants that should be served for jp2.
          returned: when Cloudflare returns it
          type: list
          elements: str
        jpeg:
          description:
            - List of strings with the MIME types of all the variants that should be served for jpeg.
          returned: when Cloudflare returns it
          type: list
          elements: str
        jpg:
          description:
            - List of strings with the MIME types of all the variants that should be served for jpg.
          returned: when Cloudflare returns it
          type: list
          elements: str
        jpg2:
          description:
            - List of strings with the MIME types of all the variants that should be served for jpg2.
          returned: when Cloudflare returns it
          type: list
          elements: str
        png:
          description:
            - List of strings with the MIME types of all the variants that should be served for png.
          returned: when Cloudflare returns it
          type: list
          elements: str
        tif:
          description:
            - List of strings with the MIME types of all the variants that should be served for tif.
          returned: when Cloudflare returns it
          type: list
          elements: str
        tiff:
          description:
            - List of strings with the MIME types of all the variants that should be served for tiff.
          returned: when Cloudflare returns it
          type: list
          elements: str
        webp:
          description:
            - List of strings with the MIME types of all the variants that should be served for webp.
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
    "name": "zone_cache_variants",
    "fields": {
        "value": {
            "replace": True,
            "fields": {
                "avif": {},
                "bmp": {},
                "gif": {},
                "jp2": {},
                "jpeg": {},
                "jpg": {},
                "jpg2": {},
                "png": {},
                "tif": {},
                "tiff": {},
                "webp": {},
            },
        }
    },
    "create": ["PATCH", "/zones/{zone_id}/cache/variants"],
    "read": ["GET", "/zones/{zone_id}/cache/variants"],
    "update": ["PATCH", "/zones/{zone_id}/cache/variants"],
    "delete": ["DELETE", "/zones/{zone_id}/cache/variants"],
    "required": ["value"],
    "missing": [1135],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "value": dict(
        type="dict",
        options={
            "avif": dict(type="list", elements="str"),
            "bmp": dict(type="list", elements="str"),
            "gif": dict(type="list", elements="str"),
            "jp2": dict(type="list", elements="str"),
            "jpeg": dict(type="list", elements="str"),
            "jpg": dict(type="list", elements="str"),
            "jpg2": dict(type="list", elements="str"),
            "png": dict(type="list", elements="str"),
            "tif": dict(type="list", elements="str"),
            "tiff": dict(type="list", elements="str"),
            "webp": dict(type="list", elements="str"),
        },
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
