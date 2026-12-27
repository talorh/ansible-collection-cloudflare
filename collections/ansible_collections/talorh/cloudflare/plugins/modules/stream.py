#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: stream
short_description: Manage Cloudflare Stream videos
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Copies videos from a web address into Cloudflare Stream and manages their settings.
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
      - The ID of an existing video.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  allowed_origins:
    description:
      - The hostnames that can show the video. An empty list allows every hostname.
    type: list
    elements: str
  creator:
    description:
      - A user-defined identifier for the media creator.
    type: str
  meta:
    description:
      - Your own data about the video.
    type: dict
  public_details:
    description:
      - Public details for the video including title, share link, channel link, and logo.
    type: dict
    suboptions:
      channel_link:
        description:
          - The channel link.
        type: str
      logo:
        description:
          - The logo.
        type: str
      share_link:
        description:
          - The share link.
        type: str
      title:
        description:
          - The title.
        type: str
  require_signed_urls:
    description:
      - Indicates whether the video can be a accessed using the UID. When set to V(true), a signed token must
        be generated with a signing key to view the video.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  scheduled_deletion:
    description:
      - When to delete the video, at least 30 days after it was uploaded.
    type: str
  thumbnail_timestamp_pct:
    description:
      - The timestamp for a thumbnail image calculated as a percentage value of the video's duration. To
        convert from a second-wise timestamp to a percentage, divide the desired timestamp by the total
        duration of the video. If this value is not set, the default thumbnail image is taken from 0s of the
        video.
      - Between 0 and 1.
    type: float
  name:
    description:
      - The name of the video. Cloudflare keeps it in the metadata.
      - Required when the object doesn't exist yet.
    type: str
  url:
    description:
      - The address to copy the video from. Only used when the video doesn't exist yet.
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing video when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - creator
      - name
      - scheduled_deletion
      - thumbnail_timestamp_pct
    default:
      - name
  state:
    description:
      - Whether the video should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - Cloudflare copies and encodes the video after the task has finished. The video can be played when
    C(readyToStream) is true.
  - The API token needs the C(Stream Write) permission.
