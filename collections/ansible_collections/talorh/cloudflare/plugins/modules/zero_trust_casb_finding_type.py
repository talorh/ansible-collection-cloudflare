#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_casb_finding_type
short_description: Manage Cloudflare custom CASB finding types
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates your own checks for the services that CASB scans, written in Rego.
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
      - The ID of an existing finding type.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  applies_to_all_integrations:
    description:
      - When true, this finding type applies to every current and future integration of the vendor.
      - Required when the object doesn't exist yet.
    type: bool
  asset_class:
    description:
      - Asset class this finding type applies to (PascalCase, e.g. GoogleWorkspaceFile).
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  asset_vendor:
    description:
      - Canonical vendor enum for the platform whose assets this finding type evaluates.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - ANTHROPIC
      - AWS
      - BITBUCKET
      - BOX
      - CONFLUENCE
      - DROPBOX
      - GITHUB
      - GOOGLE_CLOUD_PLATFORM
      - GOOGLE_WORKSPACE
      - JIRA
      - MICROSOFT
      - OPENAI
      - SALESFORCE
      - SERVICENOW
      - SLACK
      - ZOOM
  description:
    description:
      - Human-readable description of the finding type. Cannot be empty. Maximum 4096 characters.
      - Required when the object doesn't exist yet.
    type: str
  expression:
    description:
      - The Rego source. It sets V(result) to V(pass) or V(fail).
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  integration_ids:
    description:
      - The IDs or names of the integrations to check, when O(applies_to_all_integrations) is V(false).
    type: list
    elements: str
  name:
    description:
      - The name of the finding type.
      - Required when the object doesn't exist yet.
    type: str
  severity:
    description:
      - How serious a finding is.
      - Required when the object doesn't exist yet.
    type: str
    choices:
      - Critical
      - High
      - Medium
      - Low
  match_on:
    description:
      - The options that identify an existing finding type when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - asset_class
      - asset_vendor
      - expression
      - name
      - severity
    default:
      - name
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
  state:
    description:
      - Whether the finding type should exist.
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
  - name: Cloudflare documentation for custom CASB finding types
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/cloud-and-saas-findings/custom-finding-types/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Find disabled Microsoft users
  talorh.cloudflare.zero_trust_casb_finding_type:
    account_id: Example Bank
    name: Disabled Microsoft user
    description: Finds Microsoft users whose account is disabled
    severity: Medium
    asset_vendor: MICROSOFT
    asset_class: MicrosoftUser
    applies_to_all_integrations: true
    expression: |
      default result := "pass"

      result := "fail" if {
        input.asset.isEnabled == false
      }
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
    applies_to_all_integrations:
      description:
        - When true, this finding type applies to every current and future integration of the vendor.
      returned: when Cloudflare returns it
      type: bool
    asset_class:
      description:
        - Asset class this finding type applies to (PascalCase, e.g. GoogleWorkspaceFile).
      returned: when Cloudflare returns it
      type: str
      sample: GoogleWorkspaceFile
    asset_vendor:
      description:
        - Canonical vendor enum for the platform whose assets this finding type evaluates.
      returned: when Cloudflare returns it
      type: str
    category:
      description:
        - Category information for a finding.
      returned: when Cloudflare returns it
      type: dict
      contains:
        observation:
          description:
            - The type of the observation.
          returned: when Cloudflare returns it
          type: str
        product:
          description:
            - The product category.
          returned: when Cloudflare returns it
          type: str
        type:
          description:
            - The type of the finding category.
          returned: when Cloudflare returns it
          type: str
    created_at:
      description:
        - Timestamp when the finding type was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2024-01-15T10:30:00Z'
    description:
      description:
        - Human-readable description of the finding type. Cannot be empty. Maximum 4096 characters.
      returned: when Cloudflare returns it
      type: str
      sample: This finding indicates that a file in your Slack workspace is publicly accessible.
    expression:
      description:
        - The Rego source. It sets V(result) to V(pass) or V(fail).
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - The unique identifier of the finding.
      returned: when Cloudflare returns it
      type: str
      sample: a20895dd-9c3b-43bd-a608-71c98c6c2d94
    integration_ids:
      description:
        - The IDs of the integrations to check, when V(applies_to_all_integrations) is V(false).
      returned: when Cloudflare returns it
      type: list
      elements: str
    match_count:
      description:
        - Number of currently active finding instances across the account's integrations. Zero when none have
          been detected.
      returned: when Cloudflare returns it
      type: int
      sample: 142
    name:
      description:
        - The name of the finding type.
      returned: when Cloudflare returns it
      type: str
      sample: Slack File Publicly Accessible
    origin:
      description:
        - Whether the finding type is system-managed or customer-created.
      returned: when Cloudflare returns it
      type: str
    quarantined:
      description:
        - Whether evaluation of this finding type is suspended by an operator. Present only when true.
      returned: when Cloudflare returns it
      type: bool
    severity:
      description:
        - How serious a finding is.
      returned: when Cloudflare returns it
      type: str
    updated_at:
      description:
        - Timestamp when the finding type was last updated.
      returned: when Cloudflare returns it
      type: str
      sample: '2024-01-15T10:30:00Z'
    vendor:
      description:
        - The SaaS/Cloud vendor of the platform with which the finding is associated.
      returned: when Cloudflare returns it
      type: str
      sample: Google Workspace
    version:
      description:
        - Current version of the finding type. Incremented on each update.
      returned: when Cloudflare returns it
      type: int
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_casb_finding_type",
    "fields": {
        "applies_to_all_integrations": {},
        "asset_class": {},
        "asset_vendor": {"nocase": True},
        "description": {},
        "expression": {},
        "integration_ids": {"unordered": True, "ref": "casb_integration"},
        "name": {},
        "severity": {"nocase": True},
    },
    "create": ["POST", "/accounts/{account_id}/data-security/posture/finding_types"],
    "read": ["GET", "/accounts/{account_id}/data-security/posture/finding_types/{id}"],
    "update": ["PUT", "/accounts/{account_id}/data-security/posture/finding_types/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/data-security/posture/finding_types/{id}"],
    "list": "/accounts/{account_id}/data-security/posture/finding_types",
    "match": ["name"],
    "required": [
        "applies_to_all_integrations",
        "asset_class",
        "asset_vendor",
        "description",
        "expression",
        "name",
        "severity",
    ],
    "immutable": ["asset_class", "asset_vendor", "expression"],
    "targets": {
        "casb_integration": {
            "label": "CASB integration",
            "list": "/accounts/{account_id}/one/integrations",
            "name": "name",
            "id": "id",
        }
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "applies_to_all_integrations": dict(type="bool"),
    "asset_class": dict(type="str"),
    "asset_vendor": dict(
        type="str",
        choices=[
            "ANTHROPIC",
            "AWS",
            "BITBUCKET",
            "BOX",
            "CONFLUENCE",
            "DROPBOX",
            "GITHUB",
            "GOOGLE_CLOUD_PLATFORM",
            "GOOGLE_WORKSPACE",
            "JIRA",
            "MICROSOFT",
            "OPENAI",
            "SALESFORCE",
            "SERVICENOW",
            "SLACK",
            "ZOOM",
        ],
    ),
    "description": dict(type="str"),
    "expression": dict(type="str"),
    "integration_ids": dict(type="list", elements="str"),
    "name": dict(type="str"),
    "severity": dict(type="str", choices=["Critical", "High", "Medium", "Low"]),
    "match_on": dict(
        type="list",
        elements="str",
        choices=["asset_class", "asset_vendor", "expression", "name", "severity"],
        default=["name"],
    ),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
