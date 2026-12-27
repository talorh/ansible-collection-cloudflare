#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: log_explorer_dataset
short_description: Manage Cloudflare Log Explorer datasets
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Chooses which logs Log Explorer keeps, so you can search them in the dashboard.
extends_documentation_fragment:
  - talorh.cloudflare.auth
  - talorh.cloudflare.attributes
options:
  account_id:
    description:
      - The ID or name of the account.
      - Set this for an account, or O(zone_id) instead. Exactly one is required.
    type: str
  zone_id:
    description:
      - The ID or name of the zone.
      - Set this for a zone, or O(account_id) instead. Exactly one is required.
    type: str
  id:
    description:
      - The ID of an existing Log Explorer dataset.
      - You only need it to change O(dataset), or when more than one object matches O(match_on).
    type: str
  dataset:
    description:
      - The logs to keep, such as V(http_requests).
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  deletion_protection:
    description:
      - Set to V(false) to allow deletion of this dataset.
    type: bool
  enabled:
    description:
      - Whether to keep new logs.
    type: bool
  fields:
    description:
      - Which fields to keep. Fields you don't list are left alone.
    type: list
    elements: dict
    suboptions:
      enabled:
        description:
          - Whether the API includes this field in log ingest.
        type: bool
        required: true
      name:
        description:
          - Field name. Names are matched without regard to case.
        type: str
        required: true
  filter:
    description:
      - Optional Logpush filter predicate to restrict which events are ingested. Omitting this attribute means
        no filter. An empty string also means no filter. Removing a configured filter sends an empty string to
        clear it in the API. The provider stores missing or null API filters as empty strings in state. See
        L(Logpush filters, https://developers.cloudflare.com/logs/reference/filters/) for syntax and examples.
    type: str
  filter_attack_traffic:
    description:
      - Whether to filter attack traffic from the Logpush job. The API defaults to true on creation for
        http_requests, firewall_events, and network_analytics_logs. If omitted on update, the existing setting
        is kept. The API omits this setting for datasets that do not support it.
    type: bool
  match_on:
    description:
      - The options that identify an existing Log Explorer dataset when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - dataset
      - filter
    default:
      - dataset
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
      - Whether the Log Explorer dataset should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Logs Write) permission.
seealso:
  - name: Cloudflare documentation for Log Explorer datasets
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/observability/logs/log-explorer/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Keep HTTP request logs
  talorh.cloudflare.log_explorer_dataset:
    zone_id: example.com
    dataset: http_requests
    enabled: true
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
        - The Account ID to use for this endpoint. Mutually exclusive with the Zone ID.
      returned: when Cloudflare returns it
      type: str
    created_at:
      description:
        - RFC3339 timestamp recording when the API created this dataset.
      returned: when Cloudflare returns it
      type: str
    dataset:
      description:
        - The logs to keep, such as V(http_requests).
      returned: when Cloudflare returns it
      type: str
    dataset_id:
      description:
        - Unique dataset ID.
      returned: when Cloudflare returns it
      type: str
    deletion_protection:
      description:
        - Set to V(false) to allow deletion of this dataset.
      returned: when Cloudflare returns it
      type: bool
    enabled:
      description:
        - Whether to keep new logs.
      returned: when Cloudflare returns it
      type: bool
    fields:
      description:
        - Which fields to keep. Fields you don't list are left alone.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        enabled:
          description:
            - Whether the API includes this field in log ingest.
          returned: when Cloudflare returns it
          type: bool
        name:
          description:
            - Field name. Names are matched without regard to case.
          returned: when Cloudflare returns it
          type: str
    filter:
      description:
        - Optional Logpush filter predicate to restrict which events are ingested. Omitting this attribute
          means no filter. An empty string also means no filter. Removing a configured filter sends an empty
          string to clear it in the API. The provider stores missing or null API filters as empty strings in
          state. See L(Logpush filters, https://developers.cloudflare.com/logs/reference/filters/) for syntax
          and examples.
      returned: when Cloudflare returns it
      type: str
    filter_attack_traffic:
      description:
        - Whether to filter attack traffic from the Logpush job. The API defaults to true on creation for
          http_requests, firewall_events, and network_analytics_logs. If omitted on update, the existing
          setting is kept. The API omits this setting for datasets that do not support it.
      returned: when Cloudflare returns it
      type: bool
    object_id:
      description:
        - Public ID of the account or zone that owns this dataset.
      returned: when Cloudflare returns it
      type: str
    object_type:
      description:
        - Whether this dataset belongs to an account or a zone.
      returned: when Cloudflare returns it
      type: str
    updated_at:
      description:
        - RFC3339 timestamp recording when the API last updated this dataset.
      returned: when Cloudflare returns it
      type: str
    zone_id:
      description:
        - The Zone ID to use for this endpoint. Mutually exclusive with the Account ID.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module

DEFINITION = {
    "name": "log_explorer_dataset",
    "fields": {
        "dataset": {},
        "deletion_protection": {},
        "enabled": {},
        "fields": {"hidden": True, "by": "name", "fields": {"enabled": {}, "name": {}}},
        "filter": {},
        "filter_attack_traffic": {},
    },
    "create": ["POST", "/{scope}/logs/explorer/datasets"],
    "read": ["GET", "/{scope}/logs/explorer/datasets/{id}"],
    "update": ["PUT", "/{scope}/logs/explorer/datasets/{id}"],
    "delete": ["DELETE", "/{scope}/logs/explorer/datasets/{id}"],
    "list": "/{scope}/logs/explorer/datasets",
    "id": "dataset_id",
    "match": ["dataset"],
    "required": ["dataset"],
    "immutable": ["dataset"],
}

ARGUMENT_SPEC = {
    "account_id": dict(type="str"),
    "zone_id": dict(type="str"),
    "id": dict(type="str"),
    "dataset": dict(type="str"),
    "deletion_protection": dict(type="bool"),
    "enabled": dict(type="bool"),
    "fields": dict(
        type="list",
        elements="dict",
        options={
            "enabled": dict(type="bool", required=True),
            "name": dict(type="str", required=True),
        },
    ),
    "filter": dict(type="str"),
    "filter_attack_traffic": dict(type="bool"),
    "match_on": dict(type="list", elements="str", choices=["dataset", "filter"], default=["dataset"]),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(
        DEFINITION,
        ARGUMENT_SPEC,
        mutually_exclusive=[("account_id", "zone_id")],
        required_one_of=[("account_id", "zone_id")],
    )


if __name__ == "__main__":
    main()
