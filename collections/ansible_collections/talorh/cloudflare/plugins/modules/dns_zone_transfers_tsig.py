#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: dns_zone_transfers_tsig
short_description: Manage Cloudflare TSIG keys
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Stores the shared keys that sign zone transfers between Cloudflare and your nameservers.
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
      - The ID of an existing TSIG key.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  algo:
    description:
      - TSIG algorithm.
      - Required when the object doesn't exist yet.
    type: str
  name:
    description:
      - TSIG key name.
      - Required when the object doesn't exist yet.
    type: str
  secret:
    description:
      - TSIG secret.
      - Needed to create or change this, because Cloudflare doesn't return it.
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing TSIG key when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - algo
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
      - Whether the TSIG key should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Account Settings Write) permission.
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for TSIG keys
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/dns/zone-setups/zone-transfers/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Add a transfer key from Ansible Vault
  talorh.cloudflare.dns_zone_transfers_tsig:
    account_id: Example Bank
    name: tsig.example.com.
    algo: hmac-sha512.
    secret: '{{ vault_dns_tsig_secret }}'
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
    algo:
      description:
        - TSIG algorithm.
      returned: when Cloudflare returns it
      type: str
      sample: hmac-sha512.
    id:
      description:
        - The ID.
      returned: when Cloudflare returns it
      type: str
      sample: 69cd1e104af3e6ed3cb344f263fd0d5a
    name:
      description:
        - TSIG key name.
      returned: when Cloudflare returns it
      type: str
      sample: tsig.customer.cf.
    secret:
      description:
        - TSIG secret.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "dns_zone_transfers_tsig",
    "fields": {"algo": {}, "name": {"nocase": True}, "secret": {"secret": True, "needed": True}},
    "create": ["POST", "/accounts/{account_id}/secondary_dns/tsigs"],
    "read": ["GET", "/accounts/{account_id}/secondary_dns/tsigs/{id}"],
    "update": ["PUT", "/accounts/{account_id}/secondary_dns/tsigs/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/secondary_dns/tsigs/{id}"],
    "list": "/accounts/{account_id}/secondary_dns/tsigs",
    "match": ["name"],
    "required": ["algo", "name", "secret"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "algo": dict(type="str"),
    "name": dict(type="str"),
    "secret": dict(type="str", no_log=True),
    "match_on": dict(type="list", elements="str", choices=["algo", "name"], default=["name"]),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
