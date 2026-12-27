#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: connectivity_directory_service
short_description: Manage Cloudflare Workers VPC services
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Lets Workers reach a private service through a Cloudflare Tunnel, without making it public.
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
      - The ID of an existing Workers VPC service.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  app_protocol:
    description:
      - The app protocol.
    type: str
    choices:
      - postgresql
      - mysql
  host:
    description:
      - The private address or hostname of the service.
      - Required when the object doesn't exist yet.
    type: dict
    suboptions:
      hostname:
        description:
          - The hostname.
        type: str
      ipv4:
        description:
          - The IPv4.
        type: str
      ipv6:
        description:
          - The IPv6.
        type: str
      network:
        description:
          - The network.
        type: dict
        suboptions:
          tunnel_id:
            description:
              - The tunnel ID.
              - You can use a name in place of an ID.
            type: str
            required: true
      resolver_network:
        description:
          - The resolver network.
        type: dict
        suboptions:
          resolver_ips:
            description:
              - The resolver IPs.
            type: list
            elements: str
          tunnel_id:
            description:
              - The tunnel ID.
              - You can use a name in place of an ID.
            type: str
            required: true
  http_port:
    description:
      - The HTTP port.
    type: int
  https_port:
    description:
      - The HTTPS port.
    type: int
  name:
    description:
      - The name of the service.
      - Required when the object doesn't exist yet.
    type: str
  tcp_port:
    description:
      - The TCP port.
    type: int
  tls_settings:
    description:
      - TLS settings for a connectivity service.
    type: dict
    suboptions:
      cert_verification_mode:
        description:
          - TLS certificate verification mode for the connection to the origin.
          - V("verify_full") — verify certificate chain and hostname (default).
          - V("verify_ca") — verify certificate chain only, skip hostname check.
          - V("disabled") — do not verify the server certificate at all.
          - 'V(disabled) cannot be combined with O(tls_settings.certificate_authority): a custom CA is only
            used to verify the server certificate.'
        type: str
        required: true
      certificate_authority:
        description:
          - UUID of the custom CA certificate or chain.
        type: str
      client_certificate:
        description:
          - UUID of the mTLS client certificate and private key.
        type: str
  type:
    description:
      - The type.
      - Required when the object doesn't exist yet.
    type: str
    choices:
      - tcp
      - http
  match_on:
    description:
      - The options that identify an existing Workers VPC service when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - app_protocol
      - http_port
      - https_port
      - name
      - tcp_port
      - type
    default:
      - name
  state:
    description:
      - Whether the Workers VPC service should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Connectivity Directory Admin) permission.
