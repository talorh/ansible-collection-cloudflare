#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: dns_record
short_description: Manage Cloudflare DNS records
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates, updates and deletes DNS records in a zone.
  - A name can hold several records of the same type, so the module identifies a record by its name, type and
    content or data.
  - To change the content of a record in place, set O(match_on) to V(name) and V(type).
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
      - The ID of an existing DNS record.
      - You only need it to change O(name) and O(type) and O(content) and O(data), or when more than one
        object matches O(match_on).
    type: str
  comment:
    description:
      - Comments or notes about the DNS record. This field has no effect on DNS responses.
    type: str
  content:
    description:
      - The record's value, such as an IP address or a hostname. For types made of several parts, such as
        V(SRV) or V(CAA), set V(data) instead.
    type: str
  data:
    description:
      - 'For V(type: CAA): Components of a CAA record.'
      - 'For V(type: CERT): Components of a CERT record.'
      - 'For V(type: DNSKEY): Components of a DNSKEY record.'
      - 'For V(type: DS): Components of a DS record.'
      - 'For V(type: HTTPS): Components of a HTTPS record.'
      - 'For V(type: LOC): Components of a LOC record.'
      - 'For V(type: NAPTR): Components of a NAPTR record.'
      - 'For V(type: SMIMEA): Components of a SMIMEA record.'
      - 'For V(type: SRV): Components of a SRV record.'
      - 'For V(type: SSHFP): Components of a SSHFP record.'
      - 'For V(type: SVCB): Components of a SVCB record.'
      - 'For V(type: TLSA): Components of a TLSA record.'
      - 'For V(type: URI): Components of a URI record.'
    type: dict
    suboptions:
      algorithm:
        description:
          - Algorithm.
          - Between 0 and 255.
        type: float
      altitude:
        description:
          - Altitude of location in meters.
          - Between -100000 and 42849672.95.
        type: float
      certificate:
        description:
          - Certificate.
        type: str
      digest:
        description:
          - Digest.
        type: str
      digest_type:
        description:
          - Digest Type.
          - Between 0 and 255.
        type: float
      fingerprint:
        description:
          - Fingerprint.
        type: str
      flags:
        description:
          - Flags for the CAA record.
          - Flags.
        type: raw
      key_tag:
        description:
          - Key Tag.
          - Between 0 and 65535.
        type: float
      lat_degrees:
        description:
          - Degrees of latitude.
          - Between 0 and 90.
        type: float
      lat_direction:
        description:
          - Latitude direction.
        type: str
        choices:
          - "N"
          - S
      lat_minutes:
        description:
          - Minutes of latitude.
          - Between 0 and 59.
        type: float
      lat_seconds:
        description:
          - Seconds of latitude.
          - Between 0 and 59.999.
        type: float
      long_degrees:
        description:
          - Degrees of longitude.
          - Between 0 and 180.
        type: float
      long_direction:
        description:
          - Longitude direction.
        type: str
        choices:
          - E
          - W
      long_minutes:
        description:
          - Minutes of longitude.
          - Between 0 and 59.
        type: float
      long_seconds:
        description:
          - Seconds of longitude.
          - Between 0 and 59.999.
        type: float
      matching_type:
        description:
          - Matching Type.
          - Between 0 and 255.
        type: float
      order:
        description:
          - Order.
          - Between 0 and 65535.
        type: float
      port:
        description:
          - The port of the service.
          - Between 0 and 65535.
        type: float
      precision_horz:
        description:
          - Horizontal precision of location.
          - Between 0 and 90000000.
        type: float
      precision_vert:
        description:
          - Vertical precision of location.
          - Between 0 and 90000000.
        type: float
      preference:
        description:
          - Preference.
          - Between 0 and 65535.
        type: float
      priority:
        description:
          - Priority.
          - Required for MX and URI records; ignored for other record types (but may still be returned by the
            API). Records with lower priorities are preferred. This field is to be deprecated in favor of the
            priority field within the data map.
          - Between 0 and 65535.
        type: float
      protocol:
        description:
          - Protocol.
          - Between 0 and 255.
        type: float
      public_key:
        description:
          - Public Key.
        type: str
      regex:
        description:
          - Regex.
        type: str
      replacement:
        description:
          - Replacement.
        type: str
      selector:
        description:
          - Selector.
          - Between 0 and 255.
        type: float
      service:
        description:
          - Service.
        type: str
      size:
        description:
          - Size of location in meters.
          - Between 0 and 90000000.
        type: float
      tag:
        description:
          - 'Name of the property controlled by this record (e.g.: issue, issuewild, iodef).'
        type: str
      target:
        description:
          - Target.
          - A valid hostname.
          - The record content.
        type: str
      type:
        description:
          - Type.
        type: float
      usage:
        description:
          - Usage.
          - Between 0 and 255.
        type: float
      value:
        description:
          - Value of the record. This field's semantics depend on the chosen tag.
          - Value.
        type: str
      weight:
        description:
          - The record weight.
          - Between 0 and 65535.
        type: float
  name:
    description:
      - The name of the record, in Punycode. Use the full name, such as V(www.example.com). A short name such
        as V(www), or V(@) for the zone itself, also works.
      - Required when the object doesn't exist yet.
    type: str
  priority:
    description:
      - Required for MX, SRV and URI records; unused by other record types. Records with lower priorities are
        preferred.
      - Between 0 and 65535.
    type: float
  private_routing:
    description:
      - 'For V(type: A) or V(type: AAAA): Enables private network routing to the origin.'
    type: bool
  proxied:
    description:
      - Whether the record is receiving the performance and security benefits of Cloudflare.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  settings:
    description:
      - Settings for the DNS record.
    type: dict
    suboptions:
      flatten_cname:
        description:
          - If enabled, causes the CNAME record to be resolved externally and the resulting address records
            (e.g., A and AAAA) to be returned instead of the CNAME record itself. This setting is unavailable
            for proxied records, since they are always flattened.
        type: bool
      ipv4_only:
        description:
          - When enabled, only A records will be generated, and AAAA records will not be created. This setting
            is intended for exceptional cases. Note that this option only applies to proxied records and it
            has no effect on whether Cloudflare communicates with the origin using IPv4 or IPv6.
        type: bool
      ipv6_only:
        description:
          - When enabled, only AAAA records will be generated, and A records will not be created. This setting
            is intended for exceptional cases. Note that this option only applies to proxied records and it
            has no effect on whether Cloudflare communicates with the origin using IPv4 or IPv6.
        type: bool
  tags:
    description:
      - Custom tags for the DNS record. This field has no effect on DNS responses.
    type: list
    elements: str
  ttl:
    description:
      - How long resolvers may cache the record, in seconds. Use V(1) for automatic. Otherwise use 60 to
        86400, or 30 or more on an Enterprise zone.
      - Required when the object doesn't exist yet.
    type: float
  type:
    description:
      - Record type.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - A
      - AAAA
      - CNAME
      - MX
      - NS
      - OPENPGPKEY
      - PTR
      - TXT
      - CAA
      - CERT
      - DNSKEY
      - DS
      - HTTPS
      - LOC
      - NAPTR
      - SMIMEA
      - SRV
      - SSHFP
      - SVCB
      - TLSA
      - URI
  match_on:
    description:
      - The options that identify an existing DNS record when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - comment
      - content
      - data
      - name
      - priority
      - private_routing
      - proxied
      - ttl
      - type
    default:
      - name
      - type
      - content
      - data
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
  state:
    description:
      - Whether the DNS record should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(DNS Write) permission.
