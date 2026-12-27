#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: notification_policy_webhooks
short_description: Manage Cloudflare notification webhooks
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Adds a webhook, such as a Slack or Microsoft Teams channel, that notification policies can send alerts to.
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
      - The ID of an existing notification webhook.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  name:
    description:
      - The name of the webhook destination. This will be included in the request body when you receive a
        webhook notification.
      - Required when the object doesn't exist yet.
    type: str
  secret:
    description:
      - Sent in the V(cf-webhook-auth) header so the receiver can check that a call came from Cloudflare.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  url:
    description:
      - The POST endpoint to call when dispatching a notification.
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing notification webhook when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
      - url
    default:
      - name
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
      - Whether the notification webhook should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Notifications Write) permission.
  - Available on these zone plans - Pro, Business, Enterprise.
seealso:
  - name: Cloudflare documentation for notification webhooks
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/notifications/get-started/configure-webhooks/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Send alerts to the operations channel
  talorh.cloudflare.notification_policy_webhooks:
    account_id: Example Bank
    name: Operations channel
    url: https://hooks.example.com/cloudflare
    secret: '{{ vault_webhook_secret }}'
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
        - The account id.
      returned: when Cloudflare returns it
      type: str
    created_at:
      description:
        - Timestamp of when the webhook destination was created.
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - UUID.
      returned: when Cloudflare returns it
      type: str
      sample: f174e90afafe4643bbbc4a0ed4fc8415
    last_failure:
      description:
        - Timestamp of the last time an attempt to dispatch a notification to this webhook failed.
      returned: when Cloudflare returns it
      type: str
    last_success:
      description:
        - Timestamp of the last time Cloudflare was able to successfully dispatch a notification using this
          webhook.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name of the webhook destination. This will be included in the request body when you receive a
          webhook notification.
      returned: when Cloudflare returns it
      type: str
    secret:
      description:
        - Sent in the V(cf-webhook-auth) header so the receiver can check that a call came from Cloudflare.
      returned: when Cloudflare returns it
      type: str
    type:
      description:
        - Type of webhook endpoint.
      returned: when Cloudflare returns it
      type: str
    url:
      description:
        - The POST endpoint to call when dispatching a notification.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "notification_policy_webhooks",
    "fields": {"name": {}, "secret": {"secret": True}, "url": {}},
    "create": ["POST", "/accounts/{account_id}/alerting/v3/destinations/webhooks"],
    "read": ["GET", "/accounts/{account_id}/alerting/v3/destinations/webhooks/{id}"],
    "update": ["PUT", "/accounts/{account_id}/alerting/v3/destinations/webhooks/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/alerting/v3/destinations/webhooks/{id}"],
    "list": "/accounts/{account_id}/alerting/v3/destinations/webhooks",
    "match": ["name"],
    "required": ["name", "url"],
    "immutable": ["secret"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "name": dict(type="str"),
    "secret": dict(type="str", no_log=True),
    "url": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["name", "url"], default=["name"]),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
