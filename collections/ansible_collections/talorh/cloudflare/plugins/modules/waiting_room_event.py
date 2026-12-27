#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: waiting_room_event
short_description: Manage Cloudflare waiting room events
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Changes how a waiting room works for a set time, such as when tickets go on sale.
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
  id:
    description:
      - The ID of an existing waiting room event.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  waiting_room_id:
    description:
      - The ID or name of the waiting room.
    type: str
    required: true
  custom_page_html:
    description:
      - If set, the event will override the waiting room's O(custom_page_html) property while it is active. If
        null, the event will inherit it.
    type: str
  description:
    description:
      - A note that you can use to add more details about the event.
    type: str
  disable_session_renewal:
    description:
      - If set, the event will override the waiting room's O(disable_session_renewal) property while it is
        active. If null, the event will inherit it.
    type: bool
  event_end_time:
    description:
      - When the event ends.
      - Required when the object doesn't exist yet.
    type: str
  event_start_time:
    description:
      - When the event starts, such as V(2027-03-01T09:00:00Z).
      - Required when the object doesn't exist yet.
    type: str
  name:
    description:
      - A unique name to identify the event. Only alphanumeric characters, hyphens and underscores are
        allowed.
      - Required when the object doesn't exist yet.
    type: str
  new_users_per_minute:
    description:
      - If set, the event will override the waiting room's O(new_users_per_minute) property while it is
        active. If null, the event will inherit it. This can only be set if the event's O(total_active_users)
        property is also set.
      - Between 200 and 2147483647.
    type: int
  prequeue_start_time:
    description:
      - When to start queueing visitors before the event. It must be at least five minutes earlier.
    type: str
  queueing_method:
    description:
      - If set, the event will override the waiting room's O(queueing_method) property while it is active. If
        null, the event will inherit it.
    type: str
  session_duration:
    description:
      - If set, the event will override the waiting room's O(session_duration) property while it is active. If
        null, the event will inherit it.
      - Between 1 and 30.
    type: int
  shuffle_at_event_start:
    description:
      - If enabled, users in the prequeue will be shuffled randomly at the O(event_start_time). Requires that
        O(prequeue_start_time) is not null. This is useful for situations when many users will join the event
        prequeue at the same time and you want to shuffle them to ensure fairness. Naturally, it makes the
        most sense to enable this feature when the O(queueing_method) during the event respects ordering such
        as fifo, or else the shuffling may be unnecessary.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  suspended:
    description:
      - Suspends or allows an event. If set to V(true), the event is ignored and traffic will be handled based
        on the waiting room configuration.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  total_active_users:
    description:
      - If set, the event will override the waiting room's O(total_active_users) property while it is active.
        If null, the event will inherit it. This can only be set if the event's O(new_users_per_minute)
        property is also set.
      - Between 200 and 2147483647.
    type: int
  turnstile_action:
    description:
      - If set, the event will override the waiting room's O(turnstile_action) property while it is active. If
        null, the event will inherit it.
    type: str
    choices:
      - log
      - infinite_queue
  turnstile_mode:
    description:
      - If set, the event will override the waiting room's O(turnstile_mode) property while it is active. If
        null, the event will inherit it.
    type: str
    choices:
      - "off"
      - invisible
      - visible_non_interactive
      - visible_managed
  match_on:
    description:
      - The options that identify an existing waiting room event when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - custom_page_html
      - event_end_time
      - event_start_time
      - name
      - new_users_per_minute
      - prequeue_start_time
      - queueing_method
      - session_duration
      - total_active_users
      - turnstile_action
      - turnstile_mode
    default:
      - name
  state:
    description:
      - Whether the waiting room event should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Waiting Rooms Write) permission.
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for waiting room events
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/waiting-room/additional-options/create-events/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Shuffle the queue when tickets go on sale
  talorh.cloudflare.waiting_room_event:
    zone_id: example.com
    waiting_room_id: 699d98642c564d2e855e9661899b7252
    name: ticket_release
    prequeue_start_time: '2027-03-01T08:45:00Z'
    event_start_time: '2027-03-01T09:00:00Z'
    event_end_time: '2027-03-01T17:00:00Z'
    shuffle_at_event_start: true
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
    created_on:
      description:
        - The created on.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    custom_page_html:
      description:
        - If set, the event will override the waiting room's V(custom_page_html) property while it is active.
          If null, the event will inherit it.
      returned: when Cloudflare returns it
      type: str
      sample: '{{#waitTimeKnown}} {{waitTime}} mins {{/waitTimeKnown}} {{^waitTimeKnown}} Event is prequeueing
        / Queue all enabled {{/waitTimeKnown}}'
    description:
      description:
        - A note that you can use to add more details about the event.
      returned: when Cloudflare returns it
      type: str
      sample: Production event - DO NOT MODIFY
    disable_session_renewal:
      description:
        - If set, the event will override the waiting room's V(disable_session_renewal) property while it is
          active. If null, the event will inherit it.
      returned: when Cloudflare returns it
      type: bool
    event_end_time:
      description:
        - When the event ends.
      returned: when Cloudflare returns it
      type: str
      sample: '2021-09-28T17:00:00.000Z'
    event_start_time:
      description:
        - When the event starts, such as V(2027-03-01T09:00:00Z).
      returned: when Cloudflare returns it
      type: str
      sample: '2021-09-28T15:30:00.000Z'
    id:
      description:
        - The ID.
      returned: when Cloudflare returns it
      type: str
      sample: 25756b2dfe6e378a06b033b670413757
    modified_on:
      description:
        - The modified on.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    name:
      description:
        - A unique name to identify the event. Only alphanumeric characters, hyphens and underscores are
          allowed.
      returned: when Cloudflare returns it
      type: str
      sample: production_webinar_event
    new_users_per_minute:
      description:
        - If set, the event will override the waiting room's V(new_users_per_minute) property while it is
          active. If null, the event will inherit it. This can only be set if the event's
          V(total_active_users) property is also set.
      returned: when Cloudflare returns it
      type: int
    prequeue_start_time:
      description:
        - When to start queueing visitors before the event. It must be at least five minutes earlier.
      returned: when Cloudflare returns it
      type: str
      sample: '2021-09-28T15:00:00.000Z'
    queueing_method:
      description:
        - If set, the event will override the waiting room's V(queueing_method) property while it is active.
          If null, the event will inherit it.
      returned: when Cloudflare returns it
      type: str
      sample: random
    session_duration:
      description:
        - If set, the event will override the waiting room's V(session_duration) property while it is active.
          If null, the event will inherit it.
      returned: when Cloudflare returns it
      type: int
    shuffle_at_event_start:
      description:
        - If enabled, users in the prequeue will be shuffled randomly at the V(event_start_time). Requires
          that V(prequeue_start_time) is not null. This is useful for situations when many users will join the
          event prequeue at the same time and you want to shuffle them to ensure fairness. Naturally, it makes
          the most sense to enable this feature when the V(queueing_method) during the event respects ordering
          such as fifo, or else the shuffling may be unnecessary.
      returned: when Cloudflare returns it
      type: bool
    suspended:
      description:
        - Suspends or allows an event. If set to V(true), the event is ignored and traffic will be handled
          based on the waiting room configuration.
      returned: when Cloudflare returns it
      type: bool
    total_active_users:
      description:
        - If set, the event will override the waiting room's V(total_active_users) property while it is
          active. If null, the event will inherit it. This can only be set if the event's
          V(new_users_per_minute) property is also set.
      returned: when Cloudflare returns it
      type: int
    turnstile_action:
      description:
        - If set, the event will override the waiting room's V(turnstile_action) property while it is active.
          If null, the event will inherit it.
      returned: when Cloudflare returns it
      type: str
    turnstile_mode:
      description:
        - If set, the event will override the waiting room's V(turnstile_mode) property while it is active. If
          null, the event will inherit it.
      returned: when Cloudflare returns it
      type: str
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "waiting_room_event",
    "fields": {
        "custom_page_html": {},
        "description": {},
        "disable_session_renewal": {},
        "event_end_time": {},
        "event_start_time": {},
        "name": {},
        "new_users_per_minute": {},
        "prequeue_start_time": {},
        "queueing_method": {},
        "session_duration": {},
        "shuffle_at_event_start": {},
        "suspended": {},
        "total_active_users": {},
        "turnstile_action": {"nocase": True},
        "turnstile_mode": {"nocase": True},
    },
    "create": ["POST", "/zones/{zone_id}/waiting_rooms/{waiting_room_id}/events"],
    "read": ["GET", "/zones/{zone_id}/waiting_rooms/{waiting_room_id}/events/{id}"],
    "update": ["PUT", "/zones/{zone_id}/waiting_rooms/{waiting_room_id}/events/{id}"],
    "delete": ["DELETE", "/zones/{zone_id}/waiting_rooms/{waiting_room_id}/events/{id}"],
    "list": "/zones/{zone_id}/waiting_rooms/{waiting_room_id}/events",
    "match": ["name"],
    "required": ["event_end_time", "event_start_time", "name"],
    "defaults": {"shuffle_at_event_start": False, "suspended": False},
    "path_refs": {"waiting_room_id": "waiting_room"},
    "targets": {
        "waiting_room": {"label": "waiting room", "list": "/zones/{zone_id}/waiting_rooms", "name": "name", "id": "id"}
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "id": dict(type="str"),
    "waiting_room_id": dict(type="str", required=True),
    "custom_page_html": dict(type="str"),
    "description": dict(type="str"),
    "disable_session_renewal": dict(type="bool"),
    "event_end_time": dict(type="str"),
    "event_start_time": dict(type="str"),
    "name": dict(type="str"),
    "new_users_per_minute": dict(type="int"),
    "prequeue_start_time": dict(type="str"),
    "queueing_method": dict(type="str"),
    "session_duration": dict(type="int"),
    "shuffle_at_event_start": dict(type="bool"),
    "suspended": dict(type="bool"),
    "total_active_users": dict(type="int"),
    "turnstile_action": dict(type="str", choices=["log", "infinite_queue"]),
    "turnstile_mode": dict(type="str", choices=["off", "invisible", "visible_non_interactive", "visible_managed"]),
    "match_on": dict(
        type="list",
        elements="str",
        choices=[
            "custom_page_html",
            "event_end_time",
            "event_start_time",
            "name",
            "new_users_per_minute",
            "prequeue_start_time",
            "queueing_method",
            "session_duration",
            "total_active_users",
            "turnstile_action",
            "turnstile_mode",
        ],
        default=["name"],
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
