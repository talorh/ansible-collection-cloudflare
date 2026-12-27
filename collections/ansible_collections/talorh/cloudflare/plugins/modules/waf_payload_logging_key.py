#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: waf_payload_logging_key
short_description: Manage Cloudflare WAF payload logging keys
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Sets the public key that encrypts the part of a request that a managed rule matched, so only you can read
    it.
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
  public_key:
    description:
      - The public key.
      - Required when the object doesn't exist yet.
    type: str
  state:
    description:
      - Whether the payload logging key should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs at least one of these permissions, depending on what you manage - C(Account WAF
    Write), C(Zone WAF Write).
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for WAF payload logging keys
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/waf/managed-rules/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Encrypt matched payloads
  talorh.cloudflare.waf_payload_logging_key:
    zone_id: example.com
    public_key: Ycig/Zr/pZmklmFUN99nr+taURlYItL91g+NcHGYpB8=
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
        - The Account ID to use for this endpoint. Mutually exclusive with the Zone ID.
      returned: when Cloudflare returns it
      type: str
    public_key:
      description:
        - The public key.
      returned: when Cloudflare returns it
      type: str
      sample: Ycig/Zr/pZmklmFUN99nr+taURlYItL91g+NcHGYpB8=
    zone_id:
      description:
        - The Zone ID to use for this endpoint. Mutually exclusive with the Account ID.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module

DEFINITION = {
    "name": "waf_payload_logging_key",
    "fields": {"public_key": {}},
    "create": ["PUT", "/{scope}/firewall/payload_logging/key"],
    "read": ["GET", "/{scope}/firewall/payload_logging/key"],
    "update": ["PUT", "/{scope}/firewall/payload_logging/key"],
    "delete": ["DELETE", "/{scope}/firewall/payload_logging/key"],
    "required": ["public_key"],
}

ARGUMENT_SPEC = {
    "account_id": dict(type="str"),
    "zone_id": dict(type="str"),
    "public_key": dict(type="str", no_log=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(
        DEFINITION,
        ARGUMENT_SPEC,
        mutually_exclusive=[("account_id", "zone_id")],
        required_one_of=[("account_id", "zone_id")],
    )


if __name__ == "__main__":
    main()
