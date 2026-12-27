#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: custom_ssl
short_description: Manage Cloudflare custom certificates
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Uploads your own certificate and private key to a zone.
  - Cloudflare doesn't return the certificate, so the module compares its hostnames and expiry date with the
    ones Cloudflare has.
  - Upload a renewed certificate the same way, and it replaces the one with the same hostnames.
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
      - The ID of an existing custom certificate.
      - You only need it to change the certificate's hostnames, or when two certificates have the same ones.
    type: str
  bundle_method:
    description:
      - A ubiquitous bundle has the highest probability of being verified everywhere, even by clients using
        outdated or unusual trust stores. An optimal bundle uses the shortest chain and newest intermediates.
        And the force bundle verifies the chain, but does not otherwise modify it.
    type: str
    choices:
      - ubiquitous
      - optimal
      - force
  certificate:
    description:
      - The certificate in PEM format, followed by any intermediates.
      - Required when the object doesn't exist yet.
    type: str
  custom_csr_id:
    description:
      - The identifier for the Custom CSR that was used.
    type: str
  deploy:
    description:
      - Whether to deploy to production or to the staging network.
    type: str
    choices:
      - staging
      - production
  geo_restrictions:
    description:
      - Specify the region where your private key can be held locally for optimal TLS performance. HTTPS
        connections to any excluded data center will still be fully encrypted, but will incur some latency
        while Keyless SSL is used to complete the handshake with the nearest allowed data center. Options
        allow distribution to only to U.S. data centers, only to E.U. data centers, or only to highest
        security data centers. Default distribution is to all Cloudflare datacenters, for optimal performance.
    type: dict
    suboptions:
      label:
        description:
          - The label.
        type: str
        choices:
          - us
          - eu
          - highest_security
  policy:
    description:
      - 'Specify the policy that determines the region where your private key will be held locally. HTTPS
        connections to any excluded data center will still be fully encrypted, but will incur some latency
        while Keyless SSL is used to complete the handshake with the nearest allowed data center. Any
        combination of countries, specified by their two letter country code
        (https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2#Officially_assigned_code_elements) can be chosen,
        such as ''country: IN'', as well as ''region: EU'' which refers to the EU region. If there are too few
        data centers satisfying the policy, it will be rejected. Note: The API accepts this field as either
        "policy" or "policy_restrictions" in requests. Responses return this field as "policy_restrictions".'
    type: str
  private_key:
    description:
      - The private key in PEM format. Leave it out if you set O(custom_csr_id).
    type: str
  type:
    description:
      - Use V(sni_custom) for clients that send the hostname, which is almost all of them. V(legacy_custom)
        also needs a dedicated address.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - legacy_custom
      - sni_custom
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
      - Whether the custom certificate should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(SSL and Certificates Write) permission.
  - Available on these zone plans - Business, Enterprise.
seealso:
  - name: Cloudflare documentation for custom certificates
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/ssl/edge-certificates/custom-certificates/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Upload the certificate from the vault
  talorh.cloudflare.custom_ssl:
    zone_id: example.com
    certificate: '{{ lookup(''ansible.builtin.file'', ''files/www.example.com.pem'') }}'
    private_key: '{{ vault_www_example_com_key }}'
    bundle_method: ubiquitous
    type: sni_custom
    state: present
- name: Keep the private key in the European Union
  talorh.cloudflare.custom_ssl:
    zone_id: example.com
    certificate: '{{ lookup(''ansible.builtin.file'', ''files/www.example.com.pem'') }}'
    private_key: '{{ vault_www_example_com_key }}'
    type: sni_custom
    geo_restrictions:
      label: eu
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
    bundle_method:
      description:
        - A ubiquitous bundle has the highest probability of being verified everywhere, even by clients using
          outdated or unusual trust stores. An optimal bundle uses the shortest chain and newest
          intermediates. And the force bundle verifies the chain, but does not otherwise modify it.
      returned: when Cloudflare returns it
      type: str
      sample: ubiquitous
    certificate:
      description:
        - The certificate in PEM format, followed by any intermediates.
      returned: when Cloudflare returns it
      type: str
    custom_csr_id:
      description:
        - The identifier for the Custom CSR that was used.
      returned: when Cloudflare returns it
      type: str
      sample: 7b163417-1d2b-4c84-a38a-2fb7a0cd7752
    deploy:
      description:
        - Whether to deploy to production or to the staging network.
      returned: when Cloudflare returns it
      type: str
    expires_on:
      description:
        - When the certificate from the authority expires.
      returned: when Cloudflare returns it
      type: str
      sample: '2016-01-01T05:20:00Z'
    geo_restrictions:
      description:
        - Specify the region where your private key can be held locally for optimal TLS performance. HTTPS
          connections to any excluded data center will still be fully encrypted, but will incur some latency
          while Keyless SSL is used to complete the handshake with the nearest allowed data center. Options
          allow distribution to only to U.S. data centers, only to E.U. data centers, or only to highest
          security data centers. Default distribution is to all Cloudflare datacenters, for optimal
          performance.
      returned: when Cloudflare returns it
      type: dict
      contains:
        label:
          description:
            - The label.
          returned: when Cloudflare returns it
          type: str
    hosts:
      description:
        - The hosts.
      returned: when Cloudflare returns it
      type: list
      elements: str
    id:
      description:
        - Custom certificate identifier tag.
      returned: when Cloudflare returns it
      type: str
      sample: 2458ce5a-0c35-4c7f-82c7-8e9487d3ff60
    issuer:
      description:
        - The certificate authority that issued the certificate.
      returned: when Cloudflare returns it
      type: str
      sample: GlobalSign
    keyless_server:
      description:
        - The keyless server.
      returned: when Cloudflare returns it
      type: dict
      contains:
        created_on:
          description:
            - When the Keyless SSL was created.
          returned: when Cloudflare returns it
          type: str
        enabled:
          description:
            - Whether or not the Keyless SSL is on or off.
          returned: when Cloudflare returns it
          type: bool
        host:
          description:
            - The keyless SSL name.
          returned: when Cloudflare returns it
          type: str
        id:
          description:
            - Keyless certificate identifier tag.
          returned: when Cloudflare returns it
          type: str
        modified_on:
          description:
            - When the Keyless SSL was last modified.
          returned: when Cloudflare returns it
          type: str
        name:
          description:
            - The keyless SSL name.
          returned: when Cloudflare returns it
          type: str
        permissions:
          description:
            - Available permissions for the Keyless SSL for the current user requesting the item.
          returned: when Cloudflare returns it
          type: list
          elements: str
        port:
          description:
            - The keyless SSL port used to communicate between Cloudflare and the client's Keyless SSL server.
          returned: when Cloudflare returns it
          type: float
        status:
          description:
            - Status of the Keyless SSL.
          returned: when Cloudflare returns it
          type: str
        tunnel:
          description:
            - Configuration for using Keyless SSL through a Cloudflare Tunnel.
          returned: when Cloudflare returns it
          type: dict
          contains:
            private_ip:
              description:
                - Private IP of the Key Server Host.
              returned: when Cloudflare returns it
              type: str
            vnet_id:
              description:
                - Cloudflare Tunnel Virtual Network ID.
              returned: when Cloudflare returns it
              type: str
    modified_on:
      description:
        - When the certificate was last modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00Z'
    policy:
      description:
        - 'Specify the policy that determines the region where your private key will be held locally. HTTPS
          connections to any excluded data center will still be fully encrypted, but will incur some latency
          while Keyless SSL is used to complete the handshake with the nearest allowed data center. Any
          combination of countries, specified by their two letter country code
          (https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2#Officially_assigned_code_elements) can be chosen,
          such as ''country: IN'', as well as ''region: EU'' which refers to the EU region. If there are too
          few data centers satisfying the policy, it will be rejected. Note: The API accepts this field as
          either "policy" or "policy_restrictions" in requests. Responses return this field as
          "policy_restrictions".'
      returned: when Cloudflare returns it
      type: str
    policy_restrictions:
      description:
        - The policy restrictions returned by the API. This field is returned in responses when a policy has
          been set. The API accepts the "policy" field in requests but returns this field as
          "policy_restrictions" in responses.
        - 'Specifies the region(s) where your private key can be held locally for optimal TLS performance.
          Format is a boolean expression, for example: "(country: US) or (region: EU)".'
      returned: when Cloudflare returns it
      type: str
      sample: '(country: US) or (region: EU)'
    priority:
      description:
        - The order/priority in which the certificate will be used in a request. The higher priority will
          break ties across overlapping 'legacy_custom' certificates, but 'legacy_custom' certificates will
          always supercede 'sni_custom' certificates.
      returned: when Cloudflare returns it
      type: float
      sample: 1
    private_key:
      description:
        - The private key in PEM format. Leave it out if you set V(custom_csr_id).
      returned: when Cloudflare returns it
      type: str
    signature:
      description:
        - The type of hash used for the certificate.
      returned: when Cloudflare returns it
      type: str
      sample: SHA256WithRSA
    status:
      description:
        - Status of the zone's custom SSL.
      returned: when Cloudflare returns it
      type: str
      sample: active
    type:
      description:
        - Use V(sni_custom) for clients that send the hostname, which is almost all of them. V(legacy_custom)
          also needs a dedicated address.
      returned: when Cloudflare returns it
      type: str
    uploaded_on:
      description:
        - When the certificate was uploaded to Cloudflare.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00Z'
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
      sample: 023e105f4ecef8ad9ca31a8372d0c353
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.certificates import UploadedCertificate
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "custom_ssl",
    "fields": {
        "bundle_method": {"nocase": True},
        "certificate": {"hidden": True},
        "custom_csr_id": {},
        "deploy": {"hidden": True, "nocase": True},
        "geo_restrictions": {"fields": {"label": {"nocase": True}}},
        "policy": {"hidden": True},
        "private_key": {"secret": True},
        "type": {"hidden": True, "nocase": True},
    },
    "create": ["POST", "/zones/{zone_id}/custom_certificates"],
    "read": ["GET", "/zones/{zone_id}/custom_certificates/{id}"],
    "update": ["PATCH", "/zones/{zone_id}/custom_certificates/{id}"],
    "delete": ["DELETE", "/zones/{zone_id}/custom_certificates/{id}"],
    "list": "/zones/{zone_id}/custom_certificates",
    "match": ["certificate"],
    "required": ["certificate"],
    "immutable": ["type"],
    "defaults": {"bundle_method": "ubiquitous", "type": "legacy_custom"},
    "dead": {"status": ["deleted"]},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "id": dict(type="str"),
    "bundle_method": dict(type="str", choices=["ubiquitous", "optimal", "force"]),
    "certificate": dict(type="str"),
    "custom_csr_id": dict(type="str"),
    "deploy": dict(type="str", choices=["staging", "production"]),
    "geo_restrictions": dict(
        type="dict",
        options={
            "label": dict(type="str", choices=["us", "eu", "highest_security"]),
        },
    ),
    "policy": dict(type="str"),
    "private_key": dict(type="str", no_log=True),
    "type": dict(type="str", choices=["legacy_custom", "sni_custom"]),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=UploadedCertificate)


if __name__ == "__main__":
    main()
