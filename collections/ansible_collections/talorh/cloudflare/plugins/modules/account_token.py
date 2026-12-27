#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: account_token
short_description: Manage Cloudflare account API tokens
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates API tokens that belong to the account rather than a person, so they keep working when someone
    leaves.
  - The token's value is only returned when it is created, so save it to a secret store in the same play.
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
      - The ID of an existing account API token.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  condition:
    description:
      - Limits on where the token can be used from.
    type: dict
    suboptions:
      request_ip:
        description:
          - Limits by client address.
        type: dict
        suboptions:
          in:
            description:
              - The token only works from these addresses or CIDR ranges.
            type: list
            elements: str
          not_in:
            description:
              - The token never works from these addresses or CIDR ranges.
            type: list
            elements: str
  expires_on:
    description:
      - When the token stops working, such as V(2027-06-30T00:00:00Z).
    type: str
  name:
    description:
      - The name of the token.
      - Required when the object doesn't exist yet.
    type: str
  not_before:
    description:
      - When the token starts working, such as V(2027-01-01T00:00:00Z).
    type: str
  policies:
    description:
      - What the token can do.
      - Required when the object doesn't exist yet.
    type: list
    elements: dict
    suboptions:
      effect:
        description:
          - Whether the policy allows or denies the permissions.
        type: str
        choices:
          - allow
          - deny
        required: true
      permission_groups:
        description:
          - The permissions the policy covers.
        type: list
        elements: dict
        required: true
        suboptions:
          id:
            description:
              - The ID of the permission group. Set this or O(policies.permission_groups.name).
            type: str
          name:
            description:
              - The name of the permission group, such as V(DNS Write). Set this or
                O(policies.permission_groups.id).
            type: str
      resources:
        description:
          - What the permissions apply to. Each key is a resource, such as
            V(com.cloudflare.api.account.zone.<zone ID>), and each value is usually V(*).
        type: dict
        required: true
  status:
    description:
      - Whether the token works.
    type: str
    choices:
      - active
      - disabled
      - expired
  match_on:
    description:
      - The options that identify an existing account API token when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
    default:
      - name
  state:
    description:
      - Whether the account API token should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - Set C(no_log=true) on the task that creates a token, because the result holds its value.
  - The API token needs the C(Account API Tokens Write) permission.
seealso:
  - name: Cloudflare documentation for account API tokens
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/fundamentals/api/get-started/account-owned-tokens/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Create a token that can only change DNS in one zone
  talorh.cloudflare.account_token:
    account_id: Example Bank
    name: ansible-dns
    expires_on: '2027-06-30T00:00:00Z'
    condition:
      request_ip:
        in:
          - 192.0.2.0/24
    policies:
      - effect: allow
        permission_groups:
          - name: DNS Write
          - name: Zone Read
        resources:
          com.cloudflare.api.account.zone.0b1c2d3e4f5061728394a5b6c7d8e9f0: '*'
    state: present
  no_log: true
  register: dns_token
