#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: image
short_description: Manage Cloudflare images
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Uploads pictures to Cloudflare Images and manages who can see them.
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
  creator:
    description:
      - Can set the creator field with an internal user ID.
    type: str
  id:
    description:
      - The ID of the image. You choose it, and it can look like a path, such as V(products/shoe.jpg).
    type: str
    required: true
  metadata:
    description:
      - Your own data about the image.
    type: dict
  require_signed_urls:
    description:
      - Indicates whether the image requires a signature token for the access.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  url:
    description:
      - The address to copy the picture from.
    type: str
  src:
    description:
      - The path of the picture. Set this or O(url) to upload it.
    type: path
  state:
    description:
      - Whether the image should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The module doesn't notice when only the picture changes. Upload the new picture with a new O(id).
  - The API token needs the C(Images Write) permission.
seealso:
  - name: Cloudflare documentation for images
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/images/storage/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Upload a product picture
  talorh.cloudflare.image:
    account_id: Example Bank
    id: products/shoe.jpg
    src: '{{ playbook_dir }}/files/shoe.jpg'
    metadata:
      team: shop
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
    creator:
      description:
        - Can set the creator field with an internal user ID.
      returned: when Cloudflare returns it
      type: str
      sample: 107b9558-dd06-4bbd-5fef-9c2c16bb7900
    filename:
      description:
        - Image file name.
      returned: when Cloudflare returns it
      type: str
      sample: logo.png
    id:
      description:
        - The ID of the image. You choose it, and it can look like a path, such as V(products/shoe.jpg).
      returned: when Cloudflare returns it
      type: str
      sample: 107b9558-dd06-4bbd-5fef-9c2c16bb7900
    meta:
      description:
        - User modifiable key-value store. Can be used for keeping references to another system of record for
          managing images. Metadata must not exceed 1024 bytes.
      returned: when Cloudflare returns it
      type: str
    metadata:
      description:
        - Your own data about the image.
      returned: when Cloudflare returns it
      type: dict
    require_signed_urls:
      description:
        - Indicates whether the image requires a signature token for the access.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    uploaded:
      description:
        - When the media item was uploaded.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-02T02:20:00.123Z'
    url:
      description:
        - The address to copy the picture from.
      returned: when Cloudflare returns it
      type: str
    variants:
      description:
        - Object specifying available variants for an image.
      returned: when Cloudflare returns it
      type: list
      elements: str
    src:
      description:
        - The path of the picture. Set this or V(url) to upload it.
      returned: when Cloudflare returns it
      type: path
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.media import Image
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "image",
    "fields": {"creator": {}, "id": {}, "metadata": {}, "require_signed_urls": {"wire": "requireSignedURLs"}},
    "create": ["POST", "/accounts/{account_id}/images/v1"],
    "read": ["GET", "/accounts/{account_id}/images/v1/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/images/v1/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/images/v1/{id}"],
    "list": "/accounts/{account_id}/images/v1",
    "defaults": {"requireSignedURLs": False},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "creator": dict(type="str"),
    "id": dict(type="str", required=True),
    "metadata": dict(type="dict"),
    "require_signed_urls": dict(type="bool"),
    "url": dict(type="str"),
    "src": dict(type="path"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=Image)


if __name__ == "__main__":
    main()
