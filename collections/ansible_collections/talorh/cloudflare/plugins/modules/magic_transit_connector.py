#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: magic_transit_connector
short_description: Manage Cloudflare Cloudflare One Appliances
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Registers and activates a Cloudflare One Appliance, and sets when it can restart for updates.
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
      - The ID of an existing appliance.
      - You only need it to change O(device), or when more than one object matches O(match_on).
    type: str
  activated:
    description:
      - Whether the appliance can connect.
    type: bool
  device:
    description:
      - The appliance.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: dict
    suboptions:
      id:
        description:
          - The ID of the device.
        type: str
      provision_license:
        description:
          - Whether to create a licence for a new virtual appliance.
        type: bool
      serial_number:
        description:
          - The serial number of a hardware appliance.
        type: str
  interrupt_window_days_of_week:
    description:
      - Allowed days of the week for upgrades. Default is all days.
    type: list
    elements: str
    choices:
      - Sunday
      - Monday
      - Tuesday
      - Wednesday
      - Thursday
      - Friday
      - Saturday
  interrupt_window_duration_hours:
    description:
      - The interrupt window duration hours.
      - Between 1 and 24.
    type: float
  interrupt_window_embargo_dates:
    description:
      - List of dates (YYYY-MM-DD) when upgrades are blocked.
    type: list
    elements: str
  interrupt_window_hour_of_day:
    description:
      - The interrupt window hour of day.
    type: float
  notes:
    description:
      - A note about the appliance. A virtual appliance has no serial number, so the module uses the note to
        find it again.
    type: str
  timezone:
    description:
      - The timezone.
    type: str
  match_on:
    description:
      - The options that identify an existing appliance when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - device
      - interrupt_window_duration_hours
      - interrupt_window_hour_of_day
      - timezone
    default:
      - device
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
      - Whether the appliance should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - When the module registers a virtual appliance, the result includes its licence key. Cloudflare only shows
    it once.
  - The API token needs the C(Magic WAN Write) permission.
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for Cloudflare One Appliances
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-wan/configuration/appliance/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Activate the Brisbane appliance and restart it on Sundays
  talorh.cloudflare.magic_transit_connector:
    account_id: Example Bank
    device:
      serial_number: ABC1234567
    activated: true
    notes: Brisbane branch
    timezone: Australia/Brisbane
    interrupt_window_days_of_week:
      - Sunday
    interrupt_window_hour_of_day: 2
    interrupt_window_duration_hours: 2
    state: present
- name: Create a virtual appliance
  talorh.cloudflare.magic_transit_connector:
    account_id: Example Bank
    device:
      provision_license: true
    notes: Perth virtual appliance
    state: present
  register: perth_appliance
  no_log: true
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
        - The account ID.
      returned: when Cloudflare returns it
      type: str
    activated:
      description:
        - Whether the appliance can connect.
      returned: when Cloudflare returns it
      type: bool
    device:
      description:
        - The appliance.
      returned: when Cloudflare returns it
      type: dict
      contains:
        id:
          description:
            - The ID of the device.
          returned: when Cloudflare returns it
          type: str
        provision_license:
          description:
            - Whether to create a licence for a new virtual appliance.
          returned: when Cloudflare returns it
          type: bool
        serial_number:
          description:
            - The serial number of a hardware appliance.
          returned: when Cloudflare returns it
          type: str
    id:
      description:
        - The ID.
      returned: when Cloudflare returns it
      type: str
    interrupt_window_days_of_week:
      description:
        - Allowed days of the week for upgrades. Default is all days.
      returned: when Cloudflare returns it
      type: list
      elements: str
    interrupt_window_duration_hours:
      description:
        - The interrupt window duration hours.
      returned: when Cloudflare returns it
      type: float
    interrupt_window_embargo_dates:
      description:
        - List of dates (YYYY-MM-DD) when upgrades are blocked.
      returned: when Cloudflare returns it
      type: list
      elements: str
    interrupt_window_hour_of_day:
      description:
        - The interrupt window hour of day.
      returned: when Cloudflare returns it
      type: float
    last_heartbeat:
      description:
        - The last heartbeat.
      returned: when Cloudflare returns it
      type: str
    last_seen_version:
      description:
        - The last seen version.
      returned: when Cloudflare returns it
      type: str
    last_updated:
      description:
        - The last updated.
      returned: when Cloudflare returns it
      type: str
    license_key:
      description:
        - The license key.
      returned: when Cloudflare returns it
      type: str
    notes:
      description:
        - A note about the appliance. A virtual appliance has no serial number, so the module uses the note to
          find it again.
      returned: when Cloudflare returns it
      type: str
    timezone:
      description:
        - The timezone.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.network import Appliance
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "magic_transit_connector",
    "fields": {
        "activated": {},
        "device": {"fields": {"id": {}, "provision_license": {"hidden": True}, "serial_number": {}}},
        "interrupt_window_days_of_week": {"unordered": True, "nocase": True},
        "interrupt_window_duration_hours": {},
        "interrupt_window_embargo_dates": {},
        "interrupt_window_hour_of_day": {},
        "notes": {},
        "timezone": {},
    },
    "create": ["POST", "/accounts/{account_id}/magic/connectors"],
    "read": ["GET", "/accounts/{account_id}/magic/connectors/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/magic/connectors/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/magic/connectors/{id}"],
    "list": "/accounts/{account_id}/magic/connectors",
    "match": ["device"],
    "required": ["device"],
    "immutable": ["device"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "activated": dict(type="bool"),
    "device": dict(
        type="dict",
        options={
            "id": dict(type="str"),
            "provision_license": dict(type="bool"),
            "serial_number": dict(type="str"),
        },
    ),
    "interrupt_window_days_of_week": dict(
        type="list",
        elements="str",
        choices=["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
    ),
    "interrupt_window_duration_hours": dict(type="float"),
    "interrupt_window_embargo_dates": dict(type="list", elements="str"),
    "interrupt_window_hour_of_day": dict(type="float"),
    "notes": dict(type="str"),
    "timezone": dict(type="str"),
    "match_on": dict(
        type="list",
        elements="str",
        choices=["device", "interrupt_window_duration_hours", "interrupt_window_hour_of_day", "timezone"],
        default=["device"],
    ),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=Appliance)


if __name__ == "__main__":
    main()
