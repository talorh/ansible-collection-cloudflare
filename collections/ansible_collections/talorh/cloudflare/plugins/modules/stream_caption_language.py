#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: stream_caption_language
short_description: Manage Cloudflare Stream captions
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Uploads captions for a video, or asks Cloudflare to write them.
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
  identifier:
    description:
      - The ID of the video.
    type: str
    required: true
  language:
    description:
      - The language as a BCP 47 tag, such as V(en) or V(pt-br).
    type: str
    required: true
  src:
    description:
      - The path of a WebVTT file. Leave it out to have Cloudflare write the captions.
    type: path
  state:
    description:
      - Whether the caption file should exist.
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
  - name: Cloudflare documentation for Stream captions
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/stream/edit-videos/adding-captions/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Upload English captions
  talorh.cloudflare.stream_caption_language:
    account_id: Example Bank
    identifier: '{{ product_tour.id }}'
    language: en
    src: '{{ playbook_dir }}/files/product-tour.en.vtt'
    state: present
- name: Let Cloudflare write German captions
  talorh.cloudflare.stream_caption_language:
    account_id: Example Bank
    identifier: '{{ product_tour.id }}'
    language: de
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
        - Identifier.
      returned: when Cloudflare returns it
      type: str
    generated:
      description:
        - Whether the caption was generated via AI.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    label:
      description:
        - The language label displayed in the native language to users.
      returned: when Cloudflare returns it
      type: str
      sample: Türkçe
    status:
      description:
        - The status of a generated caption.
      returned: when Cloudflare returns it
      type: str
    src:
      description:
        - The path of a WebVTT file. Leave it out to have Cloudflare write the captions.
      returned: when Cloudflare returns it
      type: path
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.media import Captions
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "stream_caption_language",
    "fields": {},
    "create": ["POST", "/accounts/{account_id}/stream/{identifier}/captions/{language}/generate"],
    "read": ["GET", "/accounts/{account_id}/stream/{identifier}/captions/{language}"],
    "update": ["PUT", "/accounts/{account_id}/stream/{identifier}/captions/{language}"],
    "delete": ["DELETE", "/accounts/{account_id}/stream/{identifier}/captions/{language}"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "identifier": dict(type="str", required=True),
    "language": dict(type="str", required=True),
    "src": dict(type="path"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=Captions)


if __name__ == "__main__":
    main()
