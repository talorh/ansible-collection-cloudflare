#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: queue_consumer
short_description: Manage Cloudflare queue consumers
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Chooses what reads messages from a queue.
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
      - The ID of an existing queue consumer.
      - You only need it to change O(type) and O(script_name), or when more than one object matches
        O(match_on).
    type: str
  queue_id:
    description:
      - The ID or name of the queue.
    type: str
    required: true
  dead_letter_queue:
    description:
      - The name of the queue for messages that keep failing.
    type: str
  script_name:
    description:
      - The Worker that reads the messages, when O(type=worker).
    type: str
  settings:
    description:
      - The settings.
    type: dict
    suboptions:
      batch_size:
        description:
          - The maximum number of messages to include in a batch.
        type: int
      email:
        description:
          - The email.
        type: list
        elements: dict
        suboptions:
          id:
            description:
              - The email address.
            type: str
            required: true
      max_concurrency:
        description:
          - Maximum number of concurrent consumers that may consume from this Queue. Set to V(null) to
            automatically opt in to the platform's maximum (recommended).
        type: int
      max_retries:
        description:
          - The maximum number of retries.
        type: int
      max_wait_time_ms:
        description:
          - The number of milliseconds to wait for a batch to fill up before attempting to deliver it.
        type: int
      pagerduty:
        description:
          - PagerDuty notification destinations.
        type: list
        elements: dict
        suboptions:
          id:
            description:
              - UUID.
            type: str
            required: true
      retry_delay:
        description:
          - The number of seconds to delay before making the message available for another attempt.
        type: int
      visibility_timeout_ms:
        description:
          - The number of milliseconds that a message is exclusively leased. After the timeout, the message
            becomes available for another attempt.
        type: int
      webhooks:
        description:
          - Webhook notification destinations.
        type: list
        elements: dict
        suboptions:
          id:
            description:
              - UUID.
            type: str
            required: true
  type:
    description:
      - The type.
      - Required when the object doesn't exist yet.
    type: str
    choices:
      - worker
      - http_pull
      - notification
  match_on:
    description:
      - The options that identify an existing queue consumer when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - dead_letter_queue
      - script_name
      - type
    default:
      - type
      - script_name
  state:
    description:
      - Whether the queue consumer should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Queues Write) permission.
seealso:
  - name: Cloudflare documentation for queue consumers
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/queues/configuration/configure-queues/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Let our own application pull messages
  talorh.cloudflare.queue_consumer:
    account_id: Example Bank
    queue_id: '{{ uploads_queue.id }}'
    type: http_pull
    settings:
      batch_size: 50
      max_retries: 5
      visibility_timeout_ms: 30000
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
        - A Resource identifier.
      returned: when Cloudflare returns it
      type: str
    consumer_id:
      description:
        - A Resource identifier.
      returned: when Cloudflare returns it
      type: str
    created_on:
      description:
        - The created on.
      returned: when Cloudflare returns it
      type: str
    dead_letter_queue:
      description:
        - The name of the queue for messages that keep failing.
      returned: when Cloudflare returns it
      type: str
    queue_name:
      description:
        - The queue name.
      returned: when Cloudflare returns it
      type: str
    script_name:
      description:
        - The Worker that reads the messages, when O(type=worker).
      returned: when Cloudflare returns it
      type: str
    settings:
      description:
        - The settings.
      returned: when Cloudflare returns it
      type: dict
      contains:
        batch_size:
          description:
            - The maximum number of messages to include in a batch.
          returned: when Cloudflare returns it
          type: int
        email:
          description:
            - The email.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            id:
              description:
                - The email address.
              returned: when Cloudflare returns it
              type: str
        max_concurrency:
          description:
            - Maximum number of concurrent consumers that may consume from this Queue. Set to V(null) to
              automatically opt in to the platform's maximum (recommended).
          returned: when Cloudflare returns it
          type: int
        max_retries:
          description:
            - The maximum number of retries.
          returned: when Cloudflare returns it
          type: int
        max_wait_time_ms:
          description:
            - The number of milliseconds to wait for a batch to fill up before attempting to deliver it.
          returned: when Cloudflare returns it
          type: int
        pagerduty:
          description:
            - PagerDuty notification destinations.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            id:
              description:
                - UUID.
              returned: when Cloudflare returns it
              type: str
        retry_delay:
          description:
            - The number of seconds to delay before making the message available for another attempt.
          returned: when Cloudflare returns it
          type: int
        visibility_timeout_ms:
          description:
            - The number of milliseconds that a message is exclusively leased. After the timeout, the message
              becomes available for another attempt.
          returned: when Cloudflare returns it
          type: int
        webhooks:
          description:
            - Webhook notification destinations.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            id:
              description:
                - UUID.
              returned: when Cloudflare returns it
              type: str
    type:
      description:
        - The type.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.storage import QueueConsumer
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "queue_consumer",
    "fields": {
        "dead_letter_queue": {},
        "script_name": {},
        "settings": {
            "fields": {
                "batch_size": {},
                "email": {"fields": {"id": {}}},
                "max_concurrency": {},
                "max_retries": {},
                "max_wait_time_ms": {},
                "pagerduty": {"fields": {"id": {}}},
                "retry_delay": {},
                "visibility_timeout_ms": {},
                "webhooks": {"fields": {"id": {}}},
            }
        },
        "type": {"nocase": True},
    },
    "create": ["POST", "/accounts/{account_id}/queues/{queue_id}/consumers"],
    "read": ["GET", "/accounts/{account_id}/queues/{queue_id}/consumers/{id}"],
    "update": ["PUT", "/accounts/{account_id}/queues/{queue_id}/consumers/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/queues/{queue_id}/consumers/{id}"],
    "list": "/accounts/{account_id}/queues/{queue_id}/consumers",
    "id": "consumer_id",
    "match": ["type", "script_name"],
    "required": ["type"],
    "path_refs": {"queue_id": "queue"},
    "targets": {
        "queue": {"label": "queue", "list": "/accounts/{account_id}/queues", "name": "queue_name", "id": "queue_id"}
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "queue_id": dict(type="str", required=True),
    "dead_letter_queue": dict(type="str"),
    "script_name": dict(type="str"),
    "settings": dict(
        type="dict",
        options={
            "batch_size": dict(type="int"),
            "email": dict(
                type="list",
                elements="dict",
                options={
                    "id": dict(type="str", required=True),
                },
            ),
            "max_concurrency": dict(type="int"),
            "max_retries": dict(type="int"),
            "max_wait_time_ms": dict(type="int"),
            "pagerduty": dict(
                type="list",
                elements="dict",
                options={
                    "id": dict(type="str", required=True),
                },
            ),
            "retry_delay": dict(type="int"),
            "visibility_timeout_ms": dict(type="int"),
            "webhooks": dict(
                type="list",
                elements="dict",
                options={
                    "id": dict(type="str", required=True),
                },
            ),
        },
    ),
    "type": dict(type="str", choices=["worker", "http_pull", "notification"]),
    "match_on": dict(
        type="list",
        elements="str",
        choices=["dead_letter_queue", "script_name", "type"],
        default=["type", "script_name"],
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=QueueConsumer)


if __name__ == "__main__":
    main()
