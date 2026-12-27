#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: stream_live_input
short_description: Manage Cloudflare Stream live inputs
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates addresses to send live video to, and sets how it is recorded.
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
      - The ID of an existing live input.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  default_creator:
    description:
      - Sets the creator ID asssociated with this live input.
    type: str
  delete_recording_after_days:
    description:
      - Indicates the number of days after which the live inputs recordings will be deleted. When a stream
        completes and the recording is ready, the value is used to calculate a scheduled deletion date for
        that recording. Omit the field to indicate no change, or include with a V(null) value to remove an
        existing scheduled deletion.
    type: float
  enabled:
    description:
      - Indicates whether the live input is enabled and can accept streams.
      - Cloudflare uses V(true) if you never set it.
    type: bool
  meta:
    description:
      - Your own data about the live input.
    type: dict
  prefer_low_latency:
    description:
      - When enabled, the live stream is delivered using Low-Latency HLS (LL-HLS), reducing glass-to-glass
        latency for viewers at the cost of reduced player compatibility.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  recording:
    description:
      - Records the input to a Cloudflare Stream video. Behavior depends on the mode. In most cases, the video
        will initially be viewable as a live video and transition to on-demand after a condition is satisfied.
    type: dict
    suboptions:
      allowed_origins:
        description:
          - Lists the origins allowed to display videos created with this input. Enter allowed origin domains
            in an array and use V(*) for wildcard subdomains. An empty array allows videos to be viewed on any
            origin.
        type: list
        elements: str
      hide_live_viewer_count:
        description:
          - Disables reporting the number of live viewers when this property is set to V(true).
          - Cloudflare uses V(false) if you never set it.
        type: bool
      mode:
        description:
          - Specifies the recording behavior for the live input. Set this value to V(off) to prevent a
            recording. Set the value to V(automatic) to begin a recording and transition to on-demand after
            Stream Live stops receiving input.
        type: str
        choices:
          - "off"
          - automatic
      require_signed_urls:
        description:
          - Indicates if a video using the live input has the V(requireSignedURLs) property set. Also enforces
            access controls on any video recording of the livestream with the live input.
          - Cloudflare uses V(false) if you never set it.
        type: bool
      timeout_seconds:
        description:
          - Determines the amount of time a live input configured in V(automatic) mode should wait before a
            recording transitions from live to on-demand. V(0) is recommended for most use cases and indicates
            the platform default should be used.
        type: int
  name:
    description:
      - The name of the live input. Cloudflare keeps it in the metadata.
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing live input when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - delete_recording_after_days
      - name
    default:
      - name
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
      - Whether the live input should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The result holds the keys for sending video. Set C(no_log=true) on the task to keep them out of the
    output.
  - The API token needs the C(Stream Write) permission.
