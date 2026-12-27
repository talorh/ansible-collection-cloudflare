#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: custom_hostname
short_description: Manage Cloudflare custom hostnames
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Lets your customers use their own domain with your service (Cloudflare for SaaS).
  - The result includes the records your customer needs to add.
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
      - The ID of an existing custom hostname.
      - You only need it to change O(hostname), or when more than one object matches O(match_on).
    type: str
  custom_metadata:
    description:
      - Unique key/value metadata for this hostname. These are per-hostname (customer) settings.
    type: dict
  custom_origin_server:
    description:
      - A valid hostname that's been added to your DNS zone as an A, AAAA, or CNAME record.
    type: str
  custom_origin_sni:
    description:
      - A hostname that will be sent to your custom origin server as SNI for TLS handshake. This can be a
        valid subdomain of the zone or custom origin server name or the string ':request_host_header:' which
        will cause the host header in the request to be used as SNI. Not configurable with default/fallback
        origin server.
    type: str
  hostname:
    description:
      - The customer's hostname that points at your service.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  ssl:
    description:
      - The certificate to issue or upload for the hostname.
    type: dict
    suboptions:
      bundle_method:
        description:
          - A ubiquitous bundle has the highest probability of being verified everywhere, even by clients
            using outdated or unusual trust stores. An optimal bundle uses the shortest chain and newest
            intermediates. And the force bundle verifies the chain, but does not otherwise modify it.
        type: str
        choices:
          - ubiquitous
          - optimal
          - force
      certificate_authority:
        description:
          - The Certificate Authority that will issue the certificate.
        type: str
        choices:
          - digicert
          - google
          - lets_encrypt
          - ssl_com
      cloudflare_branding:
        description:
          - Whether or not to add Cloudflare Branding for the order. This will add a subdomain of
            sni.cloudflaressl.com as the Common Name if set to true.
        type: bool
      custom_cert_bundle:
        description:
          - Array of custom certificate and key pairs (1 or 2 pairs allowed).
        type: list
        elements: dict
        suboptions:
          custom_certificate:
            description:
              - If a custom uploaded certificate is used.
            type: str
            required: true
          custom_key:
            description:
              - The key for a custom uploaded certificate.
              - Needed to create or change this, because Cloudflare doesn't return it.
            type: str
      custom_certificate:
        description:
          - If a custom uploaded certificate is used.
        type: str
      custom_csr_id:
        description:
          - The identifier for the Custom CSR that was used.
        type: str
      custom_key:
        description:
          - The key for a custom uploaded certificate.
        type: str
      method:
        description:
          - Domain control validation (DCV) method used for this hostname.
        type: str
        choices:
          - http
          - txt
          - email
      settings:
        description:
          - SSL specific settings.
        type: dict
        suboptions:
          ciphers:
            description:
              - An allowlist of ciphers for TLS termination. These ciphers must be in the BoringSSL format.
            type: list
            elements: str
          early_hints:
            description:
              - Whether or not Early Hints is enabled.
            type: str
            choices:
              - "on"
              - "off"
          http2:
            description:
              - Whether or not HTTP2 is enabled.
            type: str
            choices:
              - "on"
              - "off"
          min_tls_version:
            description:
              - The minimum TLS version supported.
            type: str
            choices:
              - '1.0'
              - '1.1'
              - '1.2'
              - '1.3'
          tls_1_3:
            description:
              - Whether or not TLS 1.3 is enabled.
            type: str
            choices:
              - "on"
              - "off"
      type:
        description:
          - Level of validation to be used for this hostname. Domain validation (dv) must be used.
        type: str
        choices:
          - dv
      wildcard:
        description:
          - Indicates whether the certificate covers a wildcard.
        type: bool
  match_on:
    description:
      - The options that identify an existing custom hostname when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - custom_origin_server
      - custom_origin_sni
      - hostname
    default:
      - hostname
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
      - Whether the custom hostname should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(SSL and Certificates Write) permission.
seealso:
  - name: Cloudflare documentation for custom hostnames
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-for-platforms/cloudflare-for-saas/domain-support/create-custom-hostnames/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Add a customer's domain
  talorh.cloudflare.custom_hostname:
    zone_id: example.com
    hostname: shop.customer.example
    ssl:
      method: txt
      type: dv
      settings:
        min_tls_version: '1.2'
    state: present
  register: customer
