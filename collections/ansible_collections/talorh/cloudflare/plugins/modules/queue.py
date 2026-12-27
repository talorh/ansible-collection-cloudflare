#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: queue
short_description: Manage Cloudflare queues
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates queues that hold messages until a Worker or your own application is ready for them.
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
      - The ID of an existing queue.
      - You only need it to change O(queue_name), or when more than one object matches O(match_on).
    type: str
  jurisdiction:
    description:
      - The jurisdiction.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - eu
      - us
      - fedramp
  queue_name:
    description:
      - The name of the queue.
      - Required when the object doesn't exist yet.
    type: str
  settings:
    description:
      - Optional delivery and message retention settings for the new queue.
    type: dict
    suboptions:
      delivery_delay:
        description:
          - Number of seconds to delay delivery of all messages to consumers.
        type: int
      delivery_paused:
        description:
          - Indicates if message delivery to consumers is currently paused.
        type: bool
      message_retention_period:
        description:
          - Number of seconds after which an unconsumed message will be delayed.
        type: int
  match_on:
    description:
      - The options that identify an existing queue when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - jurisdiction
      - queue_name
    default:
      - queue_name
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
  state:
    description:
      - Whether the queue should exist.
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
  - name: Cloudflare documentation for queues
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/queues/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Create a queue that keeps messages for a day
  talorh.cloudflare.queue:
    account_id: Example Bank
    queue_name: uploads
    settings:
      message_retention_period: 86400
    state: present
  register: uploads_queue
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
    consumers:
      description:
        - The consumers.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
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
            - Name of the dead letter queue, or empty string if not configured.
          returned: when Cloudflare returns it
          type: str
        queue_name:
          description:
            - The queue name.
          returned: when Cloudflare returns it
          type: str
        script_name:
          description:
            - 'For V(type: worker): Name of a Worker.'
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
              type: float
            max_concurrency:
              description:
                - Maximum number of concurrent consumers that may consume from this Queue. Set to V(null) to
                  automatically opt in to the platform's maximum (recommended).
              returned: when Cloudflare returns it
              type: float
            max_retries:
              description:
                - The maximum number of retries.
              returned: when Cloudflare returns it
              type: float
            max_wait_time_ms:
              description:
                - The number of milliseconds to wait for a batch to fill up before attempting to deliver it.
              returned: when Cloudflare returns it
              type: float
            retry_delay:
              description:
                - The number of seconds to delay before making the message available for another attempt.
              returned: when Cloudflare returns it
              type: float
            visibility_timeout_ms:
              description:
                - The number of milliseconds that a message is exclusively leased. After the timeout, the
                  message becomes available for another attempt.
              returned: when Cloudflare returns it
              type: float
        type:
          description:
            - The type.
          returned: when Cloudflare returns it
          type: str
    consumers_total_count:
      description:
        - The consumers total count.
      returned: when Cloudflare returns it
      type: float
    created_on:
      description:
        - The created on.
      returned: when Cloudflare returns it
      type: str
    jurisdiction:
      description:
        - The jurisdiction.
      returned: when Cloudflare returns it
      type: str
      sample: eu
    modified_on:
      description:
        - The modified on.
      returned: when Cloudflare returns it
      type: str
    producers:
      description:
        - The producers.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        bucket_name:
          description:
            - The bucket name.
          returned: when Cloudflare returns it
          type: str
        script:
          description:
            - The script.
          returned: when Cloudflare returns it
          type: str
        type:
          description:
            - The type.
          returned: when Cloudflare returns it
          type: str
    producers_total_count:
      description:
        - The producers total count.
      returned: when Cloudflare returns it
      type: float
    queue_id:
      description:
        - The queue ID.
      returned: when Cloudflare returns it
      type: str
    queue_name:
      description:
        - The name of the queue.
      returned: when Cloudflare returns it
      type: str
      sample: example-queue
    settings:
      description:
        - Optional delivery and message retention settings for the new queue.
      returned: when Cloudflare returns it
      type: dict
      contains:
        delivery_delay:
          description:
            - Number of seconds to delay delivery of all messages to consumers.
          returned: when Cloudflare returns it
          type: int
        delivery_paused:
          description:
            - Indicates if message delivery to consumers is currently paused.
          returned: when Cloudflare returns it
          type: bool
        message_retention_period:
          description:
            - Number of seconds after which an unconsumed message will be delayed.
          returned: when Cloudflare returns it
          type: int
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "queue",
    "fields": {
        "jurisdiction": {"nocase": True},
        "queue_name": {},
        "settings": {"fields": {"delivery_delay": {}, "delivery_paused": {}, "message_retention_period": {}}},
    },
    "create": ["POST", "/accounts/{account_id}/queues"],
    "read": ["GET", "/accounts/{account_id}/queues/{id}"],
    "update": ["PUT", "/accounts/{account_id}/queues/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/queues/{id}"],
    "list": "/accounts/{account_id}/queues",
    "id": "queue_id",
    "match": ["queue_name"],
    "required": ["queue_name"],
    "immutable": ["jurisdiction"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "jurisdiction": dict(type="str", choices=["eu", "us", "fedramp"]),
    "queue_name": dict(type="str"),
    "settings": dict(
        type="dict",
        options={
            "delivery_delay": dict(type="int"),
            "delivery_paused": dict(type="bool"),
            "message_retention_period": dict(type="int"),
        },
    ),
    "match_on": dict(type="list", elements="str", choices=["jurisdiction", "queue_name"], default=["queue_name"]),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
