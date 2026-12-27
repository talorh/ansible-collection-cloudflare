#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: stream_watermark
short_description: Manage Cloudflare Stream watermarks
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Saves a picture to put on videos.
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
      - The ID of an existing watermark.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  name:
    description:
      - The name of the watermark.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  opacity:
    description:
      - The translucency of the image. A value of V(0.0) makes the image completely transparent, and V(1.0)
        makes the image completely opaque. Note that if the image is already semi-transparent, setting this to
        V(1.0) will not make the image completely opaque.
      - Can't be changed on an existing object. See O(recreate).
    type: float
  padding:
    description:
      - The whitespace between the adjacent edges (determined by position) of the video and the image. V(0.0)
        indicates no padding, and V(1.0) indicates a fully padded video width or length, as determined by the
        algorithm.
      - Cloudflare uses V(0.05) if you never set it.
      - Can't be changed on an existing object. See O(recreate).
    type: float
  position:
    description:
      - 'The location of the image. Valid positions are: V(upperRight), V(upperLeft), V(lowerLeft),
        V(lowerRight), and V(center). Note that V(center) ignores the O(padding) parameter.'
      - Can't be changed on an existing object. See O(recreate).
    type: str
  scale:
    description:
      - The size of the image relative to the overall size of the video. This parameter will adapt to
        horizontal and vertical videos automatically. V(0.0) indicates no scaling (use the size of the image
        as-is), and V(1.0)fills the entire video.
      - Cloudflare uses V(0.15) if you never set it.
      - Can't be changed on an existing object. See O(recreate).
    type: float
  url:
    description:
      - The address to copy the picture from. Set this or O(src) to create a watermark.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  src:
    description:
      - The path of a PNG file to upload. The module doesn't notice when only the picture changes.
    type: path
  match_on:
    description:
      - The options that identify an existing watermark when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
      - opacity
      - padding
      - position
      - scale
    default:
      - name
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
      - Whether the watermark should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Stream Write) permission.
seealso:
  - name: Cloudflare documentation for Stream watermarks
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/stream/edit-videos/applying-watermarks/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Save our logo as a watermark
  talorh.cloudflare.stream_watermark:
    account_id: Example Bank
    name: Logo
    src: '{{ playbook_dir }}/files/logo.png'
    position: lowerRight
    scale: 0.1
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
        - The account identifier tag.
      returned: when Cloudflare returns it
      type: str
    created:
      description:
        - The date and a time a watermark profile was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-02T02:20:00Z'
    downloaded_from:
      description:
        - The source URL for a downloaded image. If the watermark profile was created via direct upload, this
          field is null.
      returned: when Cloudflare returns it
      type: str
      sample: https://company.com/logo.png
    height:
      description:
        - The height of the image in pixels.
      returned: when Cloudflare returns it
      type: int
    name:
      description:
        - The name of the watermark.
      returned: when Cloudflare returns it
      type: str
      sample: Marketing Videos
    opacity:
      description:
        - The translucency of the image. A value of V(0.0) makes the image completely transparent, and V(1.0)
          makes the image completely opaque. Note that if the image is already semi-transparent, setting this
          to V(1.0) will not make the image completely opaque.
      returned: when Cloudflare returns it
      type: float
      sample: 0.75
    padding:
      description:
        - The whitespace between the adjacent edges (determined by position) of the video and the image.
          V(0.0) indicates no padding, and V(1.0) indicates a fully padded video width or length, as
          determined by the algorithm.
      returned: when Cloudflare returns it
      type: float
      sample: 0.1
    position:
      description:
        - 'The location of the image. Valid positions are: V(upperRight), V(upperLeft), V(lowerLeft),
          V(lowerRight), and V(center). Note that V(center) ignores the V(padding) parameter.'
      returned: when Cloudflare returns it
      type: str
      sample: center
    scale:
      description:
        - The size of the image relative to the overall size of the video. This parameter will adapt to
          horizontal and vertical videos automatically. V(0.0) indicates no scaling (use the size of the image
          as-is), and V(1.0)fills the entire video.
      returned: when Cloudflare returns it
      type: float
      sample: 0.1
    size:
      description:
        - The size of the image in bytes.
      returned: when Cloudflare returns it
      type: float
      sample: 29472
    uid:
      description:
        - The unique identifier for a watermark profile.
      returned: when Cloudflare returns it
      type: str
      sample: ea95132c15732412d22c1476fa83f27a
    url:
      description:
        - The address to copy the picture from. Set this or V(src) to create a watermark.
      returned: when Cloudflare returns it
      type: str
    width:
      description:
        - The width of the image in pixels.
      returned: when Cloudflare returns it
      type: int
    src:
      description:
        - The path of a PNG file to upload. The module doesn't notice when only the picture changes.
      returned: when Cloudflare returns it
      type: path
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.media import Watermark
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "stream_watermark",
    "fields": {"name": {}, "opacity": {}, "padding": {}, "position": {}, "scale": {}, "url": {"hidden": True}},
    "create": ["POST", "/accounts/{account_id}/stream/watermarks"],
    "read": ["GET", "/accounts/{account_id}/stream/watermarks/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/stream/watermarks/{id}"],
    "list": "/accounts/{account_id}/stream/watermarks",
    "id": "uid",
    "match": ["name"],
    "required": ["name"],
    "immutable": ["name", "opacity", "padding", "position", "scale", "url"],
    "defaults": {"opacity": 1, "padding": 0.05, "position": "upperRight", "scale": 0.15},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "name": dict(type="str"),
    "opacity": dict(type="float"),
    "padding": dict(type="float"),
    "position": dict(type="str"),
    "scale": dict(type="float"),
    "url": dict(type="str"),
    "src": dict(type="path"),
    "match_on": dict(
        type="list", elements="str", choices=["name", "opacity", "padding", "position", "scale"], default=["name"]
    ),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=Watermark)


if __name__ == "__main__":
    main()
