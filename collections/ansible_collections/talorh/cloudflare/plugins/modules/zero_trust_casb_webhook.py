#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_casb_webhook
short_description: Manage Cloudflare CASB webhooks
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates destinations that CASB policies send findings to.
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
      - The ID of an existing CASB webhook.
      - You only need it to change O(label), or when more than one object matches O(match_on).
    type: str
  authentication_type:
    description:
      - Type of authentication used for the webhook.
      - Required when the object doesn't exist yet.
    type: str
    choices:
      - Basic Auth
      - None
      - Bearer Auth
      - Static Headers
      - HMAC-Signing
  destination_url:
    description:
      - The HTTPS address to call.
      - Required when the object doesn't exist yet.
    type: str
  headers:
    description:
      - The headers to send, when O(authentication_type) needs them.
    type: list
    elements: dict
    suboptions:
      key:
        description:
          - Header key name.
        type: str
        required: true
      value:
        description:
          - Header value. Required on Create and Evaluate. On Update, omit or set to null to keep existing
            value.
        type: str
  label:
    description:
      - The name of the webhook.
      - Required when the object doesn't exist yet.
    type: str
  signing_secret:
    description:
      - Secret key used for HMAC signing when authentication_type is "HMAC-Signing".
    type: str
  status:
    description:
      - Status of the webhook configuration. Defaults to enabled when omitted.
    type: str
    choices:
      - enabled
      - disabled
  match_on:
    description:
      - The options that identify an existing CASB webhook when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - authentication_type
      - destination_url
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
      - Whether the CASB webhook should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - Cloudflare keeps the label of a deleted webhook, so a new webhook needs a different one.
  - The API token needs the C(CASB Write) permission.
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for CASB webhooks
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/integrations/cloud-and-saas/webhooks/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Send findings to the SIEM
  talorh.cloudflare.zero_trust_casb_webhook:
    account_id: Example Bank
    label: SIEM
    destination_url: https://siem.example.com/cloudflare
    authentication_type: Bearer Auth
    headers:
      - key: Authorization
        value: Bearer {{ vault_siem_token }}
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
        - The account ID.
      returned: when Cloudflare returns it
      type: str
    authentication_type:
      description:
        - Type of authentication used for the webhook.
      returned: when Cloudflare returns it
      type: str
      sample: HMAC-Signing
    created_at:
      description:
        - Timestamp when the webhook configuration was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2024-01-15T10:30:00Z'
    destination_url:
      description:
        - The HTTPS address to call.
      returned: when Cloudflare returns it
      type: str
      sample: https://example.com/webhook
    headers:
      description:
        - The headers to send, when V(authentication_type) needs them.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        key:
          description:
            - Header key name.
          returned: when Cloudflare returns it
          type: str
        value:
          description:
            - Header value. Required on Create and Evaluate. On Update, omit or set to null to keep existing
              value.
          returned: when Cloudflare returns it
          type: str
    id:
      description:
        - Unique identifier for the specific webhook configuration.
      returned: when Cloudflare returns it
      type: str
      sample: 550e8400-e29b-41d4-a716-446655440000
    label:
      description:
        - The name of the webhook.
      returned: when Cloudflare returns it
      type: str
      sample: Send to Gmail
    signing_secret:
      description:
        - Secret key used for HMAC signing when authentication_type is "HMAC-Signing".
      returned: when Cloudflare returns it
      type: str
    status:
      description:
        - Status of the webhook configuration. Defaults to enabled when omitted.
      returned: when Cloudflare returns it
      type: str
      sample: enabled
    updated_at:
      description:
        - Timestamp when the webhook configuration was last updated.
      returned: when Cloudflare returns it
      type: str
      sample: '2024-01-20T14:45:00Z'
    version:
      description:
        - Version number of the configuration.
      returned: when Cloudflare returns it
      type: int
      sample: 1
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_casb_webhook",
    "fields": {
        "authentication_type": {"nocase": True},
        "destination_url": {},
        "headers": {"unordered": True, "fields": {"key": {}, "value": {"secret": True}}},
        "label": {},
        "signing_secret": {"secret": True},
        "status": {"nocase": True},
    },
    "create": ["POST", "/accounts/{account_id}/data-security/posture/webhooks"],
    "read": ["GET", "/accounts/{account_id}/data-security/posture/webhooks/{id}"],
    "update": ["PUT", "/accounts/{account_id}/data-security/posture/webhooks/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/data-security/posture/webhooks/{id}"],
    "list": "/accounts/{account_id}/data-security/posture/webhooks",
    "match": ["label"],
    "required": ["authentication_type", "destination_url", "label"],
    "defaults": {"status": "enabled"},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "authentication_type": dict(
        type="str", choices=["Basic Auth", "None", "Bearer Auth", "Static Headers", "HMAC-Signing"]
    ),
    "destination_url": dict(type="str"),
    "headers": dict(
        type="list",
        elements="dict",
        options={
            "key": dict(type="str", required=True, no_log=False),
            "value": dict(type="str", no_log=True),
        },
    ),
    "label": dict(type="str"),
    "signing_secret": dict(type="str", no_log=True),
    "status": dict(type="str", choices=["enabled", "disabled"]),
    "match_on": dict(
        type="list", elements="str", choices=["authentication_type", "destination_url", "label"], default=["label"]
    ),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