seealso:
  - name: Cloudflare documentation for Stream live inputs
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/stream/stream-live/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Create a live input for the town hall
  talorh.cloudflare.stream_live_input:
    account_id: Example Bank
    name: Town hall
    recording:
      mode: automatic
      timeout_seconds: 30
    delete_recording_after_days: 45
    state: present
  no_log: true
  register: town_hall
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
    created:
      description:
        - The date and time the live input was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-02T02:20:00Z'
    default_creator:
      description:
        - Sets the creator ID asssociated with this live input.
      returned: when Cloudflare returns it
      type: str
    delete_recording_after_days:
      description:
        - Indicates the number of days after which the live inputs recordings will be deleted. When a stream
          completes and the recording is ready, the value is used to calculate a scheduled deletion date for
          that recording. Omit the field to indicate no change, or include with a V(null) value to remove an
          existing scheduled deletion.
      returned: when Cloudflare returns it
      type: float
      sample: 45
    enabled:
      description:
        - Indicates whether the live input is enabled and can accept streams.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    keys_rotated_at:
      description:
        - The date and time the live input keys were last rotated. Omitted for live inputs that have never had
          their keys rotated.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-02T02:20:00Z'
    meta:
      description:
        - Your own data about the live input.
      returned: when Cloudflare returns it
      type: dict
    modified:
      description:
        - The date and time the live input was last modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-02T02:20:00Z'
    playback:
      description:
        - Details for playing a live input's broadcast using the HLS or DASH manifests. URLs reference the
          live input ID.
      returned: when Cloudflare returns it
      type: dict
      contains:
        dash:
          description:
            - The DASH manifest URL used to play live video, referencing the live input ID.
          returned: when Cloudflare returns it
          type: str
        hls:
          description:
            - The HLS manifest URL used to play live video, referencing the live input ID.
          returned: when Cloudflare returns it
          type: str
    prefer_low_latency:
      description:
        - When enabled, the live stream is delivered using Low-Latency HLS (LL-HLS), reducing glass-to-glass
          latency for viewers at the cost of reduced player compatibility.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    recording:
      description:
        - Records the input to a Cloudflare Stream video. Behavior depends on the mode. In most cases, the
          video will initially be viewable as a live video and transition to on-demand after a condition is
          satisfied.
      returned: when Cloudflare returns it
      type: dict
      contains:
        allowed_origins:
          description:
            - Lists the origins allowed to display videos created with this input. Enter allowed origin
              domains in an array and use V(*) for wildcard subdomains. An empty array allows videos to be
              viewed on any origin.
          returned: when Cloudflare returns it
          type: list
          elements: str
        hide_live_viewer_count:
          description:
            - Disables reporting the number of live viewers when this property is set to V(true).
          returned: when Cloudflare returns it
          type: bool
        mode:
          description:
            - Specifies the recording behavior for the live input. Set this value to V(off) to prevent a
              recording. Set the value to V(automatic) to begin a recording and transition to on-demand after
              Stream Live stops receiving input.
          returned: when Cloudflare returns it
          type: str
        require_signed_urls:
          description:
            - Indicates if a video using the live input has the V(requireSignedURLs) property set. Also
              enforces access controls on any video recording of the livestream with the live input.
          returned: when Cloudflare returns it
          type: bool
        timeout_seconds:
          description:
            - Determines the amount of time a live input configured in V(automatic) mode should wait before a
              recording transitions from live to on-demand. V(0) is recommended for most use cases and
              indicates the platform default should be used.
          returned: when Cloudflare returns it
          type: int
    rtmps:
      description:
        - Details for streaming to an live input using RTMPS.
      returned: when Cloudflare returns it
      type: dict
      contains:
        stream_key:
          description:
            - The secret key to use when streaming via RTMPS to a live input.
          returned: when Cloudflare returns it
          type: str
        url:
          description:
            - The RTMPS URL you provide to the broadcaster, which they stream live video to.
          returned: when Cloudflare returns it
          type: str
    rtmps_playback:
      description:
        - Details for playback from an live input using RTMPS.
      returned: when Cloudflare returns it
      type: dict
      contains:
        stream_key:
          description:
            - The secret key to use for playback via RTMPS.
          returned: when Cloudflare returns it
          type: str
        url:
          description:
            - The URL used to play live video over RTMPS.
          returned: when Cloudflare returns it
          type: str
    srt:
      description:
        - Details for streaming to a live input using SRT.
      returned: when Cloudflare returns it
      type: dict
      contains:
        passphrase:
          description:
            - The secret key to use when streaming via SRT to a live input.
          returned: when Cloudflare returns it
          type: str
        stream_id:
          description:
            - The identifier of the live input to use when streaming via SRT.
          returned: when Cloudflare returns it
          type: str
        url:
          description:
            - The SRT URL you provide to the broadcaster, which they stream live video to.
          returned: when Cloudflare returns it
          type: str
    srt_playback:
      description:
        - Details for playback from an live input using SRT.
      returned: when Cloudflare returns it
      type: dict
      contains:
        passphrase:
          description:
            - The secret key to use for playback via SRT.
          returned: when Cloudflare returns it
          type: str
        stream_id:
          description:
            - The identifier of the live input to use for playback via SRT.
          returned: when Cloudflare returns it
          type: str
        url:
          description:
            - The URL used to play live video over SRT.
          returned: when Cloudflare returns it
          type: str
    status:
      description:
        - The connection status of a live input.
      returned: when Cloudflare returns it
      type: str
    uid:
      description:
        - A unique identifier for a live input.
      returned: when Cloudflare returns it
      type: str
      sample: 66be4bf738797e01e1fca35a7bdecdcd
    web_rtc:
      description:
        - Details for streaming to a live input using WebRTC.
      returned: when Cloudflare returns it
      type: dict
      contains:
        url:
          description:
            - The WebRTC URL you provide to the broadcaster, which they stream live video to.
          returned: when Cloudflare returns it
          type: str
    web_rtc_playback:
      description:
        - Details for playback from a live input using WebRTC.
      returned: when Cloudflare returns it
      type: dict
      contains:
        url:
          description:
            - The URL used to play live video over WebRTC.
          returned: when Cloudflare returns it
          type: str
    name:
      description:
        - The name of the live input. Cloudflare keeps it in the metadata.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.media import NamedByMeta
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "stream_live_input",
    "fields": {
        "default_creator": {"wire": "defaultCreator", "hidden": True},
        "delete_recording_after_days": {"wire": "deleteRecordingAfterDays"},
        "enabled": {},
        "meta": {},
        "prefer_low_latency": {"wire": "preferLowLatency"},
        "recording": {
            "fields": {
                "allowed_origins": {"wire": "allowedOrigins", "unordered": True},
                "hide_live_viewer_count": {"wire": "hideLiveViewerCount"},
                "mode": {"nocase": True},
                "require_signed_urls": {"wire": "requireSignedURLs"},
                "timeout_seconds": {"wire": "timeoutSeconds"},
            }
        },
    },
    "create": ["POST", "/accounts/{account_id}/stream/live_inputs"],
    "read": ["GET", "/accounts/{account_id}/stream/live_inputs/{id}"],
    "update": ["PUT", "/accounts/{account_id}/stream/live_inputs/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/stream/live_inputs/{id}"],
    "list": "/accounts/{account_id}/stream/live_inputs",
    "id": "uid",
    "match": ["name"],
    "required": ["name"],
    "defaults": {"enabled": True, "preferLowLatency": False},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "default_creator": dict(type="str"),
    "delete_recording_after_days": dict(type="float"),
    "enabled": dict(type="bool"),
    "meta": dict(type="dict"),
    "prefer_low_latency": dict(type="bool"),
    "recording": dict(
        type="dict",
        options={
            "allowed_origins": dict(type="list", elements="str"),
            "hide_live_viewer_count": dict(type="bool"),
            "mode": dict(type="str", choices=["off", "automatic"]),
            "require_signed_urls": dict(type="bool"),
            "timeout_seconds": dict(type="int"),
        },
    ),
    "name": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["delete_recording_after_days", "name"], default=["name"]),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=NamedByMeta)


if __name__ == "__main__":
    main()
