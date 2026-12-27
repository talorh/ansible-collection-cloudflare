#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: stream_key
short_description: Manage Cloudflare Stream signing keys
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates keys that sign the addresses of private videos.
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
      - The ID of an existing signing key.
      - Without it the module creates a new one on every run.
    type: str
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
  state:
    description:
      - Whether the signing key should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - Keys have no name. Without O(id), the module creates a key only when the account has none.
  - Cloudflare returns the private key only once, when it creates the key. Set C(no_log=true) on the task and
    store the key straight away.
  - The API token needs the C(Stream Write) permission.
  - Cloudflare can't list these objects, so keep the returned ID and pass it as O(id) next time.
seealso:
  - name: Cloudflare documentation for Stream signing keys
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/stream/viewing-videos/securing-your-stream/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Make sure there is a signing key
  talorh.cloudflare.stream_key:
    account_id: Example Bank
    state: present
  register: stream_signing_key
  no_log: true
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
        - Identifier.
      returned: when Cloudflare returns it
      type: str
    created:
      description:
        - The date and time a signing key was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-02T02:20:00Z'
    id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
      sample: 023e105f4ecef8ad9ca31a8372d0c353
    jwk:
      description:
        - The signing key in JWK format.
      returned: when Cloudflare returns it
      type: str
    key_id:
      description:
        - The unique identifier for the signing key.
      returned: when Cloudflare returns it
      type: str
    pem:
      description:
        - The signing key in PEM format.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.media import SigningKey
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "stream_key",
    "fields": {},
    "create": ["POST", "/accounts/{account_id}/stream/keys"],
    "delete": ["DELETE", "/accounts/{account_id}/stream/keys/{id}"],
    "list": "/accounts/{account_id}/stream/keys",
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=SigningKey)


if __name__ == "__main__":
    main()