- name: Send one customer to a separate origin
  talorh.cloudflare.custom_hostname:
    zone_id: example.com
    hostname: big.customer.example
    custom_origin_server: dedicated.example.com
    ssl:
      method: http
      type: dv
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
    created_at:
      description:
        - This is the time the hostname was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2020-02-06T18:11:23.531995Z'
    custom_metadata:
      description:
        - Unique key/value metadata for this hostname. These are per-hostname (customer) settings.
      returned: when Cloudflare returns it
      type: dict
    custom_origin_server:
      description:
        - A valid hostname that's been added to your DNS zone as an A, AAAA, or CNAME record.
      returned: when Cloudflare returns it
      type: str
      sample: origin2.example.com
    custom_origin_sni:
      description:
        - A hostname that will be sent to your custom origin server as SNI for TLS handshake. This can be a
          valid subdomain of the zone or custom origin server name or the string ':request_host_header:' which
          will cause the host header in the request to be used as SNI. Not configurable with default/fallback
          origin server.
      returned: when Cloudflare returns it
      type: str
      sample: sni.example.com
    hostname:
      description:
        - The customer's hostname that points at your service.
      returned: when Cloudflare returns it
      type: str
      sample: app.example.com
    id:
      description:
        - Custom hostname identifier tag.
      returned: when Cloudflare returns it
      type: str
      sample: 0d89c70d-ad9f-4843-b99f-6cc0252067e9
    ownership_verification:
      description:
        - This is a record which can be placed to activate a hostname.
      returned: when Cloudflare returns it
      type: dict
      contains:
        name:
          description:
            - DNS Name for record.
          returned: when Cloudflare returns it
          type: str
        type:
          description:
            - DNS Record type.
          returned: when Cloudflare returns it
          type: str
        value:
          description:
            - Content for the record.
          returned: when Cloudflare returns it
          type: str
    ownership_verification_http:
      description:
        - This presents the token to be served by the given http url to activate a hostname.
      returned: when Cloudflare returns it
      type: dict
      contains:
        http_body:
          description:
            - Token to be served.
          returned: when Cloudflare returns it
          type: str
        http_url:
          description:
            - The HTTP URL that will be checked during custom hostname verification and where the customer
              should host the token.
          returned: when Cloudflare returns it
          type: str
    ssl:
      description:
        - The certificate to issue or upload for the hostname.
      returned: when Cloudflare returns it
      type: dict
      contains:
        bundle_method:
          description:
            - A ubiquitous bundle has the highest probability of being verified everywhere, even by clients
              using outdated or unusual trust stores. An optimal bundle uses the shortest chain and newest
              intermediates. And the force bundle verifies the chain, but does not otherwise modify it.
          returned: when Cloudflare returns it
          type: str
        certificate_authority:
          description:
            - The Certificate Authority that will issue the certificate.
          returned: when Cloudflare returns it
          type: str
        cloudflare_branding:
          description:
            - Whether or not to add Cloudflare Branding for the order. This will add a subdomain of
              sni.cloudflaressl.com as the Common Name if set to true.
          returned: when Cloudflare returns it
          type: bool
        custom_cert_bundle:
          description:
            - Array of custom certificate and key pairs (1 or 2 pairs allowed).
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            custom_certificate:
              description:
                - If a custom uploaded certificate is used.
              returned: when Cloudflare returns it
              type: str
            custom_key:
              description:
                - The key for a custom uploaded certificate.
              returned: when Cloudflare returns it
              type: str
        custom_certificate:
          description:
            - If a custom uploaded certificate is used.
          returned: when Cloudflare returns it
          type: str
        custom_csr_id:
          description:
            - The identifier for the Custom CSR that was used.
          returned: when Cloudflare returns it
          type: str
        custom_key:
          description:
            - The key for a custom uploaded certificate.
          returned: when Cloudflare returns it
          type: str
        method:
          description:
            - Domain control validation (DCV) method used for this hostname.
          returned: when Cloudflare returns it
          type: str
        settings:
          description:
            - SSL specific settings.
          returned: when Cloudflare returns it
          type: dict
          contains:
            ciphers:
              description:
                - An allowlist of ciphers for TLS termination. These ciphers must be in the BoringSSL format.
              returned: when Cloudflare returns it
              type: list
              elements: str
            early_hints:
              description:
                - Whether or not Early Hints is enabled.
              returned: when Cloudflare returns it
              type: str
            http2:
              description:
                - Whether or not HTTP2 is enabled.
              returned: when Cloudflare returns it
              type: str
            min_tls_version:
              description:
                - The minimum TLS version supported.
              returned: when Cloudflare returns it
              type: str
            tls_1_3:
              description:
                - Whether or not TLS 1.3 is enabled.
              returned: when Cloudflare returns it
              type: str
        type:
          description:
            - Level of validation to be used for this hostname. Domain validation (dv) must be used.
          returned: when Cloudflare returns it
          type: str
        wildcard:
          description:
            - Indicates whether the certificate covers a wildcard.
          returned: when Cloudflare returns it
          type: bool
    status:
      description:
        - Status of the hostname's activation.
      returned: when Cloudflare returns it
      type: str
      sample: pending
    verification_errors:
      description:
        - These are errors that were encountered while trying to activate a hostname.
      returned: when Cloudflare returns it
      type: list
      elements: str
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "custom_hostname",
    "fields": {
        "custom_metadata": {},
        "custom_origin_server": {},
        "custom_origin_sni": {},
        "hostname": {"nocase": True},
        "ssl": {
            "quiet": True,
            "fields": {
                "bundle_method": {"hidden": True, "nocase": True},
                "certificate_authority": {"nocase": True},
                "cloudflare_branding": {"hidden": True},
                "custom_cert_bundle": {
                    "hidden": True,
                    "fields": {"custom_certificate": {}, "custom_key": {"secret": True, "needed": True}},
                },
                "custom_certificate": {"hidden": True},
                "custom_csr_id": {"hidden": True},
                "custom_key": {"secret": True},
                "method": {"nocase": True},
                "settings": {
                    "fields": {
                        "ciphers": {"unordered": True},
                        "early_hints": {"nocase": True},
                        "http2": {"nocase": True},
                        "min_tls_version": {"nocase": True},
                        "tls_1_3": {"nocase": True},
                    }
                },
                "type": {"hidden": True, "nocase": True},
                "wildcard": {},
            },
        },
    },
    "create": ["POST", "/zones/{zone_id}/custom_hostnames"],
    "read": ["GET", "/zones/{zone_id}/custom_hostnames/{id}"],
    "update": ["PATCH", "/zones/{zone_id}/custom_hostnames/{id}"],
    "delete": ["DELETE", "/zones/{zone_id}/custom_hostnames/{id}"],
    "list": "/zones/{zone_id}/custom_hostnames",
    "match": ["hostname"],
    "query": {"hostname": "hostname"},
    "required": ["hostname"],
    "immutable": ["hostname"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "id": dict(type="str"),
    "custom_metadata": dict(type="dict"),
    "custom_origin_server": dict(type="str"),
    "custom_origin_sni": dict(type="str"),
    "hostname": dict(type="str"),
    "ssl": dict(
        type="dict",
        options={
            "bundle_method": dict(type="str", choices=["ubiquitous", "optimal", "force"]),
            "certificate_authority": dict(type="str", choices=["digicert", "google", "lets_encrypt", "ssl_com"]),
            "cloudflare_branding": dict(type="bool"),
            "custom_cert_bundle": dict(
                type="list",
                elements="dict",
                options={
                    "custom_certificate": dict(type="str", required=True),
                    "custom_key": dict(type="str", no_log=True),
                },
            ),
            "custom_certificate": dict(type="str"),
            "custom_csr_id": dict(type="str"),
            "custom_key": dict(type="str", no_log=True),
            "method": dict(type="str", choices=["http", "txt", "email"]),
            "settings": dict(
                type="dict",
                options={
                    "ciphers": dict(type="list", elements="str"),
                    "early_hints": dict(type="str", choices=["on", "off"]),
                    "http2": dict(type="str", choices=["on", "off"]),
                    "min_tls_version": dict(type="str", choices=["1.0", "1.1", "1.2", "1.3"]),
                    "tls_1_3": dict(type="str", choices=["on", "off"]),
                },
            ),
            "type": dict(type="str", choices=["dv"]),
            "wildcard": dict(type="bool"),
        },
    ),
    "match_on": dict(
        type="list",
        elements="str",
        choices=["custom_origin_server", "custom_origin_sni", "hostname"],
        default=["hostname"],
    ),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
