#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: spectrum_application
short_description: Manage Cloudflare Spectrum applications
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Protects TCP and UDP services that aren't websites, such as SSH, mail and game servers.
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
      - The ID of an existing Spectrum application.
      - You only need it to change O(protocol) and O(dns), or when more than one object matches O(match_on).
    type: str
  argo_smart_routing:
    description:
      - 'Enables Argo Smart Routing for this application. Notes: Only available for TCP or UDP applications
        with traffic_type set to "direct".'
      - Cloudflare uses V(false) if you never set it.
    type: bool
  dns:
    description:
      - The hostname people connect to.
      - Required when the object doesn't exist yet.
    type: dict
    suboptions:
      name:
        description:
          - The hostname.
        type: str
      type:
        description:
          - The type of DNS record associated with the application.
        type: str
        choices:
          - CNAME
          - ADDRESS
  edge_alpn_protocols:
    description:
      - 'ALPN protocol IDs the edge offers on client TLS connections, in preference order, for example
        V(["h2"]) for gRPC or V(["postgresql"]) for PostgreSQL direct TLS. When set, clients that offer none
        of these protocols, or no ALPN at all, are disconnected. Empty means no ALPN. Notes: Requires tls
        "flexible", "full" or "strict", and is not available with traffic_type "ftp". IDs are case-sensitive
        and unique, each 1 to 255 bytes; the list encodes to at most 65535 bytes, counting each ID plus one
        length byte.'
    type: list
    elements: str
  edge_ips:
    description:
      - The anycast edge IP configuration for the hostname of this application.
    type: dict
    suboptions:
      connectivity:
        description:
          - 'For V(type: dynamic): The IP versions supported for inbound connections on Spectrum anycast IPs.'
        type: str
        choices:
          - all
          - ipv4
          - ipv6
      ips:
        description:
          - 'For V(type: static): The array of customer owned IPs we broadcast via anycast for this hostname
            and application.'
        type: list
        elements: str
      type:
        description:
          - 'For V(type: dynamic): The type of edge IP configuration specified. Dynamically allocated edge IPs
            use Spectrum anycast IPs in accordance with the connectivity you specify. Only valid with CNAME
            DNS names.'
          - 'For V(type: static): The type of edge IP configuration specified. Statically allocated edge IPs
            use customer IPs in accordance with the ips array you specify. Only valid with ADDRESS DNS names.'
        type: str
        choices:
          - dynamic
          - static
  ip_firewall:
    description:
      - 'Enables IP Access Rules for this application. Notes: Only available for TCP applications.'
      - Cloudflare uses V(false) if you never set it.
    type: bool
  origin_direct:
    description:
      - Where to send the traffic, such as V(tcp://192.0.2.1:22).
    type: list
    elements: str
  origin_dns:
    description:
      - The hostname of your server. Use O(origin_port) with it.
    type: dict
    suboptions:
      name:
        description:
          - The name of the DNS record associated with the origin.
        type: str
      ttl:
        description:
          - The TTL of our resolution of your DNS record in seconds.
        type: int
      type:
        description:
          - The type of DNS record associated with the origin. "" is used to specify a combination of A/AAAA
            records.
        type: str
        choices:
          - ''
          - A
          - AAAA
          - SRV
  origin_port:
    description:
      - The port on your server, or a range such as V(1000-2000).
    type: raw
  origin_worker_id:
    description:
      - Optional Worker script tag (worker ID) to use as the application's origin. Requires traffic_type
        "worker"; mutually exclusive with origin_direct, origin_dns, origin_port, proxy_protocol, and
        argo_smart_routing. For TCP applications, tls may be "off" or "flexible"; UDP applications require tls
        "off".
    type: str
  protocol:
    description:
      - The protocol and port at Cloudflare, such as V(tcp/22). Enterprise zones can use a range, such as
        V(tcp/1000-2000).
      - Required when the object doesn't exist yet.
    type: str
  proxy_protocol:
    description:
      - Enables Proxy Protocol to the origin. Refer to L(Enable Proxy protocol,
        https://developers.cloudflare.com/spectrum/getting-started/proxy-protocol/) for implementation details
        on PROXY Protocol V1, PROXY Protocol V2, and Simple Proxy Protocol.
    type: str
    choices:
      - "off"
      - v1
      - v2
      - simple
  tls:
    description:
      - The type of TLS termination associated with the application.
      - Cloudflare uses V(off) if you never set it.
    type: str
    choices:
      - "off"
      - flexible
      - full
      - strict
  traffic_type:
    description:
      - Determines how data travels from the edge to your origin. When set to "direct", Spectrum will send
        traffic directly to your origin, and the application's type is derived from the O(protocol). When set
        to "http" or "https", Spectrum will apply Cloudflare's HTTP/HTTPS features as it sends traffic to your
        origin, and the application type matches this property exactly. When set to "worker", traffic is sent
        to the Worker specified by O(origin_worker_id).
      - Determines how traffic is sent to the origin. If absent, defaults to "direct". Direct mode uses
        origin_direct. Worker mode requires origin_worker_id, TCP or UDP with a single port, and CNAME DNS;
        origin_worker_id and origin_direct are mutually exclusive. A PAYG zone may have at most one Worker
        application per transport (one TCP and one UDP); creating another for the same transport, or
        converting another application to Worker while that quota is full, is rejected with error code 11034
        and HTTP status 400.
    type: str
    choices:
      - direct
      - http
      - https
      - worker
  virtual_network_id:
    description:
      - Optional UUID of a virtual network for routing origin traffic through tunnel virtual networks.
      - You can use a name in place of an ID.
    type: str
  match_on:
    description:
      - The options that identify an existing Spectrum application when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - dns
      - origin_worker_id
      - protocol
      - proxy_protocol
      - tls
      - traffic_type
      - virtual_network_id
    default:
      - protocol
      - dns
  state:
    description:
      - Whether the Spectrum application should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Zone Settings Write) permission.
  - Available on these zone plans - Pro, Business, Enterprise.
seealso:
  - name: Cloudflare documentation for Spectrum applications
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/spectrum/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Protect SSH to the jump host
  talorh.cloudflare.spectrum_application:
    zone_id: example.com
    protocol: tcp/22
    dns:
      type: CNAME
      name: ssh.example.com
    origin_direct:
      - tcp://192.0.2.1:22
    ip_firewall: true
    proxy_protocol: "off"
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
    argo_smart_routing:
      description:
        - 'Enables Argo Smart Routing for this application. Notes: Only available for TCP or UDP applications
          with traffic_type set to "direct".'
      returned: when Cloudflare returns it
      type: bool
    created_on:
      description:
        - When the Application was created.
      returned: when Cloudflare returns it
      type: str
    dns:
      description:
        - The hostname people connect to.
      returned: when Cloudflare returns it
      type: dict
      contains:
        name:
          description:
            - The hostname.
          returned: when Cloudflare returns it
          type: str
        type:
          description:
            - The type of DNS record associated with the application.
          returned: when Cloudflare returns it
          type: str
    edge_alpn_protocols:
      description:
        - 'ALPN protocol IDs the edge offers on client TLS connections, in preference order, for example
          V(["h2"]) for gRPC or V(["postgresql"]) for PostgreSQL direct TLS. When set, clients that offer none
          of these protocols, or no ALPN at all, are disconnected. Empty means no ALPN. Notes: Requires tls
          "flexible", "full" or "strict", and is not available with traffic_type "ftp". IDs are case-sensitive
          and unique, each 1 to 255 bytes; the list encodes to at most 65535 bytes, counting each ID plus one
          length byte.'
      returned: when Cloudflare returns it
      type: list
      elements: str
    edge_ips:
      description:
        - The anycast edge IP configuration for the hostname of this application.
      returned: when Cloudflare returns it
      type: dict
      contains:
        connectivity:
          description:
            - 'For V(type: dynamic): The IP versions supported for inbound connections on Spectrum anycast
              IPs.'
          returned: when Cloudflare returns it
          type: str
        ips:
          description:
            - 'For V(type: static): The array of customer owned IPs we broadcast via anycast for this hostname
              and application.'
          returned: when Cloudflare returns it
          type: list
          elements: str
        type:
          description:
            - 'For V(type: dynamic): The type of edge IP configuration specified. Dynamically allocated edge
              IPs use Spectrum anycast IPs in accordance with the connectivity you specify. Only valid with
              CNAME DNS names.'
            - 'For V(type: static): The type of edge IP configuration specified. Statically allocated edge IPs
              use customer IPs in accordance with the ips array you specify. Only valid with ADDRESS DNS
              names.'
          returned: when Cloudflare returns it
          type: str
    id:
      description:
        - App identifier.
      returned: when Cloudflare returns it
      type: str
    ip_firewall:
      description:
        - 'Enables IP Access Rules for this application. Notes: Only available for TCP applications.'
      returned: when Cloudflare returns it
      type: bool
    modified_on:
      description:
        - When the Application was last modified.
      returned: when Cloudflare returns it
      type: str
    origin_direct:
      description:
        - Where to send the traffic, such as V(tcp://192.0.2.1:22).
      returned: when Cloudflare returns it
      type: list
      elements: str
    origin_dns:
      description:
        - The hostname of your server. Use O(origin_port) with it.
      returned: when Cloudflare returns it
      type: dict
      contains:
        name:
          description:
            - The name of the DNS record associated with the origin.
          returned: when Cloudflare returns it
          type: str
        ttl:
          description:
            - The TTL of our resolution of your DNS record in seconds.
          returned: when Cloudflare returns it
          type: int
        type:
          description:
            - The type of DNS record associated with the origin. "" is used to specify a combination of A/AAAA
              records.
          returned: when Cloudflare returns it
          type: str
    origin_port:
      description:
        - The port on your server, or a range such as V(1000-2000).
      returned: when Cloudflare returns it
      type: raw
    origin_worker_id:
      description:
        - Optional Worker script tag (worker ID) to use as the application's origin. Requires traffic_type
          "worker"; mutually exclusive with origin_direct, origin_dns, origin_port, proxy_protocol, and
          argo_smart_routing. For TCP applications, tls may be "off" or "flexible"; UDP applications require
          tls "off".
      returned: when Cloudflare returns it
      type: str
    origin_worker_name:
      description:
        - Name of the Worker origin. Omitted when the Worker is not found or its name cannot be resolved.
      returned: when Cloudflare returns it
      type: str
    origin_worker_status:
      description:
        - Lookup status of the Worker origin. Unknown indicates that its name could not be resolved. Only
          returned for Worker origins.
      returned: when Cloudflare returns it
      type: str
    protocol:
      description:
        - The protocol and port at Cloudflare, such as V(tcp/22). Enterprise zones can use a range, such as
          V(tcp/1000-2000).
      returned: when Cloudflare returns it
      type: str
    proxy_protocol:
      description:
        - Enables Proxy Protocol to the origin. Refer to L(Enable Proxy protocol,
          https://developers.cloudflare.com/spectrum/getting-started/proxy-protocol/) for implementation
          details on PROXY Protocol V1, PROXY Protocol V2, and Simple Proxy Protocol.
      returned: when Cloudflare returns it
      type: str
    tls:
      description:
        - The type of TLS termination associated with the application.
      returned: when Cloudflare returns it
      type: str
    traffic_type:
      description:
        - Determines how data travels from the edge to your origin. When set to "direct", Spectrum will send
          traffic directly to your origin, and the application's type is derived from the V(protocol). When
          set to "http" or "https", Spectrum will apply Cloudflare's HTTP/HTTPS features as it sends traffic
          to your origin, and the application type matches this property exactly. When set to "worker",
          traffic is sent to the Worker specified by V(origin_worker_id).
        - Determines how traffic is sent to the origin. If absent, defaults to "direct". Direct mode uses
          origin_direct. Worker mode requires origin_worker_id, TCP or UDP with a single port, and CNAME DNS;
          origin_worker_id and origin_direct are mutually exclusive. A PAYG zone may have at most one Worker
          application per transport (one TCP and one UDP); creating another for the same transport, or
          converting another application to Worker while that quota is full, is rejected with error code 11034
          and HTTP status 400.
      returned: when Cloudflare returns it
      type: str
    virtual_network_id:
      description:
        - Optional UUID of a virtual network for routing origin traffic through tunnel virtual networks.
      returned: when Cloudflare returns it
      type: str
    zone_id:
      description:
        - Zone identifier.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "spectrum_application",
    "fields": {
        "argo_smart_routing": {},
        "dns": {"fields": {"name": {"nocase": True}, "type": {"nocase": True}}},
        "edge_alpn_protocols": {},
        "edge_ips": {
            "fields": {"connectivity": {"nocase": True}, "ips": {"unordered": True}, "type": {"nocase": True}}
        },
        "ip_firewall": {},
        "origin_direct": {"unordered": True},
        "origin_dns": {"fields": {"name": {"nocase": True}, "ttl": {}, "type": {"nocase": True}}},
        "origin_port": {},
        "origin_worker_id": {},
        "protocol": {"nocase": True},
        "proxy_protocol": {"nocase": True},
        "tls": {"nocase": True},
        "traffic_type": {"nocase": True},
        "virtual_network_id": {"ref": "virtual_network"},
    },
    "create": ["POST", "/zones/{zone_id}/spectrum/apps"],
    "read": ["GET", "/zones/{zone_id}/spectrum/apps/{id}"],
    "update": ["PUT", "/zones/{zone_id}/spectrum/apps/{id}"],
    "delete": ["DELETE", "/zones/{zone_id}/spectrum/apps/{id}"],
    "list": "/zones/{zone_id}/spectrum/apps",
    "match": ["protocol", "dns"],
    "required": ["dns", "protocol"],
    "defaults": {"argo_smart_routing": False, "ip_firewall": False, "tls": "off", "traffic_type": "direct"},
    "targets": {
        "virtual_network": {
            "label": "virtual network",
            "list": "/accounts/{account_id}/teamnet/virtual_networks",
            "name": "name",
            "id": "id",
            "list_query": {"is_deleted": False},
            "dead": {"deleted_at": ["*"]},
        }
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "id": dict(type="str"),
    "argo_smart_routing": dict(type="bool"),
    "dns": dict(
        type="dict",
        options={
            "name": dict(type="str"),
            "type": dict(type="str", choices=["CNAME", "ADDRESS"]),
        },
    ),
    "edge_alpn_protocols": dict(type="list", elements="str"),
    "edge_ips": dict(
        type="dict",
        options={
            "connectivity": dict(type="str", choices=["all", "ipv4", "ipv6"]),
            "ips": dict(type="list", elements="str"),
            "type": dict(type="str", choices=["dynamic", "static"]),
        },
    ),
    "ip_firewall": dict(type="bool"),
    "origin_direct": dict(type="list", elements="str"),
    "origin_dns": dict(
        type="dict",
        options={
            "name": dict(type="str"),
            "ttl": dict(type="int"),
            "type": dict(type="str", choices=["", "A", "AAAA", "SRV"]),
        },
    ),
    "origin_port": dict(type="raw"),
    "origin_worker_id": dict(type="str"),
    "protocol": dict(type="str"),
    "proxy_protocol": dict(type="str", choices=["off", "v1", "v2", "simple"]),
    "tls": dict(type="str", choices=["off", "flexible", "full", "strict"]),
    "traffic_type": dict(type="str", choices=["direct", "http", "https", "worker"]),
    "virtual_network_id": dict(type="str"),
    "match_on": dict(
        type="list",
        elements="str",
        choices=["dns", "origin_worker_id", "protocol", "proxy_protocol", "tls", "traffic_type", "virtual_network_id"],
        default=["protocol", "dns"],
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