seealso:
  - name: Cloudflare documentation for Stream videos
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/stream/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Copy the product tour into Stream
  talorh.cloudflare.stream:
    account_id: Example Bank
    name: Product tour
    url: https://media.example.com/product-tour.mp4
    allowed_origins:
      - www.example.com
    require_signed_urls: true
    state: present
  register: product_tour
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
    allowed_origins:
      description:
        - The hostnames that can show the video. An empty list allows every hostname.
      returned: when Cloudflare returns it
      type: list
      elements: str
    clipped_from:
      description:
        - The unique identifier of the source video this video was clipped from.
      returned: when Cloudflare returns it
      type: str
      sample: ea95132c15732412d22c1476fa83f27a
    created:
      description:
        - The date and time the media item was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-02T02:20:00Z'
    creator:
      description:
        - A user-defined identifier for the media creator.
      returned: when Cloudflare returns it
      type: str
      sample: creator-id_abcde12345
    customer_code:
      description:
        - The account's unique customer code.
      returned: when Cloudflare returns it
      type: str
      sample: 3rq1kvg6vb54mjjs
    duration:
      description:
        - The duration of the video in seconds. A value of V(-1) means the duration is unknown. The duration
          becomes available after the upload and before the video is ready.
      returned: when Cloudflare returns it
      type: float
    encoding_mode:
      description:
        - Specifies whether to generate a preview rendition before the standard encoding ladder. V(default)
          generates only the standard encoding ladder. V(previewFirst) generates a preview rendition first.
      returned: when Cloudflare returns it
      type: str
    input:
      description:
        - The input.
      returned: when Cloudflare returns it
      type: dict
      contains:
        height:
          description:
            - The video height in pixels. A value of V(-1) means the height is unknown. The value becomes
              available after the upload and before the video is ready.
          returned: when Cloudflare returns it
          type: int
        width:
          description:
            - The video width in pixels. A value of V(-1) means the width is unknown. The value becomes
              available after the upload and before the video is ready.
          returned: when Cloudflare returns it
          type: int
    live_input:
      description:
        - The live input ID used to upload a video with Stream Live.
      returned: when Cloudflare returns it
      type: str
      sample: fc0a8dc887b16759bfd9ad922230a014
    max_size_bytes:
      description:
        - The maximum size in bytes for the video upload.
      returned: when Cloudflare returns it
      type: int
    meta:
      description:
        - Your own data about the video.
      returned: when Cloudflare returns it
      type: dict
    modified:
      description:
        - The date and time the media item was last modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-02T02:20:00Z'
    playback:
      description:
        - The playback.
      returned: when Cloudflare returns it
      type: dict
      contains:
        dash:
          description:
            - DASH Media Presentation Description for the video.
          returned: when Cloudflare returns it
          type: str
        hls:
          description:
            - The HLS manifest for the video.
          returned: when Cloudflare returns it
          type: str
    preview:
      description:
        - The video's preview page URI. This field is omitted until encoding is complete.
      returned: when Cloudflare returns it
      type: str
      sample: https://customer-m033z5x00ks6nunl.cloudflarestream.com/ea95132c15732412d22c1476fa83f27a/watch
    preview_status:
      description:
        - Reports the current status of preview generation. This value is V(null) when V(encodingMode) is
          V(default).
      returned: when Cloudflare returns it
      type: str
    public_details:
      description:
        - Public details for the video including title, share link, channel link, and logo.
      returned: when Cloudflare returns it
      type: dict
      contains:
        channel_link:
          description:
            - The channel link.
          returned: when Cloudflare returns it
          type: str
        logo:
          description:
            - The logo.
          returned: when Cloudflare returns it
          type: str
        share_link:
          description:
            - The share link.
          returned: when Cloudflare returns it
          type: str
        title:
          description:
            - The title.
          returned: when Cloudflare returns it
          type: str
    ready_to_stream:
      description:
        - Indicates whether the video is playable. The field is empty if the video is not ready for viewing or
          the live stream is still in progress.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    ready_to_stream_at:
      description:
        - Indicates the time at which the video became playable. The field is empty if the video is not ready
          for viewing or the live stream is still in progress.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-02T02:20:00Z'
    require_signed_urls:
      description:
        - Indicates whether the video can be a accessed using the UID. When set to V(true), a signed token
          must be generated with a signing key to view the video.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    scheduled_deletion:
      description:
        - When to delete the video, at least 30 days after it was uploaded.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-02T02:20:00Z'
    size:
      description:
        - The size of the media item in bytes.
      returned: when Cloudflare returns it
      type: float
      sample: 4190963
    status:
      description:
        - Specifies a detailed status for a video. If the V(state) is V(inprogress) or V(error), the V(step)
          field returns V(encoding) or V(manifest). If the V(state) is V(inprogress), V(pctComplete) returns a
          number between 0 and 100 to indicate the approximate percent of completion. If the V(state) is
          V(error), V(errorReasonCode) and V(errorReasonText) provide additional details.
      returned: when Cloudflare returns it
      type: dict
      contains:
        error_reason_code:
          description:
            - Specifies why the video failed to encode. This field is empty if the video is not in an V(error)
              state. Preferred for programmatic use.
          returned: when Cloudflare returns it
          type: str
        error_reason_text:
          description:
            - Specifies why the video failed to encode using a human readable error message in English. This
              field is empty if the video is not in an V(error) state.
          returned: when Cloudflare returns it
          type: str
        pct_complete:
          description:
            - Indicates the size of the entire upload in bytes. The value must be a non-negative integer.
          returned: when Cloudflare returns it
          type: str
        state:
          description:
            - Specifies the processing status for all quality levels for a video.
          returned: when Cloudflare returns it
          type: str
    thumbnail:
      description:
        - The media item's thumbnail URI. This field is omitted until encoding is complete.
      returned: when Cloudflare returns it
      type: str
      sample: https://customer-m033z5x00ks6nunl.cloudflarestream.com/ea95132c15732412d22c1476fa83f27a/thumbnails/thumbnail.jpg
    thumbnail_timestamp_pct:
      description:
        - The timestamp for a thumbnail image calculated as a percentage value of the video's duration. To
          convert from a second-wise timestamp to a percentage, divide the desired timestamp by the total
          duration of the video. If this value is not set, the default thumbnail image is taken from 0s of the
          video.
      returned: when Cloudflare returns it
      type: float
      sample: 0.529241
    uploaded:
      description:
        - The date and time the media item was uploaded.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-02T02:20:00Z'
    watermark:
      description:
        - The watermark.
      returned: when Cloudflare returns it
      type: dict
      contains:
        created:
          description:
            - The date and a time a watermark profile was created.
          returned: when Cloudflare returns it
          type: str
        downloaded_from:
          description:
            - The source URL for a downloaded image. If the watermark profile was created via direct upload,
              this field is null.
          returned: when Cloudflare returns it
          type: str
        height:
          description:
            - The height of the image in pixels.
          returned: when Cloudflare returns it
          type: int
        name:
          description:
            - A short description of the watermark profile.
          returned: when Cloudflare returns it
          type: str
        opacity:
          description:
            - The translucency of the image. A value of V(0.0) makes the image completely transparent, and
              V(1.0) makes the image completely opaque. Note that if the image is already semi-transparent,
              setting this to V(1.0) will not make the image completely opaque.
          returned: when Cloudflare returns it
          type: float
        padding:
          description:
            - The whitespace between the adjacent edges (determined by position) of the video and the image.
              V(0.0) indicates no padding, and V(1.0) indicates a fully padded video width or length, as
              determined by the algorithm.
          returned: when Cloudflare returns it
          type: float
        position:
          description:
            - 'The location of the image. Valid positions are: V(upperRight), V(upperLeft), V(lowerLeft),
              V(lowerRight), and V(center). Note that V(center) ignores the V(padding) parameter.'
          returned: when Cloudflare returns it
          type: str
        scale:
          description:
            - The size of the image relative to the overall size of the video. This parameter will adapt to
              horizontal and vertical videos automatically. V(0.0) indicates no scaling (use the size of the
              image as-is), and V(1.0)fills the entire video.
          returned: when Cloudflare returns it
          type: float
        size:
          description:
            - The size of the image in bytes.
          returned: when Cloudflare returns it
          type: float
        uid:
          description:
            - The unique identifier for a watermark profile.
          returned: when Cloudflare returns it
          type: str
        width:
          description:
            - The width of the image in pixels.
          returned: when Cloudflare returns it
          type: int
    name:
      description:
        - The name of the video. Cloudflare keeps it in the metadata.
      returned: when Cloudflare returns it
      type: str
    url:
      description:
        - The address to copy the video from. Only used when the video doesn't exist yet.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.media import Video
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "stream",
    "fields": {
        "allowed_origins": {"wire": "allowedOrigins", "unordered": True},
        "creator": {},
        "meta": {},
        "public_details": {
            "wire": "publicDetails",
            "fields": {"channel_link": {}, "logo": {}, "share_link": {}, "title": {}},
        },
        "require_signed_urls": {"wire": "requireSignedURLs"},
        "scheduled_deletion": {"wire": "scheduledDeletion"},
        "thumbnail_timestamp_pct": {"wire": "thumbnailTimestampPct"},
    },
    "create": ["POST", "/accounts/{account_id}/stream/copy"],
    "read": ["GET", "/accounts/{account_id}/stream/{id}"],
    "update": ["POST", "/accounts/{account_id}/stream/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/stream/{id}"],
    "list": "/accounts/{account_id}/stream",
    "id": "uid",
    "match": ["name"],
    "required": ["name", "url"],
    "defaults": {"requireSignedURLs": False, "thumbnailTimestampPct": 0},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "allowed_origins": dict(type="list", elements="str"),
    "creator": dict(type="str"),
    "meta": dict(type="dict"),
    "public_details": dict(
        type="dict",
        options={
            "channel_link": dict(type="str"),
            "logo": dict(type="str"),
            "share_link": dict(type="str"),
            "title": dict(type="str"),
        },
    ),
    "require_signed_urls": dict(type="bool"),
    "scheduled_deletion": dict(type="str"),
    "thumbnail_timestamp_pct": dict(type="float"),
    "name": dict(type="str"),
    "url": dict(type="str"),
    "match_on": dict(
        type="list",
        elements="str",
        choices=["creator", "name", "scheduled_deletion", "thumbnail_timestamp_pct"],
        default=["name"],
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=Video)


if __name__ == "__main__":
    main()