seealso:
  - name: Cloudflare documentation for DNS records
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/dns/manage-dns-records/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Send www through Cloudflare to a web server
  talorh.cloudflare.dns_record:
    zone_id: example.com
    name: www.example.com
    type: A
    content: 192.0.2.10
    ttl: 1
    proxied: true
    comment: Public website
    state: present
- name: Change the address of a record in place
  talorh.cloudflare.dns_record:
    zone_id: example.com
    name: www.example.com
    type: A
    content: 192.0.2.20
    ttl: 1
    proxied: true
    match_on:
      - name
      - type
    state: present
- name: Limit who can issue certificates for the domain
  talorh.cloudflare.dns_record:
    zone_id: example.com
    name: example.com
    type: CAA
    ttl: 3600
    data:
      flags: 0
      tag: issue
      value: letsencrypt.org
    match_on:
      - name
      - type
      - data
    state: present
- name: Remove an old mail record
  talorh.cloudflare.dns_record:
    zone_id: example.com
    name: example.com
    type: MX
    content: mail-old.example.com
    state: absent
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - Empty when O(state=absent).
  returned: success
  type: dict
  contains:
    comment:
      description:
        - Comments or notes about the DNS record. This field has no effect on DNS responses.
      returned: when Cloudflare returns it
      type: str
    comment_modified_on:
      description:
        - When the record comment was last modified. Omitted if there is no comment.
      returned: when Cloudflare returns it
      type: str
      sample: '2024-01-01T05:20:00.12345Z'
    content:
      description:
        - The record's value, such as an IP address or a hostname. For types made of several parts, such as
          V(SRV) or V(CAA), set V(data) instead.
      returned: when Cloudflare returns it
      type: str
    created_on:
      description:
        - When the record was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    data:
      description:
        - 'For V(type: CAA): Components of a CAA record.'
        - 'For V(type: CERT): Components of a CERT record.'
      returned: when Cloudflare returns it
      type: dict
      contains:
        algorithm:
          description:
            - Algorithm.
          returned: when Cloudflare returns it
          type: float
        altitude:
          description:
            - Altitude of location in meters.
          returned: when Cloudflare returns it
          type: float
        certificate:
          description:
            - Certificate.
          returned: when Cloudflare returns it
          type: str
        digest:
          description:
            - Digest.
          returned: when Cloudflare returns it
          type: str
        digest_type:
          description:
            - Digest Type.
          returned: when Cloudflare returns it
          type: float
        fingerprint:
          description:
            - Fingerprint.
          returned: when Cloudflare returns it
          type: str
        flags:
          description:
            - Flags for the CAA record.
            - Flags.
          returned: when Cloudflare returns it
          type: raw
        key_tag:
          description:
            - Key Tag.
          returned: when Cloudflare returns it
          type: float
        lat_degrees:
          description:
            - Degrees of latitude.
          returned: when Cloudflare returns it
          type: float
        lat_direction:
          description:
            - Latitude direction.
          returned: when Cloudflare returns it
          type: str
        lat_minutes:
          description:
            - Minutes of latitude.
          returned: when Cloudflare returns it
          type: float
        lat_seconds:
          description:
            - Seconds of latitude.
          returned: when Cloudflare returns it
          type: float
        long_degrees:
          description:
            - Degrees of longitude.
          returned: when Cloudflare returns it
          type: float
        long_direction:
          description:
            - Longitude direction.
          returned: when Cloudflare returns it
          type: str
        long_minutes:
          description:
            - Minutes of longitude.
          returned: when Cloudflare returns it
          type: float
        long_seconds:
          description:
            - Seconds of longitude.
          returned: when Cloudflare returns it
          type: float
        matching_type:
          description:
            - Matching Type.
          returned: when Cloudflare returns it
          type: float
        order:
          description:
            - Order.
          returned: when Cloudflare returns it
          type: float
        port:
          description:
            - The port of the service.
          returned: when Cloudflare returns it
          type: float
        precision_horz:
          description:
            - Horizontal precision of location.
          returned: when Cloudflare returns it
          type: float
        precision_vert:
          description:
            - Vertical precision of location.
          returned: when Cloudflare returns it
          type: float
        preference:
          description:
            - Preference.
          returned: when Cloudflare returns it
          type: float
        priority:
          description:
            - Priority.
            - Required for MX and URI records; ignored for other record types (but may still be returned by
              the API). Records with lower priorities are preferred. This field is to be deprecated in favor
              of the priority field within the data map.
          returned: when Cloudflare returns it
          type: float
        protocol:
          description:
            - Protocol.
          returned: when Cloudflare returns it
          type: float
        public_key:
          description:
            - Public Key.
          returned: when Cloudflare returns it
          type: str
        regex:
          description:
            - Regex.
          returned: when Cloudflare returns it
          type: str
        replacement:
          description:
            - Replacement.
          returned: when Cloudflare returns it
          type: str
        selector:
          description:
            - Selector.
          returned: when Cloudflare returns it
          type: float
        service:
          description:
            - Service.
          returned: when Cloudflare returns it
          type: str
        size:
          description:
            - Size of location in meters.
          returned: when Cloudflare returns it
          type: float
        tag:
          description:
            - 'Name of the property controlled by this record (e.g.: issue, issuewild, iodef).'
          returned: when Cloudflare returns it
          type: str
        target:
          description:
            - Target.
            - A valid hostname.
          returned: when Cloudflare returns it
          type: str
        type:
          description:
            - Type.
          returned: when Cloudflare returns it
          type: float
        usage:
          description:
            - Usage.
          returned: when Cloudflare returns it
          type: float
        value:
          description:
            - Value of the record. This field's semantics depend on the chosen tag.
            - Value.
          returned: when Cloudflare returns it
          type: str
        weight:
          description:
            - The record weight.
          returned: when Cloudflare returns it
          type: float
    id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
      sample: 023e105f4ecef8ad9ca31a8372d0c353
    meta:
      description:
        - Extra Cloudflare-specific information about the record.
      returned: when Cloudflare returns it
      type: str
    modified_on:
      description:
        - When the record was last modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    name:
      description:
        - The name of the record, in Punycode. Use the full name, such as V(www.example.com). A short name
          such as V(www), or V(@) for the zone itself, also works.
      returned: when Cloudflare returns it
      type: str
    priority:
      description:
        - Required for MX, SRV and URI records; unused by other record types. Records with lower priorities
          are preferred.
      returned: when Cloudflare returns it
      type: float
    private_routing:
      description:
        - 'For V(type: A) or V(type: AAAA): Enables private network routing to the origin.'
      returned: when Cloudflare returns it
      type: bool
    proxiable:
      description:
        - Whether the record can be proxied by Cloudflare or not.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    proxied:
      description:
        - Whether the record is receiving the performance and security benefits of Cloudflare.
      returned: when Cloudflare returns it
      type: bool
    settings:
      description:
        - Settings for the DNS record.
      returned: when Cloudflare returns it
      type: dict
      contains:
        flatten_cname:
          description:
            - If enabled, causes the CNAME record to be resolved externally and the resulting address records
              (e.g., A and AAAA) to be returned instead of the CNAME record itself. This setting is
              unavailable for proxied records, since they are always flattened.
          returned: when Cloudflare returns it
          type: bool
        ipv4_only:
          description:
            - When enabled, only A records will be generated, and AAAA records will not be created. This
              setting is intended for exceptional cases. Note that this option only applies to proxied records
              and it has no effect on whether Cloudflare communicates with the origin using IPv4 or IPv6.
          returned: when Cloudflare returns it
          type: bool
        ipv6_only:
          description:
            - When enabled, only AAAA records will be generated, and A records will not be created. This
              setting is intended for exceptional cases. Note that this option only applies to proxied records
              and it has no effect on whether Cloudflare communicates with the origin using IPv4 or IPv6.
          returned: when Cloudflare returns it
          type: bool
    tags:
      description:
        - Custom tags for the DNS record. This field has no effect on DNS responses.
      returned: when Cloudflare returns it
      type: list
      elements: str
    tags_modified_on:
      description:
        - When the record tags were last modified. Omitted if there are no tags.
      returned: when Cloudflare returns it
      type: str
      sample: '2025-01-01T05:20:00.12345Z'
    ttl:
      description:
        - How long resolvers may cache the record, in seconds. Use V(1) for automatic. Otherwise use 60 to
          86400, or 30 or more on an Enterprise zone.
      returned: when Cloudflare returns it
      type: float
    type:
      description:
        - Record type.
      returned: when Cloudflare returns it
      type: str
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

