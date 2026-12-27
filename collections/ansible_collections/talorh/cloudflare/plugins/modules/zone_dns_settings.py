#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zone_dns_settings
short_description: Configure Cloudflare zone DNS settings
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Sets how Cloudflare answers DNS queries for a zone, including its nameservers, SOA record and CNAME
    flattening.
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
  flatten_all_cnames:
    description:
      - Whether to flatten all CNAME records in the zone. Note that, due to DNS limitations, a CNAME record at
        the zone apex will always be flattened.
    type: bool
  internal_dns:
    description:
      - Settings for this internal zone.
    type: dict
    suboptions:
      reference_zone_id:
        description:
          - The ID or name of the zone to fallback to.
        type: str
  multi_provider:
    description:
      - Whether to enable multi-provider DNS, which causes Cloudflare to activate the zone even when
        non-Cloudflare NS records exist, and to respect NS records at the zone apex during outbound zone
        transfers.
    type: bool
  nameservers:
    description:
      - Controls the nameservers through which the zone is available.
    type: dict
    suboptions:
      nameserver_set_id:
        description:
          - 'For V(type: custom): Identifier of the account-owned Custom Nameserver Set to use for this zone.'
        type: str
      ns_set:
        description:
          - 'For V(type: custom.account) or V(type: custom.tenant) or V(type: custom.zone): Configured
            nameserver set number to use for this zone.'
          - Between 1 and 5.
        type: int
      type:
        description:
          - Nameserver type.
        type: str
        choices:
          - cloudflare.standard
          - cloudflare.advanced
          - custom.account
          - custom.tenant
          - custom.zone
          - custom
        required: true
  ns_ttl:
    description:
      - The time to live (TTL) of the zone's nameserver (NS) records.
      - Between 30 and 86400.
    type: float
  secondary_overrides:
    description:
      - Allows a Secondary DNS zone to use (proxied) override records and CNAME flattening at the zone apex.
    type: bool
  soa:
    description:
      - Components of the zone's SOA record.
    type: dict
    suboptions:
      expire:
        description:
          - Time in seconds of being unable to query the primary server after which secondary servers should
            stop serving the zone.
          - Between 86400 and 2419200.
        type: float
      min_ttl:
        description:
          - The time to live (TTL) for negative caching of records within the zone.
          - Between 60 and 86400.
        type: float
      mname:
        description:
          - The primary nameserver, which may be used for outbound zone transfers. If null, a
            Cloudflare-assigned value will be used.
        type: str
      refresh:
        description:
          - Time in seconds after which secondary servers should re-check the SOA record to see if the zone
            has been updated.
          - Between 600 and 86400.
        type: float
      retry:
        description:
          - Time in seconds after which secondary servers should retry queries after the primary server was
            unresponsive.
          - Between 600 and 86400.
        type: float
      rname:
        description:
          - The email address of the zone administrator, with the first label representing the local part of
            the email address.
        type: str
      ttl:
        description:
          - The time to live (TTL) of the SOA record itself.
          - Between 300 and 86400.
        type: float
  zone_mode:
    description:
      - Whether the zone mode is a regular or CDN/DNS only zone.
    type: str
    choices:
      - standard
      - cdn_only
      - dns_only
