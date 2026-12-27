#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: image_variant
short_description: Manage Cloudflare image variants
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Defines the sizes that Cloudflare Images serves.
extends_documentation_fragment:
  - talorh.cloudflare.auth
  - talorh.cloudflare.attributes
options:
  account_id:
    description:
      - The ID or name of the account.
      - If you leave it out, the module uses the E(CLOUDFLARE_ACCOUNT_ID) environment variable.
    type: str
    required: true
  id:
    description:
      - The name of the variant. Use only letters and numbers.
    type: str
    required: true
  never_require_signed_urls:
    description:
      - Indicates whether the variant can access an image without a signature, regardless of image access
        control.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  options:
    description:
      - Allows you to define image resizing sizes for different use cases.
      - Required when the object doesn't exist yet.
    type: dict
    suboptions:
      fit:
        description:
          - The fit property describes how the width and height dimensions should be interpreted.
        type: str
        choices:
          - scale-down
          - contain
          - cover
          - crop
          - pad
        required: true
      height:
        description:
          - Maximum height in image pixels.
        type: float
        required: true
      metadata:
        description:
          - What EXIF data should be preserved in the output image.
        type: str
        choices:
          - keep
          - copyright
          - none
        required: true
      width:
        description:
          - Maximum width in image pixels.
        type: float
        required: true
  state:
    description:
      - Whether the image variant should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Images Write) permission.
seealso:
  - name: Cloudflare documentation for image variants
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/images/storage/manage-images/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Define a thumbnail size
  talorh.cloudflare.image_variant:
    account_id: Example Bank
    id: thumbnail
    options:
      fit: cover
      width: 200
      height: 200
      metadata: none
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
    account_id:
      description:
        - Account identifier tag.
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - The name of the variant. Use only letters and numbers.
      returned: when Cloudflare returns it
      type: str
    never_require_signed_urls:
      description:
        - Indicates whether the variant can access an image without a signature, regardless of image access
          control.
      returned: when Cloudflare returns it
      type: bool
    options:
      description:
        - Allows you to define image resizing sizes for different use cases.
      returned: when Cloudflare returns it
      type: dict
      contains:
        fit:
          description:
            - The fit property describes how the width and height dimensions should be interpreted.
          returned: when Cloudflare returns it
          type: str
        height:
          description:
            - Maximum height in image pixels.
          returned: when Cloudflare returns it
          type: float
        metadata:
          description:
            - What EXIF data should be preserved in the output image.
          returned: when Cloudflare returns it
          type: str
        width:
          description:
            - Maximum width in image pixels.
          returned: when Cloudflare returns it
          type: float
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.media import ImageVariant
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "image_variant",
    "fields": {
        "id": {},
        "never_require_signed_urls": {"wire": "neverRequireSignedURLs"},
        "options": {"fields": {"fit": {"nocase": True}, "height": {}, "metadata": {"nocase": True}, "width": {}}},
    },
    "create": ["POST", "/accounts/{account_id}/images/v1/variants"],
    "read": ["GET", "/accounts/{account_id}/images/v1/variants/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/images/v1/variants/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/images/v1/variants/{id}"],
    "required": ["options"],
    "defaults": {"neverRequireSignedURLs": False},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str", required=True),
    "never_require_signed_urls": dict(type="bool"),
    "options": dict(
        type="dict",
        options={
            "fit": dict(type="str", choices=["scale-down", "contain", "cover", "crop", "pad"], required=True),
            "height": dict(type="float", required=True),
            "metadata": dict(type="str", choices=["keep", "copyright", "none"], required=True),
            "width": dict(type="float", required=True),
        },
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=ImageVariant)


if __name__ == "__main__":
    main()
