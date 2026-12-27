#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: account_dns_settings
short_description: Configure Cloudflare account DNS settings
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Sets the DNS defaults that new zones in an account start with.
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
  enforce_dns_only:
    description:
      - When enabled, forces all proxied DNS records in the account to behave as DNS-only at the edge,
        regardless of each record's individual proxy setting. Note that this account-level override does not
        modify the records themselves; it only affects how they are served at the edge. See more on L(Enforce
        DNS-only, https://developers.cloudflare.com/dns/proxy-status/enforce-dns-only).
    type: bool
  zone_defaults:
    description:
      - Default settings for new zones created in this account.
    type: dict
    suboptions:
      flatten_all_cnames:
        description:
          - Whether to flatten all CNAME records in the zone. Note that, due to DNS limitations, a CNAME
            record at the zone apex will always be flattened.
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
          - Settings determining the nameservers through which the zone should be available.
        type: dict
        suboptions:
          type:
            description:
              - Nameserver type.
            type: str
            choices:
              - cloudflare.standard
              - cloudflare.advanced
              - cloudflare.standard.random
              - custom.account
              - custom.tenant
      ns_ttl:
        description:
          - The time to live (TTL) of the zone's nameserver (NS) records.
          - Between 30 and 86400.
        type: float
      secondary_overrides:
        description:
          - Allows a Secondary DNS zone to use (proxied) override records and CNAME flattening at the zone
            apex.
        type: bool
      soa:
        description:
          - Components of the zone's SOA record.
        type: dict
        suboptions:
          expire:
            description:
              - Time in seconds of being unable to query the primary server after which secondary servers
                should stop serving the zone.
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
              - Time in seconds after which secondary servers should re-check the SOA record to see if the
                zone has been updated.
              - Between 600 and 86400.
            type: float
          retry:
            description:
              - Time in seconds after which secondary servers should retry queries after the primary server
                was unresponsive.
              - Between 600 and 86400.
            type: float
          rname:
            description:
              - The email address of the zone administrator, with the first label representing the local part
                of the email address.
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
  - The API token needs the C(Account DNS Settings Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for account DNS settings
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/dns/additional-options/dns-zone-defaults/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Give new zones advanced nameservers
  talorh.cloudflare.account_dns_settings:
    account_id: Example Bank
    zone_defaults:
      nameservers:
        type: cloudflare.advanced
      multi_provider: false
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
    enforce_dns_only:
      description:
        - When enabled, forces all proxied DNS records in the account to behave as DNS-only at the edge,
          regardless of each record's individual proxy setting. Note that this account-level override does not
          modify the records themselves; it only affects how they are served at the edge. See more on
          L(Enforce DNS-only, https://developers.cloudflare.com/dns/proxy-status/enforce-dns-only).
      returned: when Cloudflare returns it
      type: bool
      sample: false
    zone_defaults:
      description:
        - Default settings for new zones created in this account.
      returned: when Cloudflare returns it
      type: dict
      contains:
        flatten_all_cnames:
          description:
            - Whether to flatten all CNAME records in the zone. Note that, due to DNS limitations, a CNAME
              record at the zone apex will always be flattened.
          returned: when Cloudflare returns it
          type: bool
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
        nameservers:
          description:
            - Settings determining the nameservers through which the zone should be available.
          returned: when Cloudflare returns it
          type: dict
          contains:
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
        secondary_overrides:
          description:
            - Allows a Secondary DNS zone to use (proxied) override records and CNAME flattening at the zone
              apex.
          returned: when Cloudflare returns it
          type: bool
        soa:
          description:
            - Components of the zone's SOA record.
          returned: when Cloudflare returns it
          type: dict
          contains:
            expire:
              description:
                - Time in seconds of being unable to query the primary server after which secondary servers
                  should stop serving the zone.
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
                - Time in seconds after which secondary servers should re-check the SOA record to see if the
                  zone has been updated.
              returned: when Cloudflare returns it
              type: float
            retry:
              description:
                - Time in seconds after which secondary servers should retry queries after the primary server
                  was unresponsive.
              returned: when Cloudflare returns it
              type: float
            rname:
              description:
                - The email address of the zone administrator, with the first label representing the local
                  part of the email address.
              returned: when Cloudflare returns it
              type: str
            ttl:
              description:
                - The time to live (TTL) of the SOA record itself.
              returned: when Cloudflare returns it
              type: float
        zone_mode:
          description:
            - Whether the zone mode is a regular or CDN/DNS only zone.
          returned: when Cloudflare returns it
          type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "account_dns_settings",
    "fields": {
        "enforce_dns_only": {},
        "zone_defaults": {
            "fields": {
                "flatten_all_cnames": {},
                "internal_dns": {"fields": {"reference_zone_id": {"ref": "zone"}}},
                "multi_provider": {},
                "nameservers": {"fields": {"type": {"nocase": True}}},
                "ns_ttl": {},
                "secondary_overrides": {},
                "soa": {
                    "fields": {
                        "expire": {},
                        "min_ttl": {},
                        "mname": {},
                        "refresh": {},
                        "retry": {},
                        "rname": {},
                        "ttl": {},
                    }
                },
                "zone_mode": {"nocase": True},
            }
        },
    },
    "create": ["PATCH", "/accounts/{account_id}/dns_settings"],
    "read": ["GET", "/accounts/{account_id}/dns_settings"],
    "update": ["PATCH", "/accounts/{account_id}/dns_settings"],
    "targets": {"zone": {"label": "zone", "list": "/zones", "name": "name", "id": "id"}},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "enforce_dns_only": dict(type="bool"),
    "zone_defaults": dict(
        type="dict",
        options={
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
                    "type": dict(
                        type="str",
                        choices=[
                            "cloudflare.standard",
                            "cloudflare.advanced",
                            "cloudflare.standard.random",
                            "custom.account",
                            "custom.tenant",
                        ],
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
        },
    ),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
