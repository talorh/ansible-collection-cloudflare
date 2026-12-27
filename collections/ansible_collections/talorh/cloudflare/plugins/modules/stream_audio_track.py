#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: stream_audio_track
short_description: Manage Cloudflare Stream audio tracks
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Adds audio tracks to a video, such as another language.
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
      - The ID of an existing audio track.
      - You only need it to change O(label), or when more than one object matches O(match_on).
    type: str
  identifier:
    description:
      - The ID of the video.
    type: str
    required: true
  default:
    description:
      - Denotes whether the audio track will be played by default in a player.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  label:
    description:
      - The name of the track.
      - Required when the object doesn't exist yet.
    type: str
  url:
    description:
      - The address to copy the audio from. Only used when the track doesn't exist yet.
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing audio track when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - label
    default:
      - label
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
      - Whether the audio track should exist.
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
  - name: Cloudflare documentation for Stream audio tracks
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/stream/edit-videos/adding-additional-audio-tracks/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Add the French audio track
  talorh.cloudflare.stream_audio_track:
    account_id: Example Bank
    identifier: '{{ product_tour.id }}'
    label: French
    url: https://media.example.com/product-tour-fr.mp3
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
    audio:
      description:
        - Array of audio tracks for the video.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        default:
          description:
            - Denotes whether the audio track will be played by default in a player.
          returned: when Cloudflare returns it
          type: bool
        label:
          description:
            - A string to uniquely identify the track amongst other audio track labels for the specified
              video.
          returned: when Cloudflare returns it
          type: str
        status:
          description:
            - Specifies the processing status of the video.
          returned: when Cloudflare returns it
          type: str
        uid:
          description:
            - A Cloudflare-generated unique identifier for a media item.
          returned: when Cloudflare returns it
          type: str
    default:
      description:
        - Denotes whether the audio track will be played by default in a player.
      returned: when Cloudflare returns it
      type: bool
    label:
      description:
        - The name of the track.
      returned: when Cloudflare returns it
      type: str
      sample: director commentary
    status:
      description:
        - Specifies the processing status of the video.
      returned: when Cloudflare returns it
      type: str
    uid:
      description:
        - A Cloudflare-generated unique identifier for a media item.
      returned: when Cloudflare returns it
      type: str
      sample: ea95132c15732412d22c1476fa83f27a
    url:
      description:
        - The address to copy the audio from. Only used when the track doesn't exist yet.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.media import AudioTrack
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "stream_audio_track",
    "fields": {"default": {"hidden": True}, "label": {"hidden": True}},
    "create": ["POST", "/accounts/{account_id}/stream/{identifier}/audio/copy"],
    "update": ["PATCH", "/accounts/{account_id}/stream/{identifier}/audio/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/stream/{identifier}/audio/{id}"],
    "list": "/accounts/{account_id}/stream/{identifier}/audio",
    "id": "uid",
    "match": ["label"],
    "required": ["label", "url"],
    "defaults": {"default": False},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "identifier": dict(type="str", required=True),
    "default": dict(type="bool"),
    "label": dict(type="str"),
    "url": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["label"], default=["label"]),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=AudioTrack)


if __name__ == "__main__":
    main()
