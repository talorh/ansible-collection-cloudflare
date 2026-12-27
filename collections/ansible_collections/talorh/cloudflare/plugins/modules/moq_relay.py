#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: moq_relay
short_description: Manage Cloudflare Media over QUIC relays
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates relays that pass live media from publishers to viewers over QUIC.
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
      - The ID of an existing relay.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  config:
    description:
      - Upstreams and lingering_subscribe are mutually exclusive.
    type: dict
    suboptions:
      lingering_subscribe:
        description:
          - The lingering subscribe.
        type: dict
        suboptions:
          enabled:
            description:
              - The enabled.
              - Cloudflare uses V(true) if you never set it.
            type: bool
          max_timeout_ms:
            description:
              - Relay-level ceiling on lingering subscribe timeout (ms). Default 30000.
              - Between 0 and 300000.
            type: int
      upstreams:
        description:
          - Upstreams are external MOQT server publishers that a relay falls back to when it has no local
            publisher for a requested namespace/track.
        type: dict
        suboptions:
          enabled:
            description:
              - The enabled.
              - Cloudflare uses V(false) if you never set it.
            type: bool
          upstreams:
            description:
              - Ordered list of upstream MOQT server publishers. Each entry is an object (not a bare string)
                so per-upstream configuration can be added in the future without another breaking change.
            type: list
            elements: dict
            suboptions:
              url:
                description:
                  - 'Upstream MOQT server publisher URL. Must be an absolute URL with a host and a scheme the
                    relay can dial: moqt:// (raw QUIC) or https:// (WebTransport). Validated on update (PUT);
                    rejected with 21013.'
                type: str
  name:
    description:
      - The name of the relay.
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing relay when O(id) isn't set.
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
      - Whether the relay should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(MoQ Write) permission.
seealso:
  - name: Cloudflare documentation for Media over QUIC relays
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/moq/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Create a relay for live sport
  talorh.cloudflare.moq_relay:
    account_id: Example Bank
    name: live-sport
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
    config:
      description:
        - Upstreams and lingering_subscribe are mutually exclusive.
      returned: when Cloudflare returns it
      type: dict
      contains:
        lingering_subscribe:
          description:
            - The lingering subscribe.
          returned: when Cloudflare returns it
          type: dict
          contains:
            enabled:
              description:
                - The enabled.
              returned: when Cloudflare returns it
              type: bool
            max_timeout_ms:
              description:
                - Relay-level ceiling on lingering subscribe timeout (ms). Default 30000.
              returned: when Cloudflare returns it
              type: int
        upstreams:
          description:
            - Upstreams are external MOQT server publishers that a relay falls back to when it has no local
              publisher for a requested namespace/track.
          returned: when Cloudflare returns it
          type: dict
          contains:
            enabled:
              description:
                - The enabled.
              returned: when Cloudflare returns it
              type: bool
            upstreams:
              description:
                - Ordered list of upstream MOQT server publishers. Each entry is an object (not a bare string)
                  so per-upstream configuration can be added in the future without another breaking change.
              returned: when Cloudflare returns it
              type: list
              elements: dict
              contains:
                url:
                  description:
                    - 'Upstream MOQT server publisher URL. Must be an absolute URL with a host and a scheme
                      the relay can dial: moqt:// (raw QUIC) or https:// (WebTransport). Validated on update
                      (PUT); rejected with 21013.'
                  returned: when Cloudflare returns it
                  type: str
    created:
      description:
        - The created.
      returned: when Cloudflare returns it
      type: str
    modified:
      description:
        - The modified.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name of the relay.
      returned: when Cloudflare returns it
      type: str
      sample: Production Live Stream
    status:
      description:
        - '"connected" when active, omitted otherwise.'
      returned: when Cloudflare returns it
      type: str
    token_publish_subscribe:
      description:
        - Full access token (publish + subscribe). Treat as sensitive.
      returned: when Cloudflare returns it
      type: str
    token_subscribe:
      description:
        - Subscribe-only token. Treat as sensitive.
      returned: when Cloudflare returns it
      type: str
    uid:
      description:
        - Server-generated unique identifier (32 hex chars).
      returned: when Cloudflare returns it
      type: str
      sample: a1b2c3d4e5f67890a1b2c3d4e5f67890
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.media import Relay
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "moq_relay",
    "fields": {
        "config": {
            "fields": {
                "lingering_subscribe": {"hidden": True, "fields": {"enabled": {}, "max_timeout_ms": {}}},
                "upstreams": {"fields": {"enabled": {}, "upstreams": {"fields": {"url": {}}}}},
            }
        },
        "name": {},
    },
    "create": ["POST", "/accounts/{account_id}/moq/relays"],
    "read": ["GET", "/accounts/{account_id}/moq/relays/{id}"],
    "update": ["PUT", "/accounts/{account_id}/moq/relays/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/moq/relays/{id}"],
    "list": "/accounts/{account_id}/moq/relays",
    "id": "uid",
    "match": ["name"],
    "required": ["name"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "config": dict(
        type="dict",
        options={
            "lingering_subscribe": dict(
                type="dict",
                options={
                    "enabled": dict(type="bool"),
                    "max_timeout_ms": dict(type="int"),
                },
            ),
            "upstreams": dict(
                type="dict",
                options={
                    "enabled": dict(type="bool"),
                    "upstreams": dict(
                        type="list",
                        elements="dict",
                        options={
                            "url": dict(type="str"),
                        },
                    ),
                },
            ),
        },
    ),
    "name": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["name"], default=["name"]),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=Relay)


if __name__ == "__main__":
    main()
