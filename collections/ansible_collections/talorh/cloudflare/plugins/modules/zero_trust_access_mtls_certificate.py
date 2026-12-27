#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_access_mtls_certificate
short_description: Manage Cloudflare Access mTLS certificates
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Adds the CA certificates that sign your client certificates, so Access can check them.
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
      - The ID of an existing CA certificate.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  associated_hostnames:
    description:
      - The hostnames that ask for a client certificate from this CA.
    type: list
    elements: str
  certificate:
    description:
      - The CA certificate in PEM format.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  name:
    description:
      - The name of the certificate.
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing CA certificate when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
    default:
      - name
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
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
      - Whether the CA certificate should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - 'The API token needs the C(Access: Mutual TLS Certificates Write) permission.'
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for Access mTLS certificates
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/access-controls/service-credentials/mutual-tls-authentication/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Ask partners for a client certificate
  talorh.cloudflare.zero_trust_access_mtls_certificate:
    account_id: Example Bank
    name: Partner CA
    certificate: '{{ lookup(''ansible.builtin.file'', ''files/partner-ca.pem'') }}'
    associated_hostnames:
      - partners.example.com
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
    associated_hostnames:
      description:
        - The hostnames that ask for a client certificate from this CA.
      returned: when Cloudflare returns it
      type: list
      elements: str
    certificate:
      description:
        - The CA certificate in PEM format.
      returned: when Cloudflare returns it
      type: str
    expires_on:
      description:
        - The expires on.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    fingerprint:
      description:
        - The MD5 fingerprint of the certificate.
      returned: when Cloudflare returns it
      type: str
      sample: MD5 Fingerprint=1E:80:0F:7A:FD:31:55:96:DE:D5:CB:E2:F0:91:F6:91
    id:
      description:
        - The ID of the application that will use this certificate.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name of the certificate.
      returned: when Cloudflare returns it
      type: str
      sample: Allow devs
    zone_id:
      description:
        - The Zone ID to use for this endpoint. Mutually exclusive with the Account ID.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.access import MtlsCertificate
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
)

DEFINITION = {
    "name": "zero_trust_access_mtls_certificate",
    "fields": {"associated_hostnames": {"unordered": True}, "certificate": {"hidden": True}, "name": {}},
    "create": ["POST", "/{scope}/access/certificates"],
    "read": ["GET", "/{scope}/access/certificates/{id}"],
    "update": ["PUT", "/{scope}/access/certificates/{id}"],
    "delete": ["DELETE", "/{scope}/access/certificates/{id}"],
    "list": "/{scope}/access/certificates",
    "match": ["name"],
    "required": ["certificate", "name"],
    "immutable": ["certificate"],
}

ARGUMENT_SPEC = {
    "account_id": dict(type="str"),
    "zone_id": dict(type="str"),
    "id": dict(type="str"),
    "associated_hostnames": dict(type="list", elements="str"),
    "certificate": dict(type="str"),
    "name": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["name"], default=["name"]),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(
        DEFINITION,
        ARGUMENT_SPEC,
        resource_class=MtlsCertificate,
        mutually_exclusive=[("account_id", "zone_id")],
        required_one_of=[("account_id", "zone_id")],
    )


if __name__ == "__main__":
    main()