- name: Turn off a token without deleting it
  talorh.cloudflare.account_token:
    account_id: Example Bank
    name: ansible-dns
    status: disabled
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
        - Account identifier tag.
      returned: when Cloudflare returns it
      type: str
    condition:
      description:
        - Limits on where the token can be used from.
      returned: when Cloudflare returns it
      type: dict
      contains:
        request_ip:
          description:
            - Limits by client address.
          returned: when Cloudflare returns it
          type: dict
          contains:
            in:
              description:
                - The token only works from these addresses or CIDR ranges.
              returned: when Cloudflare returns it
              type: list
              elements: str
            not_in:
              description:
                - The token never works from these addresses or CIDR ranges.
              returned: when Cloudflare returns it
              type: list
              elements: str
    creator_email_at_creation:
      description:
        - The email address of the user who created the token at the time of creation. Only present for
          Account Owned API Tokens when a creator email was available.
      returned: when Cloudflare returns it
      type: str
      sample: user@example.com
    expires_on:
      description:
        - When the token stops working, such as V(2027-06-30T00:00:00Z).
      returned: when Cloudflare returns it
      type: str
      sample: '2020-01-01T00:00:00Z'
    id:
      description:
        - Token identifier tag.
      returned: when Cloudflare returns it
      type: str
      sample: ed17574386854bf78a67040be0a770b0
    issued_on:
      description:
        - The time on which the token was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2018-07-01T05:20:00Z'
    last_used_on:
      description:
        - Last time the token was used.
      returned: when Cloudflare returns it
      type: str
      sample: '2020-01-02T12:34:00Z'
    modified_on:
      description:
        - Last time the token was modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2018-07-02T05:20:00Z'
    name:
      description:
        - The name of the token.
      returned: when Cloudflare returns it
      type: str
      sample: readonly token
    not_before:
      description:
        - When the token starts working, such as V(2027-01-01T00:00:00Z).
      returned: when Cloudflare returns it
      type: str
      sample: '2018-07-01T05:20:00Z'
    policies:
      description:
        - What the token can do.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        effect:
          description:
            - Whether the policy allows or denies the permissions.
          returned: when Cloudflare returns it
          type: str
        permission_groups:
          description:
            - The permissions the policy covers.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            id:
              description:
                - The ID of the permission group. Set this or V(name).
              returned: when Cloudflare returns it
              type: str
            name:
              description:
                - The name of the permission group, such as V(DNS Write). Set this or V(id).
              returned: when Cloudflare returns it
              type: str
        resources:
          description:
            - What the permissions apply to. Each key is a resource, such as
              V(com.cloudflare.api.account.zone.<zone ID>), and each value is usually V(*).
          returned: when Cloudflare returns it
          type: dict
    provisioner_id:
      description:
        - The identifier of the service that provisioned the token. For an OAuth-provisioned token, this is
          the OAuth client identifier. Present when V(provisioner_type) is present and null when the
          identifier is unavailable.
      returned: when Cloudflare returns it
      type: str
      sample: a1b2c3d4e5f6a1b2c3d4e5f6a1b2c3d4
    provisioner_type:
      description:
        - The type of service that provisioned the token. Only present for provisioned Account Owned API
          Tokens.
      returned: when Cloudflare returns it
      type: str
      sample: com.cloudflare.api.oauthtoken
    status:
      description:
        - Whether the token works.
      returned: when Cloudflare returns it
      type: str
      sample: active
    token_prefix:
      description:
        - The prefix of the token value, before the first underscore. Use it with V(token_suffix) to identify
          a token. Only present for tokens created or rolled after this field was added.
      returned: when Cloudflare returns it
      type: str
      sample: cfat
    token_suffix:
      description:
        - The last 4 characters of the token value. Use it with V(token_prefix) to identify a token. It is not
          unique. Only present for tokens created or rolled after this field was added.
      returned: when Cloudflare returns it
      type: str
      sample: a1b2
    value:
      description:
        - The token itself. Cloudflare only returns it when the token is created.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.accounts import AccountToken
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "account_token",
    "fields": {
        "condition": {"fields": {"request_ip": {"fields": {"in": {"unordered": True}, "not_in": {"unordered": True}}}}},
        "expires_on": {},
        "name": {},
        "not_before": {},
        "policies": {
            "unordered": True,
            "fields": {
                "effect": {"nocase": True},
                "permission_groups": {"unordered": True, "fields": {"id": {}}},
                "resources": {"map": True},
            },
        },
        "status": {"nocase": True},
    },
    "create": ["POST", "/accounts/{account_id}/tokens"],
    "read": ["GET", "/accounts/{account_id}/tokens/{id}"],
    "update": ["PUT", "/accounts/{account_id}/tokens/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/tokens/{id}"],
    "list": "/accounts/{account_id}/tokens",
    "match": ["name"],
    "required": ["name", "policies"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "condition": dict(
        type="dict",
        options={
            "request_ip": dict(
                type="dict",
                options={
                    "in": dict(type="list", elements="str"),
                    "not_in": dict(type="list", elements="str"),
                },
            ),
        },
    ),
    "expires_on": dict(type="str"),
    "name": dict(type="str"),
    "not_before": dict(type="str"),
    "policies": dict(
        type="list",
        elements="dict",
        options={
            "effect": dict(type="str", choices=["allow", "deny"], required=True),
            "permission_groups": dict(
                type="list",
                elements="dict",
                required=True,
                options={
                    "id": dict(type="str"),
                    "name": dict(type="str"),
                },
            ),
            "resources": dict(type="dict", required=True),
        },
    ),
    "status": dict(type="str", choices=["active", "disabled", "expired"]),
    "match_on": dict(type="list", elements="str", choices=["name"], default=["name"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=AccountToken)


if __name__ == "__main__":
    main()
