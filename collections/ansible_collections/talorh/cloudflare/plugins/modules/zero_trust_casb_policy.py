#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_casb_policy
short_description: Manage Cloudflare CASB policies
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Fixes a problem or calls a webhook every time CASB finds something.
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
      - The ID of an existing CASB policy.
      - You only need it to change O(display_name), or when more than one object matches O(match_on).
    type: str
  actions:
    description:
      - What to do. Set at least one action.
      - Required when the object doesn't exist yet.
    type: dict
    suboptions:
      remediation_types:
        description:
          - Remediation actions to execute (at most one).
        type: list
        elements: dict
        suboptions:
          remediation_type_id:
            description:
              - The ID of the remediation type to execute.
            type: str
            required: true
      webhook_configs:
        description:
          - Webhook actions to execute.
        type: list
        elements: dict
        suboptions:
          webhook_config_id:
            description:
              - The ID or name of the webhook configuration to use.
            type: str
            required: true
  applies_to_all_integrations:
    description:
      - When true, the policy applies to all integrations for the account. When false, integration_ids must be
        provided.
      - Required when the object doesn't exist yet.
    type: bool
  description:
    description:
      - Optional description of what this policy does.
    type: str
  display_name:
    description:
      - The name of the policy.
      - Required when the object doesn't exist yet.
    type: str
  enabled:
    description:
      - Boolean specifying if the policy is enabled or disabled.
      - Required when the object doesn't exist yet.
    type: bool
  finding_type_id:
    description:
      - The ID or name of the finding type that starts the policy.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  integration_ids:
    description:
      - The IDs or names of the integrations, when O(applies_to_all_integrations) is V(false).
    type: list
    elements: str
  match_on:
    description:
      - The options that identify an existing CASB policy when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - display_name
      - finding_type_id
    default:
      - display_name
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
  state:
    description:
      - Whether the CASB policy should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(CASB Write) permission.
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for CASB policies
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/cloud-and-saas-findings/policies/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Tell the security team about public files
  talorh.cloudflare.zero_trust_casb_policy:
    account_id: Example Bank
    display_name: Report public files
    enabled: true
    applies_to_all_integrations: true
    finding_type_id: 5a7d9e2f-1b3c-4d5e-8f6a-7b8c9d0e1f2a
    actions:
      webhook_configs:
        - webhook_config_id: '{{ siem_webhook.id }}'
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
    actions:
      description:
        - What to do. Set at least one action.
      returned: when Cloudflare returns it
      type: dict
      contains:
        remediation_types:
          description:
            - Remediation actions to execute (at most one).
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            remediation_type_id:
              description:
                - The ID of the remediation type to execute.
              returned: when Cloudflare returns it
              type: str
        webhook_configs:
          description:
            - Webhook actions to execute.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            webhook_config_id:
              description:
                - The ID of the webhook configuration to use.
              returned: when Cloudflare returns it
              type: str
    applies_to_all_integrations:
      description:
        - When true, the policy applies to all integrations for the account. When false, integration_ids must
          be provided.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    created_at:
      description:
        - Timestamp when the policy was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2025-03-18T17:25:38.700541Z'
    description:
      description:
        - Optional description of what this policy does.
      returned: when Cloudflare returns it
      type: str
      sample: Automatically remove public access from files when detected
    disabled_at:
      description:
        - Timestamp when the policy was disabled. Omitted from the response when the policy is enabled.
      returned: when Cloudflare returns it
      type: str
      sample: '2025-03-18T17:25:38.700541Z'
    display_name:
      description:
        - The name of the policy.
      returned: when Cloudflare returns it
      type: str
      sample: Auto-remediate public files
    enabled:
      description:
        - Boolean specifying if the policy is enabled or disabled.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    finding_type_id:
      description:
        - The ID of the finding type that starts the policy.
      returned: when Cloudflare returns it
      type: str
      sample: 5a7d9e2f-1b3c-4d5e-8f6a-7b8c9d0e1f2a
    id:
      description:
        - Unique identifier for the policy configuration.
      returned: when Cloudflare returns it
      type: str
      sample: 497f6eca-6276-4993-bfeb-53cbbbba6f08
    integration_ids:
      description:
        - The IDs of the integrations, when V(applies_to_all_integrations) is V(false).
      returned: when Cloudflare returns it
      type: list
      elements: str
    last_triggered_at:
      description:
        - Timestamp of the most recent successful policy invocation. Omitted from the response when the policy
          has never been successfully triggered. Only populated on GET responses; absent on responses from
          create/update endpoints.
      returned: when Cloudflare returns it
      type: str
      sample: '2025-03-18T17:25:38.700541Z'
    updated_at:
      description:
        - Timestamp when the policy was last updated.
      returned: when Cloudflare returns it
      type: str
      sample: '2025-03-18T17:25:38.700541Z'
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_casb_policy",
    "fields": {
        "actions": {
            "fields": {
                "remediation_types": {"unordered": True, "fields": {"remediation_type_id": {}}},
                "webhook_configs": {"unordered": True, "fields": {"webhook_config_id": {"ref": "casb_webhook"}}},
            }
        },
        "applies_to_all_integrations": {},
        "description": {},
        "display_name": {},
        "enabled": {},
        "finding_type_id": {"ref": "finding_type"},
        "integration_ids": {"unordered": True, "ref": "casb_integration"},
    },
    "create": ["POST", "/accounts/{account_id}/data-security/posture/policies"],
    "read": ["GET", "/accounts/{account_id}/data-security/posture/policies/{id}"],
    "update": ["PUT", "/accounts/{account_id}/data-security/posture/policies/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/data-security/posture/policies/{id}"],
    "list": "/accounts/{account_id}/data-security/posture/policies",
    "match": ["display_name"],
    "required": ["actions", "applies_to_all_integrations", "display_name", "enabled", "finding_type_id"],
    "immutable": ["finding_type_id"],
    "targets": {
        "casb_integration": {
            "label": "CASB integration",
            "list": "/accounts/{account_id}/one/integrations",
            "name": "name",
            "id": "id",
        },
        "casb_webhook": {
            "label": "CASB webhook",
            "list": "/accounts/{account_id}/data-security/posture/webhooks",
            "name": "label",
            "id": "id",
        },
        "finding_type": {
            "label": "finding type",
            "list": "/accounts/{account_id}/data-security/posture/finding_types",
            "name": "name",
            "id": "id",
        },
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "actions": dict(
        type="dict",
        options={
            "remediation_types": dict(
                type="list",
                elements="dict",
                options={
                    "remediation_type_id": dict(type="str", required=True),
                },
            ),
            "webhook_configs": dict(
                type="list",
                elements="dict",
                options={
                    "webhook_config_id": dict(type="str", required=True),
                },
            ),
        },
    ),
    "applies_to_all_integrations": dict(type="bool"),
    "description": dict(type="str"),
    "display_name": dict(type="str"),
    "enabled": dict(type="bool"),
    "finding_type_id": dict(type="str"),
    "integration_ids": dict(type="list", elements="str"),
    "match_on": dict(
        type="list", elements="str", choices=["display_name", "finding_type_id"], default=["display_name"]
    ),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
