#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: origin_ca_certificate
short_description: Manage Cloudflare origin CA certificates
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Issues free certificates to install on your origin server.
  - Only Cloudflare trusts them.
extends_documentation_fragment:
  - talorh.cloudflare.auth
  - talorh.cloudflare.attributes
options:
  zone_id:
    description:
      - The ID or name of the zone.
      - If you leave it out, the module uses the E(CLOUDFLARE_ZONE_ID) environment variable.
    type: str
    required: true
  id:
    description:
      - The ID of an existing origin CA certificate.
      - You only need it when you no longer have the signing request.
    type: str
  csr:
    description:
      - The certificate signing request in PEM format.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  hostnames:
    description:
      - The hostnames to cover. A wildcard covers one level.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: list
    elements: str
  request_type:
    description:
      - Signature type desired on certificate ("origin-rsa" (rsa), "origin-ecc" (ecdsa), or
        "keyless-certificate" (for Keyless SSL servers).
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - origin-rsa
      - origin-ecc
      - keyless-certificate
  requested_validity:
    description:
      - How many days the certificate is valid.
      - Cloudflare uses V(5475) if you never set it.
      - Can't be changed on an existing object. See O(recreate).
    type: int
    choices:
      - 7
      - 30
      - 90
      - 365
      - 730
      - 1095
      - 5475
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
      - Whether the origin CA certificate should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - Cloudflare keeps listing a revoked certificate, so use a new signing request after you revoke one.
  - A certificate that has expired is issued again.
  - The API token needs the C(SSL and Certificates Write) permission.
seealso:
  - name: Cloudflare documentation for origin CA certificates
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/ssl/origin-configuration/origin-ca/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Issue a certificate for the web servers
  talorh.cloudflare.origin_ca_certificate:
    zone_id: example.com
    csr: '{{ lookup(''ansible.builtin.file'', ''files/origin.csr'') }}'
    hostnames:
      - example.com
      - '*.example.com'
    request_type: origin-rsa
    requested_validity: 365
    state: present
  register: origin_certificate
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - Empty when O(state=absent).
  returned: success
  type: dict
  contains:
    certificate:
      description:
        - The Origin CA certificate. Will be newline-encoded.
      returned: when Cloudflare returns it
      type: str
      sample: |-
        -----BEGIN CERTIFICATE-----
        MIICvDCCAaQCAQAwdzELMAkGA1UEBhMCVVMxDTALBgNVBAgMBFV0YWgxDzANBgNV
        BAcMBkxpbmRvbjEWMBQGA1UECgwNRGlnaUNlcnQgSW5jLjERMA8GA1UECwwIRGln
        aUNlcnQxHTAbBgNVBAMMFGV4YW1wbGUuZGlnaWNlcnQuY29tMIIBIjANBgkqhkiG
        9w0BAQEFAAOCAQ8AMIIBCgKCAQEA8+To7d+2kPWeBv/orU3LVbJwDrSQbeKamCmo
        wp5bqDxIwV20zqRb7APUOKYoVEFFOEQs6T6gImnIolhbiH6m4zgZ/CPvWBOkZc+c
        1Po2EmvBz+AD5sBdT5kzGQA6NbWyZGldxRthNLOs1efOhdnWFuhI162qmcflgpiI
        WDuwq4C9f+YkeJhNn9dF5+owm8cOQmDrV8NNdiTqin8q3qYAHHJRW28glJUCZkTZ
        wIaSR6crBQ8TbYNE0dc+Caa3DOIkz1EOsHWzTx+n0zKfqcbgXi4DJx+C1bjptYPR
        BPZL8DAeWuA8ebudVT44yEp82G96/Ggcf7F33xMxe0yc+Xa6owIDAQABoAAwDQYJ
        KoZIhvcNAQEFBQADggEBAB0kcrFccSmFDmxox0Ne01UIqSsDqHgL+XmHTXJwre6D
        hJSZwbvEtOK0G3+dr4Fs11WuUNt5qcLsx5a8uk4G6AKHMzuhLsJ7XZjgmQXGECpY
        Q4mC3yT3ZoCGpIXbw+iP3lmEEXgaQL0Tx5LFl/okKbKYwIqNiyKWOMj7ZR/wxWg/
        ZDGRs55xuoeLDJ/ZRFf9bI+IaCUd1YrfYcHIl3G87Av+r49YVwqRDT0VDV7uLgqn
        29XI1PpVUNCPQGn9p/eX6Qo7vpDaPybRtA2R7XLKjQaF9oXWeCUqy1hvJac9QFO2
        97Ob1alpHPoZ7mWiEuJwjBPii6a9M9G30nUo39lBi1w=
        -----END CERTIFICATE-----
    csr:
      description:
        - The certificate signing request in PEM format.
      returned: when Cloudflare returns it
      type: str
      sample: |-
        -----BEGIN CERTIFICATE REQUEST-----
        MIICxzCCAa8CAQAwSDELMAkGA1UEBhMCVVMxFjAUBgNVBAgTDVNhbiBGcmFuY2lz
        Y28xCzAJBgNVBAcTAkNBMRQwEgYDVQQDEwtleGFtcGxlLm5ldDCCASIwDQYJKoZI
        hvcNAQEBBQADggEPADCCAQoCggEBALxejtu4b+jPdFeFi6OUsye8TYJQBm3WfCvL
        Hu5EvijMO/4Z2TImwASbwUF7Ir8OLgH+mGlQZeqyNvGoSOMEaZVXcYfpR1hlVak8
        4GGVr+04IGfOCqaBokaBFIwzclGZbzKmLGwIQioNxGfqFm6RGYGA3be2Je2iseBc
        N8GV1wYmvYE0RR+yWweJCTJ157exyRzu7sVxaEW9F87zBQLyOnwXc64rflXslRqi
        g7F7w5IaQYOl8yvmk/jEPCAha7fkiUfEpj4N12+oPRiMvleJF98chxjD4MH39c5I
        uOslULhrWunfh7GB1jwWNA9y44H0snrf+xvoy2TcHmxvma9Eln8CAwEAAaA6MDgG
        CSqGSIb3DQEJDjErMCkwJwYDVR0RBCAwHoILZXhhbXBsZS5uZXSCD3d3dy5leGFt
        cGxlLm5ldDANBgkqhkiG9w0BAQsFAAOCAQEAcBaX6dOnI8ncARrI9ZSF2AJX+8mx
        pTHY2+Y2C0VvrVDGMtbBRH8R9yMbqWtlxeeNGf//LeMkSKSFa4kbpdx226lfui8/
        auRDBTJGx2R1ccUxmLZXx4my0W5iIMxunu+kez+BDlu7bTT2io0uXMRHue4i6quH
        yc5ibxvbJMjR7dqbcanVE10/34oprzXQsJ/VmSuZNXtjbtSKDlmcpw6To/eeAJ+J
        hXykcUihvHyG4A1m2R6qpANBjnA0pHexfwM/SgfzvpbvUg0T1ubmer8BgTwCKIWs
        dcWYTthM51JIqRBfNqy4QcBnX+GY05yltEEswQI55wdiS3CjTTA67sdbcQ==
        -----END CERTIFICATE REQUEST-----
    expires_on:
      description:
        - When the certificate will expire.
      returned: when Cloudflare returns it
      type: str
      sample: 2014-01-01 05:20:00 +0000 UTC
    hostnames:
      description:
        - The hostnames to cover. A wildcard covers one level.
      returned: when Cloudflare returns it
      type: list
      elements: str
    id:
      description:
        - The x509 serial number of the Origin CA certificate.
      returned: when Cloudflare returns it
      type: str
      sample: '328578533902268680212849205732770752308931942346'
    request_type:
      description:
        - Signature type desired on certificate ("origin-rsa" (rsa), "origin-ecc" (ecdsa), or
          "keyless-certificate" (for Keyless SSL servers).
      returned: when Cloudflare returns it
      type: str
      sample: origin-rsa
    requested_validity:
      description:
        - How many days the certificate is valid.
      returned: when Cloudflare returns it
      type: int
    revoked_at:
      description:
        - When the certificate was revoked.
      returned: when Cloudflare returns it
      type: str
      sample: '2024-09-06T18:43:47.928893Z'
    zone_id:
      description:
        - Identifier of the zone whose keyless servers the certificate is for. Required when V(request_type)
          is V(keyless-certificate); ignored otherwise.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.certificates import OriginCertificate
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "origin_ca_certificate",
    "fields": {
        "csr": {},
        "hostnames": {"unordered": True},
        "request_type": {"nocase": True},
        "requested_validity": {"hidden": True},
    },
    "create": ["POST", "/certificates"],
    "read": ["GET", "/certificates/{id}"],
    "delete": ["DELETE", "/certificates/{id}"],
    "list": "/certificates",
    "match": ["csr"],
    "required": ["csr", "hostnames", "request_type"],
    "immutable": ["csr", "hostnames", "request_type", "requested_validity"],
    "defaults": {"requested_validity": 5475},
    "missing": [1014],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "id": dict(type="str"),
    "csr": dict(type="str"),
    "hostnames": dict(type="list", elements="str"),
    "request_type": dict(type="str", choices=["origin-rsa", "origin-ecc", "keyless-certificate"]),
    "requested_validity": dict(type="int", choices=[7, 30, 90, 365, 730, 1095, 5475]),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=OriginCertificate)


if __name__ == "__main__":
    main()
