#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_tunnel_cloudflared_config
short_description: Configure Cloudflare Cloudflare Tunnel settings
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Chooses which hostnames a tunnel serves, and where it sends the requests.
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
  tunnel_id:
    description:
      - The ID or name of the tunnel.
    type: str
    required: true
  config:
    description:
      - The tunnel configuration and ingress rules.
    type: dict
    suboptions:
      ingress:
        description:
          - The hostnames to serve, checked from the top. The last rule must have no V(hostname), and catches
            everything else.
        type: list
        elements: dict
        suboptions:
          hostname:
            description:
              - Public hostname for this service.
            type: str
          origin_request:
            description:
              - Configuration parameters for the public hostname specific connection settings between
                cloudflared and origin server.
            type: dict
            suboptions:
              access:
                description:
                  - For all L7 requests to this hostname, cloudflared will validate each request's
                    Cf-Access-Jwt-Assertion request header.
                type: dict
                suboptions:
                  aud_tag:
                    description:
                      - Access applications that are allowed to reach this hostname for this Tunnel. Audience
                        tags can be identified in the dashboard or via the List Access policies API.
                    type: list
                    elements: str
                    required: true
                  required:
                    description:
                      - Deny traffic that has not fulfilled Access authorization.
                    type: bool
                  team_name:
                    description:
                      - The team name.
                    type: str
                    required: true
              ca_pool:
                description:
                  - Path to the certificate authority (CA) for the certificate of your origin. This option
                    should be used only if your certificate is not signed by Cloudflare.
                type: str
              connect_timeout:
                description:
                  - Timeout for establishing a new TCP connection to your origin server. This excludes the
                    time taken to establish TLS, which is controlled by tlsTimeout.
                type: int
              disable_chunked_encoding:
                description:
                  - Disables chunked transfer encoding. Useful if you are running a WSGI server.
                type: bool
              http2_origin:
                description:
                  - Attempt to connect to origin using HTTP2. Origin must be configured as https.
                type: bool
              http_host_header:
                description:
                  - Sets the HTTP Host header on requests sent to the local service.
                type: str
              keep_alive_connections:
                description:
                  - Maximum number of idle keepalive connections between Tunnel and your origin. This does not
                    restrict the total number of concurrent connections.
                type: int
              keep_alive_timeout:
                description:
                  - Timeout after which an idle keepalive connection can be discarded.
                type: int
              no_happy_eyeballs:
                description:
                  - Disable the "happy eyeballs" algorithm for IPv4/IPv6 fallback if your local network has
                    misconfigured one of the protocols.
                type: bool
              no_tls_verify:
                description:
                  - Disables TLS verification of the certificate presented by your origin. Will allow any
                    certificate from the origin to be accepted.
                type: bool
              origin_server_name:
                description:
                  - Hostname that cloudflared should expect from your origin server certificate.
                type: str
              proxy_type:
                description:
                  - 'Cloudflared starts a proxy server to translate HTTP traffic into TCP when proxying, for
                    example, SSH or RDP. This configures what type of proxy will be started. Valid options
                    are: "" for the regular proxy and "socks" for a SOCKS5 proxy.'
                type: str
              tcp_keep_alive:
                description:
                  - The timeout after which a TCP keepalive packet is sent on a connection between Tunnel and
                    the origin server.
                type: int
              tls_timeout:
                description:
                  - Timeout for completing a TLS handshake to your origin server, if you have chosen to
                    connect Tunnel to an HTTPS server.
                type: int
              match_sni_to_host:
                description:
                  - Auto configure the Hostname on the origin server certificate.
                type: bool
          path:
            description:
              - Requests with this path route to this public hostname.
            type: str
          service:
            description:
              - Where to send the requests, such as V(https://10.20.0.5:8443) or V(http_status:404).
            type: str
            required: true
      origin_request:
        description:
          - Configuration parameters for the public hostname specific connection settings between cloudflared
            and origin server.
        type: dict
        suboptions:
          access:
            description:
              - For all L7 requests to this hostname, cloudflared will validate each request's
                Cf-Access-Jwt-Assertion request header.
            type: dict
            suboptions:
              aud_tag:
                description:
                  - Access applications that are allowed to reach this hostname for this Tunnel. Audience tags
                    can be identified in the dashboard or via the List Access policies API.
                type: list
                elements: str
                required: true
              required:
                description:
                  - Deny traffic that has not fulfilled Access authorization.
                type: bool
              team_name:
                description:
                  - The team name.
                type: str
                required: true
          ca_pool:
            description:
              - Path to the certificate authority (CA) for the certificate of your origin. This option should
                be used only if your certificate is not signed by Cloudflare.
            type: str
          connect_timeout:
            description:
              - Timeout for establishing a new TCP connection to your origin server. This excludes the time
                taken to establish TLS, which is controlled by tlsTimeout.
            type: int
          disable_chunked_encoding:
            description:
              - Disables chunked transfer encoding. Useful if you are running a WSGI server.
            type: bool
          http2_origin:
            description:
              - Attempt to connect to origin using HTTP2. Origin must be configured as https.
            type: bool
          http_host_header:
            description:
              - Sets the HTTP Host header on requests sent to the local service.
            type: str
          keep_alive_connections:
            description:
              - Maximum number of idle keepalive connections between Tunnel and your origin. This does not
                restrict the total number of concurrent connections.
            type: int
          keep_alive_timeout:
            description:
              - Timeout after which an idle keepalive connection can be discarded.
            type: int
          no_happy_eyeballs:
            description:
              - Disable the "happy eyeballs" algorithm for IPv4/IPv6 fallback if your local network has
                misconfigured one of the protocols.
            type: bool
          no_tls_verify:
            description:
              - Disables TLS verification of the certificate presented by your origin. Will allow any
                certificate from the origin to be accepted.
            type: bool
          origin_server_name:
            description:
              - Hostname that cloudflared should expect from your origin server certificate.
            type: str
          proxy_type:
            description:
              - 'Cloudflared starts a proxy server to translate HTTP traffic into TCP when proxying, for
                example, SSH or RDP. This configures what type of proxy will be started. Valid options are: ""
                for the regular proxy and "socks" for a SOCKS5 proxy.'
            type: str
          tcp_keep_alive:
            description:
              - The timeout after which a TCP keepalive packet is sent on a connection between Tunnel and the
                origin server.
            type: int
          tls_timeout:
            description:
              - Timeout for completing a TLS handshake to your origin server, if you have chosen to connect
                Tunnel to an HTTPS server.
            type: int
          match_sni_to_host:
            description:
              - Auto configure the Hostname on the origin server certificate.
            type: bool
notes:
  - The API token needs the C(Cloudflare Tunnel Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for Cloudflare Tunnel settings
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Serve the intranet through the tunnel
  talorh.cloudflare.zero_trust_tunnel_cloudflared_config:
    account_id: Example Bank
    tunnel_id: '{{ sydney_tunnel.id }}'
    config:
      ingress:
        - hostname: intranet.example.com
          service: https://10.20.0.5:8443
          origin_request:
            origin_server_name: intranet.example.internal
        - service: http_status:404
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - The settings after the module ran.
  returned: success
  type: dict
  contains:
    account_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
      sample: 023e105f4ecef8ad9ca31a8372d0c353
    config:
      description:
        - The tunnel configuration and ingress rules.
      returned: when Cloudflare returns it
      type: dict
      contains:
        ingress:
          description:
            - The hostnames to serve, checked from the top. The last rule must have no V(hostname), and
              catches everything else.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            hostname:
              description:
                - Public hostname for this service.
              returned: when Cloudflare returns it
              type: str
            origin_request:
              description:
                - Configuration parameters for the public hostname specific connection settings between
                  cloudflared and origin server.
              returned: when Cloudflare returns it
              type: dict
              contains:
                access:
                  description:
                    - For all L7 requests to this hostname, cloudflared will validate each request's
                      Cf-Access-Jwt-Assertion request header.
                  returned: when Cloudflare returns it
                  type: dict
                  contains:
                    aud_tag:
                      description:
                        - Access applications that are allowed to reach this hostname for this Tunnel.
                          Audience tags can be identified in the dashboard or via the List Access policies
                          API.
                      returned: when Cloudflare returns it
                      type: list
                      elements: str
                    required:
                      description:
                        - Deny traffic that has not fulfilled Access authorization.
                      returned: when Cloudflare returns it
                      type: bool
                    team_name:
                      description:
                        - The team name.
                      returned: when Cloudflare returns it
                      type: str
                ca_pool:
                  description:
                    - Path to the certificate authority (CA) for the certificate of your origin. This option
                      should be used only if your certificate is not signed by Cloudflare.
                  returned: when Cloudflare returns it
                  type: str
                connect_timeout:
                  description:
                    - Timeout for establishing a new TCP connection to your origin server. This excludes the
                      time taken to establish TLS, which is controlled by tlsTimeout.
                  returned: when Cloudflare returns it
                  type: int
                disable_chunked_encoding:
                  description:
                    - Disables chunked transfer encoding. Useful if you are running a WSGI server.
                  returned: when Cloudflare returns it
                  type: bool
                http2_origin:
                  description:
                    - Attempt to connect to origin using HTTP2. Origin must be configured as https.
                  returned: when Cloudflare returns it
                  type: bool
                http_host_header:
                  description:
                    - Sets the HTTP Host header on requests sent to the local service.
                  returned: when Cloudflare returns it
                  type: str
                keep_alive_connections:
                  description:
                    - Maximum number of idle keepalive connections between Tunnel and your origin. This does
                      not restrict the total number of concurrent connections.
                  returned: when Cloudflare returns it
                  type: int
                keep_alive_timeout:
                  description:
                    - Timeout after which an idle keepalive connection can be discarded.
                  returned: when Cloudflare returns it
                  type: int
                no_happy_eyeballs:
                  description:
                    - Disable the "happy eyeballs" algorithm for IPv4/IPv6 fallback if your local network has
                      misconfigured one of the protocols.
                  returned: when Cloudflare returns it
                  type: bool
                no_tls_verify:
                  description:
                    - Disables TLS verification of the certificate presented by your origin. Will allow any
                      certificate from the origin to be accepted.
                  returned: when Cloudflare returns it
                  type: bool
                origin_server_name:
                  description:
                    - Hostname that cloudflared should expect from your origin server certificate.
                  returned: when Cloudflare returns it
                  type: str
                proxy_type:
                  description:
                    - 'Cloudflared starts a proxy server to translate HTTP traffic into TCP when proxying, for
                      example, SSH or RDP. This configures what type of proxy will be started. Valid options
                      are: "" for the regular proxy and "socks" for a SOCKS5 proxy.'
                  returned: when Cloudflare returns it
                  type: str
                tcp_keep_alive:
                  description:
                    - The timeout after which a TCP keepalive packet is sent on a connection between Tunnel
                      and the origin server.
                  returned: when Cloudflare returns it
                  type: int
                tls_timeout:
                  description:
                    - Timeout for completing a TLS handshake to your origin server, if you have chosen to
                      connect Tunnel to an HTTPS server.
                  returned: when Cloudflare returns it
                  type: int
                match_sni_to_host:
                  description:
                    - Auto configure the Hostname on the origin server certificate.
                  returned: when Cloudflare returns it
                  type: bool
            path:
              description:
                - Requests with this path route to this public hostname.
              returned: when Cloudflare returns it
              type: str
            service:
              description:
                - Where to send the requests, such as V(https://10.20.0.5:8443) or V(http_status:404).
              returned: when Cloudflare returns it
              type: str
        origin_request:
          description:
            - Configuration parameters for the public hostname specific connection settings between
              cloudflared and origin server.
          returned: when Cloudflare returns it
          type: dict
          contains:
            access:
              description:
                - For all L7 requests to this hostname, cloudflared will validate each request's
                  Cf-Access-Jwt-Assertion request header.
              returned: when Cloudflare returns it
              type: dict
              contains:
                aud_tag:
                  description:
                    - Access applications that are allowed to reach this hostname for this Tunnel. Audience
                      tags can be identified in the dashboard or via the List Access policies API.
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
                required:
                  description:
                    - Deny traffic that has not fulfilled Access authorization.
                  returned: when Cloudflare returns it
                  type: bool
                team_name:
                  description:
                    - The team name.
                  returned: when Cloudflare returns it
                  type: str
            ca_pool:
              description:
                - Path to the certificate authority (CA) for the certificate of your origin. This option
                  should be used only if your certificate is not signed by Cloudflare.
              returned: when Cloudflare returns it
              type: str
            connect_timeout:
              description:
                - Timeout for establishing a new TCP connection to your origin server. This excludes the time
                  taken to establish TLS, which is controlled by tlsTimeout.
              returned: when Cloudflare returns it
              type: int
            disable_chunked_encoding:
              description:
                - Disables chunked transfer encoding. Useful if you are running a WSGI server.
              returned: when Cloudflare returns it
              type: bool
            http2_origin:
              description:
                - Attempt to connect to origin using HTTP2. Origin must be configured as https.
              returned: when Cloudflare returns it
              type: bool
            http_host_header:
              description:
                - Sets the HTTP Host header on requests sent to the local service.
              returned: when Cloudflare returns it
              type: str
            keep_alive_connections:
              description:
                - Maximum number of idle keepalive connections between Tunnel and your origin. This does not
                  restrict the total number of concurrent connections.
              returned: when Cloudflare returns it
              type: int
            keep_alive_timeout:
              description:
                - Timeout after which an idle keepalive connection can be discarded.
              returned: when Cloudflare returns it
              type: int
            no_happy_eyeballs:
              description:
                - Disable the "happy eyeballs" algorithm for IPv4/IPv6 fallback if your local network has
                  misconfigured one of the protocols.
              returned: when Cloudflare returns it
              type: bool
            no_tls_verify:
              description:
                - Disables TLS verification of the certificate presented by your origin. Will allow any
                  certificate from the origin to be accepted.
              returned: when Cloudflare returns it
              type: bool
            origin_server_name:
              description:
                - Hostname that cloudflared should expect from your origin server certificate.
              returned: when Cloudflare returns it
              type: str
            proxy_type:
              description:
                - 'Cloudflared starts a proxy server to translate HTTP traffic into TCP when proxying, for
                  example, SSH or RDP. This configures what type of proxy will be started. Valid options are:
                  "" for the regular proxy and "socks" for a SOCKS5 proxy.'
              returned: when Cloudflare returns it
              type: str
            tcp_keep_alive:
              description:
                - The timeout after which a TCP keepalive packet is sent on a connection between Tunnel and
                  the origin server.
              returned: when Cloudflare returns it
              type: int
            tls_timeout:
              description:
                - Timeout for completing a TLS handshake to your origin server, if you have chosen to connect
                  Tunnel to an HTTPS server.
              returned: when Cloudflare returns it
              type: int
            match_sni_to_host:
              description:
                - Auto configure the Hostname on the origin server certificate.
              returned: when Cloudflare returns it
              type: bool
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    version:
      description:
        - The version of the Tunnel Configuration.
      returned: when Cloudflare returns it
      type: int
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_tunnel_cloudflared_config",
    "fields": {
        "config": {
            "fields": {
                "ingress": {
                    "fields": {
                        "hostname": {"nocase": True},
                        "origin_request": {
                            "wire": "originRequest",
                            "fields": {
                                "access": {
                                    "fields": {
                                        "aud_tag": {"wire": "audTag"},
                                        "required": {},
                                        "team_name": {"wire": "teamName"},
                                    }
                                },
                                "ca_pool": {"wire": "caPool"},
                                "connect_timeout": {"wire": "connectTimeout"},
                                "disable_chunked_encoding": {"wire": "disableChunkedEncoding"},
                                "http2_origin": {"wire": "http2Origin"},
                                "http_host_header": {"wire": "httpHostHeader"},
                                "keep_alive_connections": {"wire": "keepAliveConnections"},
                                "keep_alive_timeout": {"wire": "keepAliveTimeout"},
                                "no_happy_eyeballs": {"wire": "noHappyEyeballs"},
                                "no_tls_verify": {"wire": "noTLSVerify"},
                                "origin_server_name": {"wire": "originServerName"},
                                "proxy_type": {"wire": "proxyType"},
                                "tcp_keep_alive": {"wire": "tcpKeepAlive"},
                                "tls_timeout": {"wire": "tlsTimeout"},
                                "match_sni_to_host": {"wire": "matchSNItoHost"},
                            },
                        },
                        "path": {},
                        "service": {},
                    }
                },
                "origin_request": {
                    "wire": "originRequest",
                    "fields": {
                        "access": {
                            "fields": {"aud_tag": {"wire": "audTag"}, "required": {}, "team_name": {"wire": "teamName"}}
                        },
                        "ca_pool": {"wire": "caPool"},
                        "connect_timeout": {"wire": "connectTimeout"},
                        "disable_chunked_encoding": {"wire": "disableChunkedEncoding"},
                        "http2_origin": {"wire": "http2Origin"},
                        "http_host_header": {"wire": "httpHostHeader"},
                        "keep_alive_connections": {"wire": "keepAliveConnections"},
                        "keep_alive_timeout": {"wire": "keepAliveTimeout"},
                        "no_happy_eyeballs": {"wire": "noHappyEyeballs"},
                        "no_tls_verify": {"wire": "noTLSVerify"},
                        "origin_server_name": {"wire": "originServerName"},
                        "proxy_type": {"wire": "proxyType"},
                        "tcp_keep_alive": {"wire": "tcpKeepAlive"},
                        "tls_timeout": {"wire": "tlsTimeout"},
                        "match_sni_to_host": {"wire": "matchSNItoHost"},
                    },
                },
            }
        }
    },
    "create": ["PUT", "/accounts/{account_id}/cfd_tunnel/{tunnel_id}/configurations"],
    "read": ["GET", "/accounts/{account_id}/cfd_tunnel/{tunnel_id}/configurations"],
    "update": ["PUT", "/accounts/{account_id}/cfd_tunnel/{tunnel_id}/configurations"],
    "path_refs": {"tunnel_id": "tunnel"},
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
    "tunnel_id": dict(type="str", required=True),
    "config": dict(
        type="dict",
        options={
            "ingress": dict(
                type="list",
                elements="dict",
                options={
                    "hostname": dict(type="str"),
                    "origin_request": dict(
                        type="dict",
                        options={
                            "access": dict(
                                type="dict",
                                options={
                                    "aud_tag": dict(type="list", elements="str", required=True),
                                    "required": dict(type="bool"),
                                    "team_name": dict(type="str", required=True),
                                },
                            ),
                            "ca_pool": dict(type="str"),
                            "connect_timeout": dict(type="int"),
                            "disable_chunked_encoding": dict(type="bool"),
                            "http2_origin": dict(type="bool"),
                            "http_host_header": dict(type="str"),
                            "keep_alive_connections": dict(type="int"),
                            "keep_alive_timeout": dict(type="int"),
                            "no_happy_eyeballs": dict(type="bool"),
                            "no_tls_verify": dict(type="bool"),
                            "origin_server_name": dict(type="str"),
                            "proxy_type": dict(type="str"),
                            "tcp_keep_alive": dict(type="int"),
                            "tls_timeout": dict(type="int"),
                            "match_sni_to_host": dict(type="bool"),
                        },
                    ),
                    "path": dict(type="str"),
                    "service": dict(type="str", required=True),
                },
            ),
            "origin_request": dict(
                type="dict",
                options={
                    "access": dict(
                        type="dict",
                        options={
                            "aud_tag": dict(type="list", elements="str", required=True),
                            "required": dict(type="bool"),
                            "team_name": dict(type="str", required=True),
                        },
                    ),
                    "ca_pool": dict(type="str"),
                    "connect_timeout": dict(type="int"),
                    "disable_chunked_encoding": dict(type="bool"),
                    "http2_origin": dict(type="bool"),
                    "http_host_header": dict(type="str"),
                    "keep_alive_connections": dict(type="int"),
                    "keep_alive_timeout": dict(type="int"),
                    "no_happy_eyeballs": dict(type="bool"),
                    "no_tls_verify": dict(type="bool"),
                    "origin_server_name": dict(type="str"),
                    "proxy_type": dict(type="str"),
                    "tcp_keep_alive": dict(type="int"),
                    "tls_timeout": dict(type="int"),
                    "match_sni_to_host": dict(type="bool"),
                },
            ),
        },
    ),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
