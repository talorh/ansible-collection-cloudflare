#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_casb_integration
short_description: Manage Cloudflare CASB integrations
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Connects Cloudflare to a cloud or SaaS service, to find security problems in its settings and files.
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
      - The ID of an existing CASB integration.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  anthropic:
    description:
      - How to sign in to Anthropic.
    type: dict
    suboptions:
      anthropic_admin_api_key:
        description:
          - Authenticate with an Anthropic Admin API key.
        type: dict
        suboptions:
          api_key:
            description:
              - Anthropic Admin API key.
              - Needed to create or change this, because Cloudflare doesn't return it.
            type: str
          tenant_id:
            description:
              - Organization ID. Auto-extracted from the key if not provided.
            type: str
      anthropic_compliance_api_key:
        description:
          - Authenticate with an Anthropic Compliance API key.
        type: dict
        suboptions:
          compliance_api_key:
            description:
              - Anthropic Compliance API key.
              - Needed to create or change this, because Cloudflare doesn't return it.
            type: str
          tenant_id:
            description:
              - Organization ID. Auto-extracted from the key if not provided.
            type: str
      anthropic_workspace_api_key:
        description:
          - Authenticate with an Anthropic Workspace API key.
        type: dict
        suboptions:
          api_key:
            description:
              - Anthropic Workspace API key.
              - Needed to create or change this, because Cloudflare doesn't return it.
            type: str
          tenant_id:
            description:
              - Workspace ID, found in the Anthropic Console URL after /workspaces/.
            type: str
            required: true
  aws:
    description:
      - How to sign in to AWS.
    type: dict
    suboptions:
      aws_iam_role:
        description:
          - Authenticate by delegating to a cross-account IAM role.
        type: dict
        suboptions:
          external_id:
            description:
              - External ID required when assuming the IAM role.
            type: str
            required: true
          role_arn:
            description:
              - ARN of the cross-account IAM role Cloudflare will assume.
            type: str
            required: true
  box:
    description:
      - How to sign in to Box.
    type: dict
    suboptions:
      box_server_authentication:
        description:
          - Authenticate with Box server authentication. Before creating the integration, add the Cloudflare
            CASB application in Box Admin Console > Integrations > Platform Apps Manager > Server
            Authentication Apps using client ID V(puaghckpy0578r8p6f3g0rf860unup4r).
        type: dict
        suboptions:
          enterprise_id:
            description:
              - Box Enterprise ID from Admin Console > Accounts & Billing.
            type: str
            required: true
  dlp_profiles:
    description:
      - The IDs or names of the DLP profiles to scan files with.
    type: list
    elements: str
  google_cloud_platform:
    description:
      - How to sign in to Google Cloud.
    type: dict
    suboptions:
      google_cloud_platform_service_account:
        description:
          - Authenticate with a service account key.
        type: dict
        suboptions:
          service_account_key_json:
            description:
              - The service account key that Google gives you as a JSON file.
              - Needed to create or change this, because Cloudflare doesn't return it.
            type: dict
  google_workspace:
    description:
      - How to sign in to Google Workspace.
    type: dict
    suboptions:
      google_domain_wide_delegation_service_account:
        description:
          - Authenticate with a service account granted domain-wide delegation.
        type: dict
        suboptions:
          administrator_email:
            description:
              - A Google Workspace super administrator email address.
            type: str
            required: true
          service_account_key_json:
            description:
              - The service account key that Google gives you as a JSON file.
              - Needed to create or change this, because Cloudflare doesn't return it.
            type: dict
  name:
    description:
      - The name of the integration.
      - Required when the object doesn't exist yet.
    type: str
  openai:
    description:
      - How to sign in to OpenAI.
    type: dict
    suboptions:
      chatgpt_compliance_api_key:
        description:
          - Authenticate with an OpenAI Compliance API key. Requires an Enterprise plan.
        type: dict
        suboptions:
          admin_api_key:
            description:
              - OpenAI Admin API key with api.management.read access.
              - Needed to create or change this, because Cloudflare doesn't return it.
            type: str
          compliance_api_key:
            description:
              - OpenAI Compliance API key for audit logs.
              - Needed to create or change this, because Cloudflare doesn't return it.
            type: str
          organization_id:
            description:
              - OpenAI Organization ID.
            type: str
            required: true
          project_api_key:
            description:
              - OpenAI Project API key, used for DLP.
            type: str
          project_id:
            description:
              - OpenAI Project ID, used for DLP.
            type: str
          workspace_id:
            description:
              - OpenAI Workspace ID for compliance data.
            type: str
            required: true
      chatgpt_standard_api_key:
        description:
          - Authenticate with an OpenAI Admin API key.
        type: dict
        suboptions:
          admin_api_key:
            description:
              - OpenAI Admin API key with api.management.read access.
              - Needed to create or change this, because Cloudflare doesn't return it.
            type: str
          organization_id:
            description:
              - OpenAI Organization ID.
            type: str
            required: true
          project_api_key:
            description:
              - OpenAI Project API key, used for DLP.
            type: str
          project_id:
            description:
              - OpenAI Project ID, used for DLP.
            type: str
  paused:
    description:
      - Whether the integration is paused.
    type: bool
  permissions:
    description:
      - The permissions the integration has in the service.
    type: list
    elements: str
  use_cases:
    description:
      - What to use the integration for.
      - Required when the object doesn't exist yet.
    type: list
    elements: str
    choices:
      - casb
      - ces
      - auto_remediation
  match_on:
    description:
      - The options that identify an existing CASB integration when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
    default:
      - name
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
      - Whether the CASB integration should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - Set one service with one way to sign in. Services that need somebody to approve access in a browser, such
    as Microsoft 365, have to be added in the dashboard.
  - The API token needs the C(CASB Write) permission.
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for CASB integrations
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/integrations/cloud-and-saas/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Look for security problems in an AWS account
  talorh.cloudflare.zero_trust_casb_integration:
    account_id: Example Bank
    name: Production AWS
    use_cases:
      - casb
    aws:
      aws_iam_role:
        role_arn: arn:aws:iam::123456789012:role/CloudflareCASB
        external_id: '{{ vault_casb_external_id }}'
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
        - Cloudflare account identifier.
      returned: when Cloudflare returns it
      type: str
    anthropic:
      description:
        - How to sign in to Anthropic.
      returned: when Cloudflare returns it
      type: dict
      contains:
        anthropic_admin_api_key:
          description:
            - Authenticate with an Anthropic Admin API key.
          returned: when Cloudflare returns it
          type: dict
          contains:
            api_key:
              description:
                - Anthropic Admin API key.
              returned: when Cloudflare returns it
              type: str
            tenant_id:
              description:
                - Organization ID. Auto-extracted from the key if not provided.
              returned: when Cloudflare returns it
              type: str
        anthropic_compliance_api_key:
          description:
            - Authenticate with an Anthropic Compliance API key.
          returned: when Cloudflare returns it
          type: dict
          contains:
            compliance_api_key:
              description:
                - Anthropic Compliance API key.
              returned: when Cloudflare returns it
              type: str
            tenant_id:
              description:
                - Organization ID. Auto-extracted from the key if not provided.
              returned: when Cloudflare returns it
              type: str
        anthropic_workspace_api_key:
          description:
            - Authenticate with an Anthropic Workspace API key.
          returned: when Cloudflare returns it
          type: dict
          contains:
            api_key:
              description:
                - Anthropic Workspace API key.
              returned: when Cloudflare returns it
              type: str
            tenant_id:
              description:
                - Workspace ID, found in the Anthropic Console URL after /workspaces/.
              returned: when Cloudflare returns it
              type: str
    aws:
      description:
        - How to sign in to AWS.
      returned: when Cloudflare returns it
      type: dict
      contains:
        aws_iam_role:
          description:
            - Authenticate by delegating to a cross-account IAM role.
          returned: when Cloudflare returns it
          type: dict
          contains:
            external_id:
              description:
                - External ID required when assuming the IAM role.
              returned: when Cloudflare returns it
              type: str
            role_arn:
              description:
                - ARN of the cross-account IAM role Cloudflare will assume.
              returned: when Cloudflare returns it
              type: str
    box:
      description:
        - How to sign in to Box.
      returned: when Cloudflare returns it
      type: dict
      contains:
        box_server_authentication:
          description:
            - Authenticate with Box server authentication. Before creating the integration, add the Cloudflare
              CASB application in Box Admin Console > Integrations > Platform Apps Manager > Server
              Authentication Apps using client ID V(puaghckpy0578r8p6f3g0rf860unup4r).
          returned: when Cloudflare returns it
          type: dict
          contains:
            enterprise_id:
              description:
                - Box Enterprise ID from Admin Console > Accounts & Billing.
              returned: when Cloudflare returns it
              type: str
    dlp_profiles:
      description:
        - The IDs of the DLP profiles to scan files with.
      returned: when Cloudflare returns it
      type: list
      elements: str
    google_cloud_platform:
      description:
        - How to sign in to Google Cloud.
      returned: when Cloudflare returns it
      type: dict
      contains:
        google_cloud_platform_service_account:
          description:
            - Authenticate with a service account key.
          returned: when Cloudflare returns it
          type: dict
          contains:
            service_account_key_json:
              description:
                - The service account key that Google gives you as a JSON file.
              returned: when Cloudflare returns it
              type: dict
    google_workspace:
      description:
        - How to sign in to Google Workspace.
      returned: when Cloudflare returns it
      type: dict
      contains:
        google_domain_wide_delegation_service_account:
          description:
            - Authenticate with a service account granted domain-wide delegation.
          returned: when Cloudflare returns it
          type: dict
          contains:
            administrator_email:
              description:
                - A Google Workspace super administrator email address.
              returned: when Cloudflare returns it
              type: str
            service_account_key_json:
              description:
                - The service account key that Google gives you as a JSON file.
              returned: when Cloudflare returns it
              type: dict
    id:
      description:
        - Integration ID.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name of the integration.
      returned: when Cloudflare returns it
      type: str
    openai:
      description:
        - How to sign in to OpenAI.
      returned: when Cloudflare returns it
      type: dict
      contains:
        chatgpt_compliance_api_key:
          description:
            - Authenticate with an OpenAI Compliance API key. Requires an Enterprise plan.
          returned: when Cloudflare returns it
          type: dict
          contains:
            admin_api_key:
              description:
                - OpenAI Admin API key with api.management.read access.
              returned: when Cloudflare returns it
              type: str
            compliance_api_key:
              description:
                - OpenAI Compliance API key for audit logs.
              returned: when Cloudflare returns it
              type: str
            organization_id:
              description:
                - OpenAI Organization ID.
              returned: when Cloudflare returns it
              type: str
            project_api_key:
              description:
                - OpenAI Project API key, used for DLP.
              returned: when Cloudflare returns it
              type: str
            project_id:
              description:
                - OpenAI Project ID, used for DLP.
              returned: when Cloudflare returns it
              type: str
            workspace_id:
              description:
                - OpenAI Workspace ID for compliance data.
              returned: when Cloudflare returns it
              type: str
        chatgpt_standard_api_key:
          description:
            - Authenticate with an OpenAI Admin API key.
          returned: when Cloudflare returns it
          type: dict
          contains:
            admin_api_key:
              description:
                - OpenAI Admin API key with api.management.read access.
              returned: when Cloudflare returns it
              type: str
            organization_id:
              description:
                - OpenAI Organization ID.
              returned: when Cloudflare returns it
              type: str
            project_api_key:
              description:
                - OpenAI Project API key, used for DLP.
              returned: when Cloudflare returns it
              type: str
            project_id:
              description:
                - OpenAI Project ID, used for DLP.
              returned: when Cloudflare returns it
              type: str
    paused:
      description:
        - Whether the integration is paused.
      returned: when Cloudflare returns it
      type: bool
    permissions:
      description:
        - The permissions the integration has in the service.
      returned: when Cloudflare returns it
      type: list
      elements: str
    secrets_digest:
      description:
        - Secure digest of the confidential arguments. Managed by the provider.
      returned: when Cloudflare returns it
      type: str
    use_cases:
      description:
        - What to use the integration for.
      returned: when Cloudflare returns it
      type: list
      elements: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.data_protection import CasbIntegration
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "zero_trust_casb_integration",
    "fields": {
        "anthropic": {
            "hidden": True,
            "fields": {
                "anthropic_admin_api_key": {"fields": {"api_key": {"secret": True, "needed": True}, "tenant_id": {}}},
                "anthropic_compliance_api_key": {
                    "fields": {"compliance_api_key": {"secret": True, "needed": True}, "tenant_id": {}}
                },
                "anthropic_workspace_api_key": {
                    "fields": {"api_key": {"secret": True, "needed": True}, "tenant_id": {}}
                },
            },
        },
        "aws": {"hidden": True, "fields": {"aws_iam_role": {"fields": {"external_id": {}, "role_arn": {}}}}},
        "box": {"hidden": True, "fields": {"box_server_authentication": {"fields": {"enterprise_id": {}}}}},
        "dlp_profiles": {"unordered": True, "ref": "dlp_profile"},
        "google_cloud_platform": {
            "hidden": True,
            "fields": {
                "google_cloud_platform_service_account": {
                    "fields": {
                        "service_account_key_json": {
                            "wire": "service_account_credentials",
                            "secret": True,
                            "needed": True,
                        }
                    }
                }
            },
        },
        "google_workspace": {
            "hidden": True,
            "fields": {
                "google_domain_wide_delegation_service_account": {
                    "fields": {
                        "administrator_email": {},
                        "service_account_key_json": {
                            "wire": "service_account_credentials",
                            "secret": True,
                            "needed": True,
                        },
                    }
                }
            },
        },
        "name": {},
        "openai": {
            "hidden": True,
            "fields": {
                "chatgpt_compliance_api_key": {
                    "fields": {
                        "admin_api_key": {"secret": True, "needed": True},
                        "compliance_api_key": {"secret": True, "needed": True},
                        "organization_id": {},
                        "project_api_key": {"secret": True},
                        "project_id": {},
                        "workspace_id": {},
                    }
                },
                "chatgpt_standard_api_key": {
                    "fields": {
                        "admin_api_key": {"secret": True, "needed": True},
                        "organization_id": {},
                        "project_api_key": {"secret": True},
                        "project_id": {},
                    }
                },
            },
        },
        "paused": {},
        "permissions": {"unordered": True, "hidden": True},
        "use_cases": {"unordered": True},
    },
    "create": ["POST", "/accounts/{account_id}/one/integrations"],
    "read": ["GET", "/accounts/{account_id}/one/integrations/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/one/integrations/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/one/integrations/{id}"],
    "list": "/accounts/{account_id}/one/integrations",
    "match": ["name"],
    "required": ["name", "use_cases"],
    "targets": {
        "dlp_profile": {
            "label": "DLP profile",
            "list": "/accounts/{account_id}/dlp/profiles",
            "name": "name",
            "id": "id",
            "list_query": {"all": True},
        }
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "anthropic": dict(
        type="dict",
        options={
            "anthropic_admin_api_key": dict(
                type="dict",
                options={
                    "api_key": dict(type="str", no_log=True),
                    "tenant_id": dict(type="str"),
                },
                no_log=False,
            ),
            "anthropic_compliance_api_key": dict(
                type="dict",
                options={
                    "compliance_api_key": dict(type="str", no_log=True),
                    "tenant_id": dict(type="str"),
                },
                no_log=False,
            ),
            "anthropic_workspace_api_key": dict(
                type="dict",
                options={
                    "api_key": dict(type="str", no_log=True),
                    "tenant_id": dict(type="str", required=True),
                },
                no_log=False,
            ),
        },
    ),
    "aws": dict(
        type="dict",
        options={
            "aws_iam_role": dict(
                type="dict",
                options={
                    "external_id": dict(type="str", required=True),
                    "role_arn": dict(type="str", required=True),
                },
            ),
        },
    ),
    "box": dict(
        type="dict",
        options={
            "box_server_authentication": dict(
                type="dict",
                options={
                    "enterprise_id": dict(type="str", required=True),
                },
            ),
        },
    ),
    "dlp_profiles": dict(type="list", elements="str"),
    "google_cloud_platform": dict(
        type="dict",
        options={
            "google_cloud_platform_service_account": dict(
                type="dict",
                options={
                    "service_account_key_json": dict(type="dict", no_log=True),
                },
            ),
        },
    ),
    "google_workspace": dict(
        type="dict",
        options={
            "google_domain_wide_delegation_service_account": dict(
                type="dict",
                options={
                    "administrator_email": dict(type="str", required=True),
                    "service_account_key_json": dict(type="dict", no_log=True),
                },
            ),
        },
    ),
    "name": dict(type="str"),
    "openai": dict(
        type="dict",
        options={
            "chatgpt_compliance_api_key": dict(
                type="dict",
                options={
                    "admin_api_key": dict(type="str", no_log=True),
                    "compliance_api_key": dict(type="str", no_log=True),
                    "organization_id": dict(type="str", required=True),
                    "project_api_key": dict(type="str", no_log=True),
                    "project_id": dict(type="str"),
                    "workspace_id": dict(type="str", required=True),
                },
                no_log=False,
            ),
            "chatgpt_standard_api_key": dict(
                type="dict",
                options={
                    "admin_api_key": dict(type="str", no_log=True),
                    "organization_id": dict(type="str", required=True),
                    "project_api_key": dict(type="str", no_log=True),
                    "project_id": dict(type="str"),
                },
                no_log=False,
            ),
        },
    ),
    "paused": dict(type="bool"),
    "permissions": dict(type="list", elements="str"),
    "use_cases": dict(type="list", elements="str", choices=["casb", "ces", "auto_remediation"]),
    "match_on": dict(type="list", elements="str", choices=["name"], default=["name"]),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=CasbIntegration)


if __name__ == "__main__":
    main()
