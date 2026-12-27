#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_gateway_certificate
short_description: Manage Cloudflare Gateway certificates
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates and turns on the certificate that Gateway inspects HTTPS traffic with.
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
      - The ID of an existing Gateway certificate.
      - Without it the module creates a new one on every run.
    type: str
  region:
    description:
      - 'Pin the generated certificate authority''s key material to one of the account''s selected Data
        Localization Suite regions. Important: This field is only settable during certificate creation.
        Certificates become immutable after creation - use the V(/activate) and V(/deactivate) endpoints to
        manage certificate lifecycle.'
    type: str
  validity_period_days:
    description:
      - How many days a new certificate is valid. The default is five years.
    type: int
  activate:
    description:
      - Whether Cloudflare can use the certificate. Choose the one to use with
        V(talorh.cloudflare.zero_trust_gateway_settings).
    type: bool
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
      - Whether the Gateway certificate should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - Certificates have no name. Without O(id), the module uses the newest certificate that Cloudflare made, and
    only creates one when there is none.
  - A new certificate must be installed on your devices before you use it to inspect traffic.
  - The API token needs the C(Zero Trust Write) permission.
  - Cloudflare can't list these objects, so keep the returned ID and pass it as O(id) next time.
seealso:
  - name: Cloudflare documentation for Gateway certificates
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/user-side-certificates/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Make sure there is a certificate, and that it can be used
  talorh.cloudflare.zero_trust_gateway_certificate:
    account_id: Example Bank
    activate: true
    state: present
  register: gateway_certificate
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
        - Specify the Cloudflare account identifier.
      returned: when Cloudflare returns it
      type: str
    activate:
      description:
        - Whether Cloudflare can use the certificate. Choose the one to use with
          V(talorh.cloudflare.zero_trust_gateway_settings).
      returned: when Cloudflare returns it
      type: bool
    binding_status:
      description:
        - Indicate the read-only deployment status of the certificate on Cloudflare's edge. Gateway TLS
          interception can use certificates in the 'available' (previously called 'active') state.
      returned: when Cloudflare returns it
      type: str
    certificate:
      description:
        - Provide the CA certificate (read-only).
      returned: when Cloudflare returns it
      type: str
      sample: '-----BEGIN
        CERTIFICATE-----\nMIIDmDCCAoCgAwIBAgIUKTOAZNjcXVZRj4oQt0SHsl1c1vMwDQYJKoZIhvcNAQELBQAwUTELMAkGA1UEBhMCVVMxFjAUBgNVBAgMDVNhbiBGcmFuY2lzY28xEzARBgNVBAcMCkNhbGlmb3JuaWExFTATBgNVBAoMDEV4YW1wbGUgSW5jLjAgFw0yMjExMjIxNjU5NDdaGA8yMTIyMTAyOTE2NTk0N1owUTELMAkGA1UEBhMCVVMxFjAUBgNVBAgMDVNhbiBGcmFuY2lzY28xEzARBgNVBAcMCkNhbGlmb3JuaWExFTATBgNVBAoMDEV4YW1wbGUgSW5jLjCCASIwDQYJKoZIhvcNAQEBBQADggEPADCCAQoCggEBAMRcORwgJFTdcG/2GKI+cFYiOBNDKjCZUXEOvXWY42BkH9wxiMT869CO+enA1w5pIrXow6kCM1sQspHHaVmJUlotEMJxyoLFfA/8Kt1EKFyobOjuZs2SwyVyJ2sStvQuUQEosULZCNGZEqoH5g6zhMPxaxm7ZLrrsDZ9maNGVqo7EWLWHrZ57Q/5MtTrbxQL+eXjUmJ9K3kS+3uEwMdqR6Z3BluU1ivanpPc1CN2GNhdO0/hSY4YkGEnuLsqJyDd3cIiB1MxuCBJ4ZaqOd2viV1WcP3oU3dxVPm4MWyfYIldMWB14FahScxLhWdRnM9YZ/i9IFcLypXsuz7DjrJPtPUCAwEAAaNmMGQwHQYDVR0OBBYEFP5JzLUawNF+c3AXsYTEWHh7z2czMB8GA1UdIwQYMBaAFP5JzLUawNF+c3AXsYTEWHh7z2czMA4GA1UdDwEB/wQEAwIBBjASBgNVHRMBAf8ECDAGAQH/AgEBMA0GCSqGSIb3DQEBCwUAA4IBAQBc+Be7NDhpE09y7hLPZGRPl1cSKBw4RI0XIv6rlbSTFs5EebpTGjhx/whNxwEZhB9HZ7111Oa1YlT8xkI9DshB78mjAHCKBAJ76moK8tkG0aqdYpJ4ZcJTVBB7l98Rvgc7zfTii7WemTy72deBbSeiEtXavm4EF0mWjHhQ5Nxpnp00Bqn5g1x8CyTDypgmugnep+xG+iFzNmTdsz7WI9T/7kDMXqB7M/FPWBORyS98OJqNDswCLF8bIZYwUBEe+bRHFomoShMzaC3tvim7WCb16noDkSTMlfKO4pnvKhpcVdSgwcruATV7y+W+Lvmz2OT/Gui4JhqeoTewsxndhDDE\n-----END
        CERTIFICATE-----\n'
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    expires_on:
      description:
        - The expires on.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    fingerprint:
      description:
        - Provide the SHA256 fingerprint of the certificate (read-only).
      returned: when Cloudflare returns it
      type: str
      sample: E9:19:49:AA:DD:D8:1E:C1:20:2A:D8:22:BF:A5:F8:FC:1A:F7:10:9F:C7:5B:69:AB:0:31:91:8B:61:B4:BF:1C
    id:
      description:
        - Identify the certificate with a UUID.
      returned: when Cloudflare returns it
      type: str
      sample: f174e90a-fafe-4643-bbbc-4a0ed4fc8415
    in_use:
      description:
        - Indicate whether Gateway TLS interception uses this certificate (read-only). You cannot set this
          value directly. To configure interception, use the Gateway configuration setting named
          V(certificate) (read-only).
      returned: when Cloudflare returns it
      type: bool
    issuer_org:
      description:
        - Indicate the organization that issued the certificate (read-only).
      returned: when Cloudflare returns it
      type: str
      sample: Example Inc.
    issuer_raw:
      description:
        - Provide the entire issuer field of the certificate (read-only).
      returned: when Cloudflare returns it
      type: str
      sample: O=Example Inc.,L=California,ST=San Francisco,C=US
    region:
      description:
        - 'Pin the generated certificate authority''s key material to one of the account''s selected Data
          Localization Suite regions. Important: This field is only settable during certificate creation.
          Certificates become immutable after creation - use the V(/activate) and V(/deactivate) endpoints to
          manage certificate lifecycle.'
      returned: when Cloudflare returns it
      type: str
      sample: wnam
    type:
      description:
        - Indicate the read-only certificate type, BYO-PKI (custom) or Gateway-managed.
      returned: when Cloudflare returns it
      type: str
      sample: gateway_managed
    updated_at:
      description:
        - The updated at.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    uploaded_on:
      description:
        - The uploaded on.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    validity_period_days:
      description:
        - How many days a new certificate is valid. The default is five years.
      returned: when Cloudflare returns it
      type: int
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.zero_trust import GatewayCertificate
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "zero_trust_gateway_certificate",
    "fields": {"region": {"hidden": True}, "validity_period_days": {"hidden": True}},
    "create": ["POST", "/accounts/{account_id}/gateway/certificates"],
    "read": ["GET", "/accounts/{account_id}/gateway/certificates/{id}"],
    "update": ["POST", "/accounts/{account_id}/gateway/certificates/{id}/activate"],
    "delete": ["DELETE", "/accounts/{account_id}/gateway/certificates/{id}"],
    "list": "/accounts/{account_id}/gateway/certificates",
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "region": dict(type="str"),
    "validity_period_days": dict(type="int"),
    "activate": dict(type="bool"),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=GatewayCertificate)


if __name__ == "__main__":
    main()
