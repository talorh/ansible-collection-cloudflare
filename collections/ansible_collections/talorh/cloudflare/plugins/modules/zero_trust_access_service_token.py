#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_access_service_token
short_description: Manage Cloudflare Access service tokens
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates tokens that let programs through Access without a person signing in.
extends_documentation_fragment:
  - talorh.cloudflare.auth
  - talorh.cloudflare.attributes
options:
  account_id:
    description:
      - The ID or name of the account.
      - Set this for an account, or O(zone_id) instead. Exactly one is required.
    type: str
  zone_id:
    description:
      - The ID or name of the zone.
      - Set this for a zone, or O(account_id) instead. Exactly one is required.
    type: str
  id:
    description:
      - The ID of an existing service token.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  duration:
    description:
      - How long the token is valid, in hours, such as V(8760h). Use V(forever) for a token that doesn't
        expire.
    type: str
  enabled:
    description:
      - Whether the service token is enabled. A disabled service token cannot be used to authenticate; both
        its current and previous V(client_secret) stop being accepted, but the token itself is preserved and
        can be re-enabled. A service token reported as leaked is disabled automatically and cannot be
        re-enabled until its secret is rotated; attempting to do so returns a 409. Defaults to enabled when
        omitted on create.
    type: bool
  name:
    description:
      - The name of the token.
      - Required when the object doesn't exist yet.
    type: str
  tags:
    description:
      - Tags associated with the service token, as key-value pairs. On update, replaces all existing tags.
    type: dict
  previous_client_secret_expires_at:
    description:
      - When the old secret stops working after O(rotate), such as V(2026-12-31T00:00:00Z). By default it
        stops straight away.
    type: str
  rotate:
    description:
      - Whether to replace the secret of an existing token. Every run with this option makes a new secret, so
        set it with V(--extra-vars) when you need it.
      - Cloudflare uses V(false) if you never set it.
    type: bool
    default: false
  match_on:
    description:
      - The options that identify an existing service token when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - duration
      - name
    default:
      - name
  state:
    description:
      - Whether the service token should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - Cloudflare returns C(client_secret) only when it creates or rotates the token. Set C(no_log=true) on the
    task and store the secret straight away.
  - 'The API token needs the C(Access: Service Tokens Write) permission.'
seealso:
  - name: Cloudflare documentation for Access service tokens
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/access-controls/service-credentials/service-tokens/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Create a token for the monitoring service
  talorh.cloudflare.zero_trust_access_service_token:
    account_id: Example Bank
    name: monitoring
    duration: 8760h
    state: present
  no_log: true
  register: monitoring_token
- name: Replace the secret, and accept the old one for a while
  talorh.cloudflare.zero_trust_access_service_token:
    account_id: Example Bank
    name: monitoring
    rotate: true
    previous_client_secret_expires_at: '2027-01-08T00:00:00Z'
    state: present
  no_log: true
  register: monitoring_token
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
        - The Account ID to use for this endpoint. Mutually exclusive with the Zone ID.
      returned: when Cloudflare returns it
      type: str
    client_id:
      description:
        - The Client ID for the service token. Access will check for this value in the V(CF-Access-Client-ID)
          request header.
      returned: when Cloudflare returns it
      type: str
      sample: 88bf3b6d86161464f6509f7219099e57.access.example.com
    client_secret:
      description:
        - The Client Secret for the service token. Access will check for this value in the
          V(CF-Access-Client-Secret) request header.
      returned: when Cloudflare returns it
      type: str
    duration:
      description:
        - How long the token is valid, in hours, such as V(8760h). Use V(forever) for a token that doesn't
          expire.
      returned: when Cloudflare returns it
      type: str
      sample: 60m
    enabled:
      description:
        - Whether the service token is enabled. A disabled service token cannot be used to authenticate; both
          its current and previous V(client_secret) stop being accepted, but the token itself is preserved and
          can be re-enabled. A service token reported as leaked is disabled automatically and cannot be
          re-enabled until its secret is rotated; attempting to do so returns a 409. Defaults to enabled when
          omitted on create.
      returned: when Cloudflare returns it
      type: bool
    expires_at:
      description:
        - The expires at.
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - The ID of the service token.
      returned: when Cloudflare returns it
      type: str
    leak_report_url:
      description:
        - Where the leaked V(client_secret) was found, if provided by the reporter. Omitted if the token has
          not been reported as leaked.
      returned: when Cloudflare returns it
      type: str
    leak_reported_at:
      description:
        - When a secret scanning partner reported this service token's V(client_secret) as leaked. A leaked
          service token is disabled and must be rotated before it can be re-enabled. Cleared once the secret
          is rotated. Omitted if the token has not been reported as leaked.
      returned: when Cloudflare returns it
      type: str
    leak_reporter:
      description:
        - The secret scanning partner that reported the leak. Omitted if the token has not been reported as
          leaked.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name of the token.
      returned: when Cloudflare returns it
      type: str
      sample: CI/CD token
    previous_client_secret_expires_at:
      description:
        - When the old secret stops working after V(rotate), such as V(2026-12-31T00:00:00Z). By default it
          stops straight away.
      returned: when Cloudflare returns it
      type: str
    tags:
      description:
        - Tags associated with the service token, as key-value pairs. On update, replaces all existing tags.
      returned: when Cloudflare returns it
      type: dict
    zone_id:
      description:
        - The Zone ID to use for this endpoint. Mutually exclusive with the Account ID.
      returned: when Cloudflare returns it
      type: str
    rotate:
      description:
        - Whether to replace the secret of an existing token. Every run with this option makes a new secret,
          so set it with V(--extra-vars) when you need it.
      returned: when Cloudflare returns it
      type: bool
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.access import ServiceToken
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
)

DEFINITION = {
    "name": "zero_trust_access_service_token",
    "fields": {"duration": {"duration": True}, "enabled": {}, "name": {}, "tags": {"map": True}},
    "create": ["POST", "/{scope}/access/service_tokens"],
    "read": ["GET", "/{scope}/access/service_tokens/{id}"],
    "update": ["PUT", "/{scope}/access/service_tokens/{id}"],
    "delete": ["DELETE", "/{scope}/access/service_tokens/{id}"],
    "list": "/{scope}/access/service_tokens",
    "match": ["name"],
    "required": ["name"],
    "defaults": {"duration": "8760h"},
}

ARGUMENT_SPEC = {
    "account_id": dict(type="str"),
    "zone_id": dict(type="str"),
    "id": dict(type="str"),
    "duration": dict(type="str"),
    "enabled": dict(type="bool"),
    "name": dict(type="str"),
    "tags": dict(type="dict"),
    "previous_client_secret_expires_at": dict(type="str", no_log=False),
    "rotate": dict(type="bool", default=False),
    "match_on": dict(type="list", elements="str", choices=["duration", "name"], default=["name"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(
        DEFINITION,
        ARGUMENT_SPEC,
        resource_class=ServiceToken,
        mutually_exclusive=[("account_id", "zone_id")],
        required_one_of=[("account_id", "zone_id")],
    )


if __name__ == "__main__":
    main()
