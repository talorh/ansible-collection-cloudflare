#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_tunnel_warp_connector_config
short_description: Configure Cloudflare WARP Connector settings
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Sets up high availability for WARP Connector.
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
      - Provider-specific configuration. Required shape depends on ha_mode. For V(aws), must contain
        V(fnr_id). For V(local), must contain V(vips). For V(none) and V(disabled), must be empty or omitted.
    type: dict
    suboptions:
      fnr_id:
        description:
          - Floating Network Resource ID — the secondary ENI that is moved between nodes on failover.
        type: str
      vips:
        description:
          - VIPs to assign on the CloudflareWARP interface.
        type: list
        elements: dict
        suboptions:
          address:
            description:
              - Virtual IP address (IPv4 or IPv6).
            type: str
            required: true
  ha_mode:
    description:
      - High-availability mode for the Mesh node. V(none) means HA is enabled but no provider is configured
        yet (newly created nodes default to this). V(disabled) means HA is explicitly turned off. V(aws) uses
        AWS ENI move for failover. V(local) uses virtual IPs (VIPs) on the local interface.
      - Required.
    type: str
    choices:
      - none
      - disabled
      - aws
      - local
notes:
  - 'The API token needs the C(Cloudflare One Connector: WARP Write) permission.'
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for WARP Connector settings
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-mesh/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Share an address between two connectors
  talorh.cloudflare.zero_trust_tunnel_warp_connector_config:
    account_id: Example Bank
    tunnel_id: '{{ melbourne_branch.id }}'
    ha_mode: local
    config:
      vips:
        - address: 10.30.0.1/24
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
    config:
      description:
        - Provider-specific configuration. Required shape depends on ha_mode. For V(aws), must contain
          V(fnr_id). For V(local), must contain V(vips). For V(none) and V(disabled), must be empty or
          omitted.
      returned: when Cloudflare returns it
      type: dict
      contains:
        fnr_id:
          description:
            - Floating Network Resource ID — the secondary ENI that is moved between nodes on failover.
          returned: when Cloudflare returns it
          type: str
        vips:
          description:
            - VIPs to assign on the CloudflareWARP interface.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            address:
              description:
                - Virtual IP address (IPv4 or IPv6).
              returned: when Cloudflare returns it
              type: str
    configuration_version:
      description:
        - Monotonically increasing configuration version, incremented on each PUT.
      returned: when Cloudflare returns it
      type: int
    created_at:
      description:
        - Timestamp of when the resource was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2021-01-25T18:22:34.317854Z'
    ha_mode:
      description:
        - High-availability mode for the Mesh node. V(none) means HA is enabled but no provider is configured
          yet (newly created nodes default to this). V(disabled) means HA is explicitly turned off. V(aws)
          uses AWS ENI move for failover. V(local) uses virtual IPs (VIPs) on the local interface.
      returned: when Cloudflare returns it
      type: str
      sample: aws
    updated_at:
      description:
        - Timestamp of the last update. Null if never updated.
      returned: when Cloudflare returns it
      type: str
      sample: '2021-01-25T18:22:34.317854Z'
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_tunnel_warp_connector_config",
    "fields": {"config": {"fields": {"fnr_id": {}, "vips": {"fields": {"address": {}}}}}, "ha_mode": {"nocase": True}},
    "create": ["PUT", "/accounts/{account_id}/warp_connector/{tunnel_id}/configurations"],
    "read": ["GET", "/accounts/{account_id}/warp_connector/{tunnel_id}/configurations"],
    "update": ["PUT", "/accounts/{account_id}/warp_connector/{tunnel_id}/configurations"],
    "required": ["ha_mode"],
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
            "fnr_id": dict(type="str"),
            "vips": dict(
                type="list",
                elements="dict",
                options={
                    "address": dict(type="str", required=True),
                },
            ),
        },
    ),
    "ha_mode": dict(type="str", choices=["none", "disabled", "aws", "local"]),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