from ansible_collections.talorh.cloudflare.plugins.module_utils.dns import DnsRecord
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "dns_record",
    "fields": {
        "comment": {},
        "content": {"txt": True},
        "data": {
            "fields": {
                "algorithm": {},
                "altitude": {},
                "certificate": {},
                "digest": {},
                "digest_type": {},
                "fingerprint": {},
                "flags": {},
                "key_tag": {},
                "lat_degrees": {},
                "lat_direction": {"nocase": True},
                "lat_minutes": {},
                "lat_seconds": {},
                "long_degrees": {},
                "long_direction": {"nocase": True},
                "long_minutes": {},
                "long_seconds": {},
                "matching_type": {},
                "order": {},
                "port": {},
                "precision_horz": {},
                "precision_vert": {},
                "preference": {},
                "priority": {},
                "protocol": {},
                "public_key": {},
                "regex": {},
                "replacement": {},
                "selector": {},
                "service": {},
                "size": {},
                "tag": {},
                "target": {},
                "type": {},
                "usage": {},
                "value": {},
                "weight": {},
            }
        },
        "name": {"nocase": True},
        "priority": {},
        "private_routing": {},
        "proxied": {},
        "settings": {"fields": {"flatten_cname": {}, "ipv4_only": {}, "ipv6_only": {}}},
        "tags": {"unordered": True},
        "ttl": {},
        "type": {"nocase": True},
    },
    "create": ["POST", "/zones/{zone_id}/dns_records"],
    "read": ["GET", "/zones/{zone_id}/dns_records/{id}"],
    "update": ["PUT", "/zones/{zone_id}/dns_records/{id}"],
    "delete": ["DELETE", "/zones/{zone_id}/dns_records/{id}"],
    "list": "/zones/{zone_id}/dns_records",
    "match": ["name", "type", "content", "data"],
    "query": {"name": "name", "type": "type"},
    "required": ["name", "ttl", "type"],
    "immutable": ["type"],
    "defaults": {"proxied": False},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "id": dict(type="str"),
    "comment": dict(type="str"),
    "content": dict(type="str"),
    "data": dict(
        type="dict",
        options={
            "algorithm": dict(type="float"),
            "altitude": dict(type="float"),
            "certificate": dict(type="str"),
            "digest": dict(type="str"),
            "digest_type": dict(type="float"),
            "fingerprint": dict(type="str"),
            "flags": dict(type="raw"),
            "key_tag": dict(type="float", no_log=False),
            "lat_degrees": dict(type="float"),
            "lat_direction": dict(type="str", choices=["N", "S"]),
            "lat_minutes": dict(type="float"),
            "lat_seconds": dict(type="float"),
            "long_degrees": dict(type="float"),
            "long_direction": dict(type="str", choices=["E", "W"]),
            "long_minutes": dict(type="float"),
            "long_seconds": dict(type="float"),
            "matching_type": dict(type="float"),
            "order": dict(type="float"),
            "port": dict(type="float"),
            "precision_horz": dict(type="float"),
            "precision_vert": dict(type="float"),
            "preference": dict(type="float"),
            "priority": dict(type="float"),
            "protocol": dict(type="float"),
            "public_key": dict(type="str", no_log=False),
            "regex": dict(type="str"),
            "replacement": dict(type="str"),
            "selector": dict(type="float"),
            "service": dict(type="str"),
            "size": dict(type="float"),
            "tag": dict(type="str"),
            "target": dict(type="str"),
            "type": dict(type="float"),
            "usage": dict(type="float"),
            "value": dict(type="str"),
            "weight": dict(type="float"),
        },
    ),
    "name": dict(type="str"),
    "priority": dict(type="float"),
    "private_routing": dict(type="bool"),
    "proxied": dict(type="bool"),
    "settings": dict(
        type="dict",
        options={
            "flatten_cname": dict(type="bool"),
            "ipv4_only": dict(type="bool"),
            "ipv6_only": dict(type="bool"),
        },
    ),
    "tags": dict(type="list", elements="str"),
    "ttl": dict(type="float"),
    "type": dict(
        type="str",
        choices=[
            "A",
            "AAAA",
            "CNAME",
            "MX",
            "NS",
            "OPENPGPKEY",
            "PTR",
            "TXT",
            "CAA",
            "CERT",
            "DNSKEY",
            "DS",
            "HTTPS",
            "LOC",
            "NAPTR",
            "SMIMEA",
            "SRV",
            "SSHFP",
            "SVCB",
            "TLSA",
            "URI",
        ],
    ),
    "match_on": dict(
        type="list",
        elements="str",
        choices=["comment", "content", "data", "name", "priority", "private_routing", "proxied", "ttl", "type"],
        default=["name", "type", "content", "data"],
    ),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=DnsRecord)


if __name__ == "__main__":
    main()
