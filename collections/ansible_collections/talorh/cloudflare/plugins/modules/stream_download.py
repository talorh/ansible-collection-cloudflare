#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: stream_download
short_description: Manage Cloudflare Stream downloads
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Makes an MP4 file that people can download for a video.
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
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
  state:
    description:
      - Whether the download should exist.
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
  - name: Cloudflare documentation for Stream downloads
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/stream/viewing-videos/download-videos/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Let people download the product tour
  talorh.cloudflare.stream_download:
    account_id: Example Bank
    identifier: '{{ product_tour.id }}'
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
    audio:
      description:
        - The audio-only download. Only present if this download type has been created.
      returned: when Cloudflare returns it
      type: dict
      contains:
        percent_complete:
          description:
            - Indicates the progress as a percentage between 0 and 100.
          returned: when Cloudflare returns it
          type: float
        status:
          description:
            - The status of a generated download.
          returned: when Cloudflare returns it
          type: str
        url:
          description:
            - The URL to access the generated download.
          returned: when Cloudflare returns it
          type: str
    default:
      description:
        - The default video download. Only present if this download type has been created.
      returned: when Cloudflare returns it
      type: dict
      contains:
        percent_complete:
          description:
            - Indicates the progress as a percentage between 0 and 100.
          returned: when Cloudflare returns it
          type: float
        status:
          description:
            - The status of a generated download.
          returned: when Cloudflare returns it
          type: str
        url:
          description:
            - The URL to access the generated download.
          returned: when Cloudflare returns it
          type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "stream_download",
    "fields": {},
    "create": ["POST", "/accounts/{account_id}/stream/{identifier}/downloads"],
    "read": ["GET", "/accounts/{account_id}/stream/{identifier}/downloads"],
    "delete": ["DELETE", "/accounts/{account_id}/stream/{identifier}/downloads"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "identifier": dict(type="str", required=True),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
