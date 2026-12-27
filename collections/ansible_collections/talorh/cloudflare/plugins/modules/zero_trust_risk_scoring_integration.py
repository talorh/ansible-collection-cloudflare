#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_risk_scoring_integration
short_description: Manage Cloudflare risk score sharing
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Sends the risk scores of your users to Okta.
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
      - The ID of an existing risk score integration.
      - You only need it to change O(integration_type) and O(tenant_url), or when more than one object matches
        O(match_on).
    type: str
  active:
    description:
      - Whether Cloudflare sends the scores.
    type: bool
  integration_type:
    description:
      - The integration type.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - Okta
  reference_id:
    description:
      - The ID or name of the Okta identity provider in Cloudflare.
    type: str
  tenant_url:
    description:
      - The address of your Okta organisation, such as V(https://example.okta.com).
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing risk score integration when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - integration_type
      - reference_id
      - tenant_url
    default:
      - integration_type
      - tenant_url
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
  state:
    description:
      - Whether the risk score integration should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Zero Trust Write) permission.
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for risk score sharing
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/team-and-resources/users/risk-score/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Send risk scores to Okta
  talorh.cloudflare.zero_trust_risk_scoring_integration:
    account_id: Example Bank
    integration_type: Okta
    tenant_url: https://example.okta.com
    reference_id: '{{ okta.id }}'
    active: true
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
    account_tag:
      description:
        - The Cloudflare account tag.
      returned: when Cloudflare returns it
      type: str
    active:
      description:
        - Whether Cloudflare sends the scores.
      returned: when Cloudflare returns it
      type: bool
    created_at:
      description:
        - When the integration was created in RFC3339 format.
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - The id of the integration, a UUIDv4.
      returned: when Cloudflare returns it
      type: str
    integration_type:
      description:
        - The integration type.
      returned: when Cloudflare returns it
      type: str
    reference_id:
      description:
        - The ID of the Okta identity provider in Cloudflare.
      returned: when Cloudflare returns it
      type: str
    tenant_url:
      description:
        - The address of your Okta organisation, such as V(https://example.okta.com).
      returned: when Cloudflare returns it
      type: str
    well_known_url:
      description:
        - The URL for the Shared Signals Framework configuration, e.g.
          "/.well-known/sse-configuration/{integration_uuid}/".
          U(https://openid.net/specs/openid-sse-framework-1_0.html#rfc.section.6.2.1).
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_risk_scoring_integration",
    "fields": {
        "active": {},
        "integration_type": {"nocase": True},
        "reference_id": {"ref": "identity_provider"},
        "tenant_url": {},
    },
    "create": ["POST", "/accounts/{account_id}/zt_risk_scoring/integrations"],
    "read": ["GET", "/accounts/{account_id}/zt_risk_scoring/integrations/{id}"],
    "update": ["PUT", "/accounts/{account_id}/zt_risk_scoring/integrations/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/zt_risk_scoring/integrations/{id}"],
    "list": "/accounts/{account_id}/zt_risk_scoring/integrations",
    "match": ["integration_type", "tenant_url"],
    "required": ["integration_type", "tenant_url"],
    "immutable": ["integration_type"],
    "targets": {
        "identity_provider": {
            "label": "identity provider",
            "list": "/{scope}/access/identity_providers",
            "name": "name",
            "id": "id",
        }
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "active": dict(type="bool"),
    "integration_type": dict(type="str", choices=["Okta"]),
    "reference_id": dict(type="str"),
    "tenant_url": dict(type="str"),
    "match_on": dict(
        type="list",
        elements="str",
        choices=["integration_type", "reference_id", "tenant_url"],
        default=["integration_type", "tenant_url"],
    ),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