seealso:
  - name: Cloudflare documentation for Workers VPC services
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/workers-vpc/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Let Workers reach the internal orders service
  talorh.cloudflare.connectivity_directory_service:
    account_id: Example Bank
    name: orders-internal
    type: http
    http_port: 8080
    host:
      ipv4: 10.20.0.5
      network:
        tunnel_id: f70ff985-a4ef-4643-bbbc-4a0ed4fc8415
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
        - Account identifier.
      returned: when Cloudflare returns it
      type: str
    app_protocol:
      description:
        - The app protocol.
      returned: when Cloudflare returns it
      type: str
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
    host:
      description:
        - The private address or hostname of the service.
      returned: when Cloudflare returns it
      type: dict
      contains:
        hostname:
          description:
            - The hostname.
          returned: when Cloudflare returns it
          type: str
        ipv4:
          description:
            - The IPv4.
          returned: when Cloudflare returns it
          type: str
        ipv6:
          description:
            - The IPv6.
          returned: when Cloudflare returns it
          type: str
        network:
          description:
            - The network.
          returned: when Cloudflare returns it
          type: dict
          contains:
            tunnel_id:
              description:
                - The tunnel ID.
              returned: when Cloudflare returns it
              type: str
        resolver_network:
          description:
            - The resolver network.
          returned: when Cloudflare returns it
          type: dict
          contains:
            resolver_ips:
              description:
                - The resolver IPs.
              returned: when Cloudflare returns it
              type: list
              elements: str
            tunnel_id:
              description:
                - The tunnel ID.
              returned: when Cloudflare returns it
              type: str
    http_port:
      description:
        - The HTTP port.
      returned: when Cloudflare returns it
      type: int
    https_port:
      description:
        - The HTTPS port.
      returned: when Cloudflare returns it
      type: int
    name:
      description:
        - The name of the service.
      returned: when Cloudflare returns it
      type: str
    service_id:
      description:
        - The service ID.
      returned: when Cloudflare returns it
      type: str
    tcp_port:
      description:
        - The TCP port.
      returned: when Cloudflare returns it
      type: int
    tls_settings:
      description:
        - TLS settings for a connectivity service.
      returned: when Cloudflare returns it
      type: dict
      contains:
        cert_verification_mode:
          description:
            - TLS certificate verification mode for the connection to the origin.
            - V("verify_full") — verify certificate chain and hostname (default).
          returned: when Cloudflare returns it
          type: str
        certificate_authority:
          description:
            - UUID of the custom CA certificate or chain.
          returned: when Cloudflare returns it
          type: str
        client_certificate:
          description:
            - UUID of the mTLS client certificate and private key.
          returned: when Cloudflare returns it
          type: str
    type:
      description:
        - The type.
      returned: when Cloudflare returns it
      type: str
    updated_at:
      description:
        - The updated at.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "connectivity_directory_service",
    "fields": {
        "app_protocol": {"nocase": True},
        "host": {
            "fields": {
                "hostname": {"nocase": True},
                "ipv4": {},
                "ipv6": {},
                "network": {"fields": {"tunnel_id": {"ref": "tunnel"}}},
                "resolver_network": {"fields": {"resolver_ips": {}, "tunnel_id": {"ref": "tunnel"}}},
            }
        },
        "http_port": {},
        "https_port": {},
        "name": {},
        "tcp_port": {},
        "tls_settings": {
            "fields": {"cert_verification_mode": {}, "certificate_authority": {}, "client_certificate": {}}
        },
        "type": {"nocase": True},
    },
    "create": ["POST", "/accounts/{account_id}/connectivity/directory/services"],
    "read": ["GET", "/accounts/{account_id}/connectivity/directory/services/{id}"],
    "update": ["PUT", "/accounts/{account_id}/connectivity/directory/services/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/connectivity/directory/services/{id}"],
    "list": "/accounts/{account_id}/connectivity/directory/services",
    "id": "service_id",
    "match": ["name"],
    "required": ["host", "name", "type"],
    "targets": {
        "tunnel": {
            "label": "tunnel",
            "list": "/accounts/{account_id}/tunnels",
            "name": "name",
            "id": "id",
            "list_query": {"is_deleted": False},
            "dead": {"deleted_at": ["*"]},
        }
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "app_protocol": dict(type="str", choices=["postgresql", "mysql"]),
    "host": dict(
        type="dict",
        options={
            "hostname": dict(type="str"),
            "ipv4": dict(type="str"),
            "ipv6": dict(type="str"),
            "network": dict(
                type="dict",
                options={
                    "tunnel_id": dict(type="str", required=True),
                },
            ),
            "resolver_network": dict(
                type="dict",
                options={
                    "resolver_ips": dict(type="list", elements="str"),
                    "tunnel_id": dict(type="str", required=True),
                },
            ),
        },
    ),
    "http_port": dict(type="int"),
    "https_port": dict(type="int"),
    "name": dict(type="str"),
    "tcp_port": dict(type="int"),
    "tls_settings": dict(
        type="dict",
        options={
            "cert_verification_mode": dict(type="str", required=True),
            "certificate_authority": dict(type="str"),
            "client_certificate": dict(type="str"),
        },
    ),
    "type": dict(type="str", choices=["tcp", "http"]),
    "match_on": dict(
        type="list",
        elements="str",
        choices=["app_protocol", "http_port", "https_port", "name", "tcp_port", "type"],
        default=["name"],
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
