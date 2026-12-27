#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: r2_bucket_event_notification
short_description: Manage Cloudflare R2 event notifications
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Sends a message to a queue when objects in a bucket change.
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
  bucket_name:
    description:
      - The name of the bucket.
    type: str
    required: true
  queue_id:
    description:
      - The ID or name of the queue.
    type: str
    required: true
  rules:
    description:
      - Which changes to report.
      - Required when the object doesn't exist yet.
    type: list
    elements: dict
    suboptions:
      actions:
        description:
          - Array of R2 object actions that will trigger notifications.
        type: list
        elements: str
        choices:
          - PutObject
          - CopyObject
          - DeleteObject
          - CompleteMultipartUpload
          - LifecycleDeletion
        required: true
      description:
        description:
          - A description that can be used to identify the event notification rule after creation.
        type: str
      prefix:
        description:
          - Notifications will be sent only for objects with this prefix.
        type: str
      suffix:
        description:
          - Notifications will be sent only for objects with this suffix.
        type: str
  jurisdiction:
    description:
      - The jurisdiction the bucket is in.
    type: str
  state:
    description:
      - Whether the event notification should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs at least one of these permissions, depending on what you manage - C(Queues Write),
    C(Workers R2 Storage Write).
seealso:
  - name: Cloudflare documentation for R2 event notifications
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/r2/buckets/event-notifications/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Tell the queue about new uploads
  talorh.cloudflare.r2_bucket_event_notification:
    account_id: Example Bank
    bucket_name: example-uploads
    queue_id: '{{ uploads_queue.id }}'
    rules:
      - actions:
          - PutObject
          - CompleteMultipartUpload
        prefix: incoming/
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
        - Cloudflare account ID that owns the R2 resource.
      returned: when Cloudflare returns it
      type: str
    queue_name:
      description:
        - Name of the queue.
      returned: when Cloudflare returns it
      type: str
    rules:
      description:
        - Which changes to report.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        actions:
          description:
            - Array of R2 object actions that will trigger notifications.
          returned: when Cloudflare returns it
          type: list
          elements: str
        description:
          description:
            - A description that can be used to identify the event notification rule after creation.
          returned: when Cloudflare returns it
          type: str
        prefix:
          description:
            - Notifications will be sent only for objects with this prefix.
          returned: when Cloudflare returns it
          type: str
        suffix:
          description:
            - Notifications will be sent only for objects with this suffix.
          returned: when Cloudflare returns it
          type: str
    jurisdiction:
      description:
        - The jurisdiction the bucket is in.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.storage import EventNotification
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "r2_bucket_event_notification",
    "fields": {
        "rules": {
            "unordered": True,
            "fields": {"actions": {"unordered": True, "nocase": True}, "description": {}, "prefix": {}, "suffix": {}},
        },
        "jurisdiction": {},
    },
    "create": ["PUT", "/accounts/{account_id}/event_notifications/r2/{bucket_name}/configuration/queues/{queue_id}"],
    "read": ["GET", "/accounts/{account_id}/event_notifications/r2/{bucket_name}/configuration/queues/{queue_id}"],
    "update": ["PUT", "/accounts/{account_id}/event_notifications/r2/{bucket_name}/configuration/queues/{queue_id}"],
    "delete": ["DELETE", "/accounts/{account_id}/event_notifications/r2/{bucket_name}/configuration/queues/{queue_id}"],
    "required": ["rules"],
    "option_headers": {"jurisdiction": "cf-r2-jurisdiction"},
    "path_refs": {"queue_id": "queue"},
    "targets": {
        "queue": {"label": "queue", "list": "/accounts/{account_id}/queues", "name": "queue_name", "id": "queue_id"}
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "bucket_name": dict(type="str", required=True),
    "queue_id": dict(type="str", required=True),
    "rules": dict(
        type="list",
        elements="dict",
        options={
            "actions": dict(
                type="list",
                elements="str",
                choices=["PutObject", "CopyObject", "DeleteObject", "CompleteMultipartUpload", "LifecycleDeletion"],
                required=True,
            ),
            "description": dict(type="str"),
            "prefix": dict(type="str"),
            "suffix": dict(type="str"),
        },
    ),
    "jurisdiction": dict(type="str"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=EventNotification)


if __name__ == "__main__":
    main()
