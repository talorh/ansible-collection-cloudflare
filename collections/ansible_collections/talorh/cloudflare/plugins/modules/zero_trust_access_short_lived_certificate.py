#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_access_short_lived_certificate
short_description: Manage Cloudflare Access SSH certificates
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates the certificate authority that signs short-lived SSH certificates for an application.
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
  app_id:
    description:
      - The ID or name of the Access application.
    type: str
    required: true
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
  state:
    description:
      - Whether the SSH certificate authority should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - 'The API token needs the C(Access: Apps and Policies Write) permission.'
seealso:
  - name: Cloudflare documentation for Access SSH certificates
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/access-controls/applications/non-http/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Create a certificate authority for the SSH application
  talorh.cloudflare.zero_trust_access_short_lived_certificate:
    account_id: Example Bank
    app_id: '{{ ssh_application.id }}'
    state: present
  register: ssh_ca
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
    aud:
      description:
        - The Application Audience (AUD) tag. Identifies the application associated with the CA.
      returned: when Cloudflare returns it
      type: str
      sample: 737646a56ab1df6ec9bddc7e5ca84eaf3b0768850f3ffb5d74f1534911fe3893
    public_key:
      description:
        - The public key to add to your SSH server configuration.
      returned: when Cloudflare returns it
      type: str
      sample: ecdsa-sha2-nistp256
        xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx=
        open-ssh-ca@cloudflareaccess.org
    zone_id:
      description:
        - The Zone ID to use for this endpoint. Mutually exclusive with the Account ID.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module

DEFINITION = {
    "name": "zero_trust_access_short_lived_certificate",
    "fields": {},
    "create": ["POST", "/{scope}/access/apps/{app_id}/ca"],
    "read": ["GET", "/{scope}/access/apps/{app_id}/ca"],
    "delete": ["DELETE", "/{scope}/access/apps/{app_id}/ca"],
    "path_refs": {"app_id": "access_application"},
    "targets": {
        "access_application": {
            "label": "Access application",
            "list": "/{scope}/access/apps",
            "name": "name",
            "id": "id",
        }
    },
}

ARGUMENT_SPEC = {
    "account_id": dict(type="str"),
    "zone_id": dict(type="str"),
    "app_id": dict(type="str", required=True),
    "recreate": dict(type="bool", default=False),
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
