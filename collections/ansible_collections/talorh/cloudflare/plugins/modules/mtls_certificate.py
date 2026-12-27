#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: mtls_certificate
short_description: Manage Cloudflare mTLS certificates
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Uploads a certificate authority, or a certificate with its key, for mutual TLS across the account.
  - Use a CA to check client certificates, and a certificate with a key for Workers and Gateway to present.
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
      - The ID of an existing mTLS certificate.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  ca:
    description:
      - Whether this is a certificate authority.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: bool
  certificates:
    description:
      - The certificate in PEM format, followed by any intermediates.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  name:
    description:
      - A name for the certificate. The module uses it to find the certificate again.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  private_key:
    description:
      - The private key in PEM format. Leave it out for a certificate authority.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  match_on:
    description:
      - The options that identify an existing mTLS certificate when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - certificates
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
      - Whether the mTLS certificate should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - 'The API token needs the C(Account: SSL and Certificates Write) permission.'
seealso:
  - name: Cloudflare documentation for mTLS certificates
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/ssl/client-certificates/byo-ca/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Upload the CA that signs our device certificates
  talorh.cloudflare.mtls_certificate:
    account_id: Example Bank
    name: device-ca
    ca: true
    certificates: '{{ lookup(''ansible.builtin.file'', ''files/device-ca.pem'') }}'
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
        - Identifier.
      returned: when Cloudflare returns it
      type: str
    ca:
      description:
        - Whether this is a certificate authority.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    certificates:
      description:
        - The certificate in PEM format, followed by any intermediates.
      returned: when Cloudflare returns it
      type: str
      sample: |-
        -----BEGIN CERTIFICATE-----
        MIIDmDCCAoCgAwIBAgIUKTOAZNjcXVZRj4oQt0SHsl1c1vMwDQYJKoZIhvcNAQEL
        BQAwUTELMAkGA1UEBhMCVVMxFjAUBgNVBAgMDVNhbiBGcmFuY2lzY28xEzARBgNV
        BAcMCkNhbGlmb3JuaWExFTATBgNVBAoMDEV4YW1wbGUgSW5jLjAgFw0yMjExMjIx
        NjU5NDdaGA8yMTIyMTAyOTE2NTk0N1owUTELMAkGA1UEBhMCVVMxFjAUBgNVBAgM
        DVNhbiBGcmFuY2lzY28xEzARBgNVBAcMCkNhbGlmb3JuaWExFTATBgNVBAoMDEV4
        YW1wbGUgSW5jLjCCASIwDQYJKoZIhvcNAQEBBQADggEPADCCAQoCggEBAMRcORwg
        JFTdcG/2GKI+cFYiOBNDKjCZUXEOvXWY42BkH9wxiMT869CO+enA1w5pIrXow6kC
        M1sQspHHaVmJUlotEMJxyoLFfA/8Kt1EKFyobOjuZs2SwyVyJ2sStvQuUQEosULZ
        CNGZEqoH5g6zhMPxaxm7ZLrrsDZ9maNGVqo7EWLWHrZ57Q/5MtTrbxQL+eXjUmJ9
        K3kS+3uEwMdqR6Z3BluU1ivanpPc1CN2GNhdO0/hSY4YkGEnuLsqJyDd3cIiB1Mx
        uCBJ4ZaqOd2viV1WcP3oU3dxVPm4MWyfYIldMWB14FahScxLhWdRnM9YZ/i9IFcL
        ypXsuz7DjrJPtPUCAwEAAaNmMGQwHQYDVR0OBBYEFP5JzLUawNF+c3AXsYTEWHh7
        z2czMB8GA1UdIwQYMBaAFP5JzLUawNF+c3AXsYTEWHh7z2czMA4GA1UdDwEB/wQE
        AwIBBjASBgNVHRMBAf8ECDAGAQH/AgEBMA0GCSqGSIb3DQEBCwUAA4IBAQBc+Be7
        NDhpE09y7hLPZGRPl1cSKBw4RI0XIv6rlbSTFs5EebpTGjhx/whNxwEZhB9HZ711
        1Oa1YlT8xkI9DshB78mjAHCKBAJ76moK8tkG0aqdYpJ4ZcJTVBB7l98Rvgc7zfTi
        i7WemTy72deBbSeiEtXavm4EF0mWjHhQ5Nxpnp00Bqn5g1x8CyTDypgmugnep+xG
        +iFzNmTdsz7WI9T/7kDMXqB7M/FPWBORyS98OJqNDswCLF8bIZYwUBEe+bRHFomo
        ShMzaC3tvim7WCb16noDkSTMlfKO4pnvKhpcVdSgwcruATV7y+W+Lvmz2OT/Gui4
        JhqeoTewsxndhDDE
        -----END CERTIFICATE-----
    expires_on:
      description:
        - When the certificate expires.
      returned: when Cloudflare returns it
      type: str
      sample: '2122-10-29T16:59:47Z'
    id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
      sample: 2458ce5a-0c35-4c7f-82c7-8e9487d3ff60
    issuer:
      description:
        - The certificate authority that issued the certificate.
      returned: when Cloudflare returns it
      type: str
      sample: O=Example Inc.,L=California,ST=San Francisco,C=US
    name:
      description:
        - A name for the certificate. The module uses it to find the certificate again.
      returned: when Cloudflare returns it
      type: str
      sample: example_ca_cert
    private_key:
      description:
        - The private key in PEM format. Leave it out for a certificate authority.
      returned: when Cloudflare returns it
      type: str
    serial_number:
      description:
        - The certificate serial number.
      returned: when Cloudflare returns it
      type: str
      sample: '235217144297995885180570755458463043449861756659'
    signature:
      description:
        - The type of hash used for the certificate.
      returned: when Cloudflare returns it
      type: str
      sample: SHA256WithRSA
    updated_at:
      description:
        - This is the time the certificate was updated.
      returned: when Cloudflare returns it
      type: str
      sample: '2022-11-22T17:32:30.467938Z'
    uploaded_on:
      description:
        - This is the time the certificate was uploaded.
      returned: when Cloudflare returns it
      type: str
      sample: '2022-11-22T17:32:30.467938Z'
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "mtls_certificate",
    "fields": {"ca": {}, "certificates": {}, "name": {}, "private_key": {"secret": True}},
    "create": ["POST", "/accounts/{account_id}/mtls_certificates"],
    "read": ["GET", "/accounts/{account_id}/mtls_certificates/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/mtls_certificates/{id}"],
    "list": "/accounts/{account_id}/mtls_certificates",
    "match": ["name"],
    "required": ["ca", "certificates", "name"],
    "immutable": ["ca", "certificates", "name", "private_key"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "ca": dict(type="bool"),
    "certificates": dict(type="str"),
    "name": dict(type="str"),
    "private_key": dict(type="str", no_log=True),
    "match_on": dict(type="list", elements="str", choices=["certificates", "name"], default=["name"]),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