notes:
  - The API token needs the C(Zone DNS Settings Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for zone DNS settings
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/dns/nameservers/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Flatten every CNAME and allow a second DNS provider
  talorh.cloudflare.zone_dns_settings:
    zone_id: example.com
    flatten_all_cnames: true
    multi_provider: true
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - The settings after the module ran.
  returned: success
  type: dict
  contains:
    flatten_all_cnames:
      description:
        - Whether to flatten all CNAME records in the zone. Note that, due to DNS limitations, a CNAME record
          at the zone apex will always be flattened.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    internal_dns:
      description:
        - Settings for this internal zone.
      returned: when Cloudflare returns it
      type: dict
      contains:
        reference_zone_id:
          description:
            - The ID of the zone to fallback to.
          returned: when Cloudflare returns it
          type: str
    multi_provider:
      description:
        - Whether to enable multi-provider DNS, which causes Cloudflare to activate the zone even when
          non-Cloudflare NS records exist, and to respect NS records at the zone apex during outbound zone
          transfers.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    nameservers:
      description:
        - Controls the nameservers through which the zone is available.
      returned: when Cloudflare returns it
      type: dict
      contains:
        nameserver_set_id:
          description:
            - 'For V(type: custom): Identifier of the account-owned Custom Nameserver Set to use for this
              zone.'
          returned: when Cloudflare returns it
          type: str
        ns_set:
          description:
            - 'For V(type: custom.account) or V(type: custom.tenant) or V(type: custom.zone): Configured
              nameserver set number to use for this zone.'
          returned: when Cloudflare returns it
          type: int
        type:
          description:
            - Nameserver type.
          returned: when Cloudflare returns it
          type: str
    ns_ttl:
      description:
        - The time to live (TTL) of the zone's nameserver (NS) records.
      returned: when Cloudflare returns it
      type: float
      sample: 86400
    secondary_overrides:
      description:
        - Allows a Secondary DNS zone to use (proxied) override records and CNAME flattening at the zone apex.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    soa:
      description:
        - Components of the zone's SOA record.
      returned: when Cloudflare returns it
      type: dict
      contains:
        expire:
          description:
            - Time in seconds of being unable to query the primary server after which secondary servers should
              stop serving the zone.
          returned: when Cloudflare returns it
          type: float
        min_ttl:
          description:
            - The time to live (TTL) for negative caching of records within the zone.
          returned: when Cloudflare returns it
          type: float
        mname:
          description:
            - The primary nameserver, which may be used for outbound zone transfers. If null, a
              Cloudflare-assigned value will be used.
          returned: when Cloudflare returns it
          type: str
        refresh:
          description:
            - Time in seconds after which secondary servers should re-check the SOA record to see if the zone
              has been updated.
          returned: when Cloudflare returns it
          type: float
        retry:
          description:
            - Time in seconds after which secondary servers should retry queries after the primary server was
              unresponsive.
          returned: when Cloudflare returns it
          type: float
        rname:
          description:
            - The email address of the zone administrator, with the first label representing the local part of
              the email address.
          returned: when Cloudflare returns it
          type: str
        ttl:
          description:
            - The time to live (TTL) of the SOA record itself.
          returned: when Cloudflare returns it
          type: float
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
    zone_mode:
      description:
        - Whether the zone mode is a regular or CDN/DNS only zone.
      returned: when Cloudflare returns it
      type: str
      sample: dns_only
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zone_dns_settings",
    "fields": {
        "flatten_all_cnames": {},
        "internal_dns": {"fields": {"reference_zone_id": {"ref": "zone"}}},
        "multi_provider": {},
        "nameservers": {"fields": {"nameserver_set_id": {}, "ns_set": {}, "type": {"nocase": True}}},
        "ns_ttl": {},
        "secondary_overrides": {},
        "soa": {
            "fields": {"expire": {}, "min_ttl": {}, "mname": {}, "refresh": {}, "retry": {}, "rname": {}, "ttl": {}}
        },
        "zone_mode": {"nocase": True},
    },
    "create": ["PATCH", "/zones/{zone_id}/dns_settings"],
    "read": ["GET", "/zones/{zone_id}/dns_settings"],
    "update": ["PATCH", "/zones/{zone_id}/dns_settings"],
    "targets": {"zone": {"label": "zone", "list": "/zones", "name": "name", "id": "id"}},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "flatten_all_cnames": dict(type="bool"),
    "internal_dns": dict(
        type="dict",
        options={
            "reference_zone_id": dict(type="str"),
        },
    ),
    "multi_provider": dict(type="bool"),
    "nameservers": dict(
        type="dict",
        options={
            "nameserver_set_id": dict(type="str"),
            "ns_set": dict(type="int"),
            "type": dict(
                type="str",
                choices=[
                    "cloudflare.standard",
                    "cloudflare.advanced",
                    "custom.account",
                    "custom.tenant",
                    "custom.zone",
                    "custom",
                ],
                required=True,
            ),
        },
    ),
    "ns_ttl": dict(type="float"),
    "secondary_overrides": dict(type="bool"),
    "soa": dict(
        type="dict",
        options={
            "expire": dict(type="float"),
            "min_ttl": dict(type="float"),
            "mname": dict(type="str"),
            "refresh": dict(type="float"),
            "retry": dict(type="float"),
            "rname": dict(type="str"),
            "ttl": dict(type="float"),
        },
    ),
    "zone_mode": dict(type="str", choices=["standard", "cdn_only", "dns_only"]),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
