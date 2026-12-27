#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_device_managed_networks
short_description: Manage Cloudflare managed networks
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Lets the Cloudflare One Client recognise your offices, so a profile can apply only there.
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
      - The ID of an existing managed network.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  config:
    description:
      - The configuration object containing information for the WARP client to detect the managed network.
      - Required when the object doesn't exist yet.
    type: dict
    suboptions:
      sha256:
        description:
          - The SHA-256 fingerprint of the server's certificate.
        type: str
      tls_sockaddr:
        description:
          - The address and port of a TLS server that is only reachable in the office, such as
            V(10.20.0.10:443).
        type: str
        required: true
  name:
    description:
      - The name of the network.
      - Required when the object doesn't exist yet.
    type: str
  type:
    description:
      - How to recognise the network.
      - Required when the object doesn't exist yet.
    type: str
    choices:
      - tls
  match_on:
    description:
      - The options that identify an existing managed network when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
      - type
    default:
      - name
  state:
    description:
      - Whether the managed network should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Zero Trust Write) permission.
seealso:
  - name: Cloudflare documentation for managed networks
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Recognise the Sydney office
  talorh.cloudflare.zero_trust_device_managed_networks:
    account_id: Example Bank
    name: Sydney office
    type: tls
    config:
      tls_sockaddr: 10.20.0.10:443
      sha256: b5bb9d8014a0f9b1d61e21e796d78dccdf1352f23cd32812f4850b878ae4944c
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
        - The account ID.
      returned: when Cloudflare returns it
      type: str
    config:
      description:
        - The configuration object containing information for the WARP client to detect the managed network.
      returned: when Cloudflare returns it
      type: dict
      contains:
        sha256:
          description:
            - The SHA-256 fingerprint of the server's certificate.
          returned: when Cloudflare returns it
          type: str
        tls_sockaddr:
          description:
            - The address and port of a TLS server that is only reachable in the office, such as
              V(10.20.0.10:443).
          returned: when Cloudflare returns it
          type: str
    name:
      description:
        - The name of the network.
      returned: when Cloudflare returns it
      type: str
      sample: managed-network-1
    network_id:
      description:
        - API UUID.
      returned: when Cloudflare returns it
      type: str
      sample: f174e90a-fafe-4643-bbbc-4a0ed4fc8415
    type:
      description:
        - How to recognise the network.
      returned: when Cloudflare returns it
      type: str
      sample: tls
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_device_managed_networks",
    "fields": {
        "config": {"fields": {"sha256": {"nocase": True}, "tls_sockaddr": {}}},
        "name": {},
        "type": {"nocase": True},
    },
    "create": ["POST", "/accounts/{account_id}/devices/networks"],
    "read": ["GET", "/accounts/{account_id}/devices/networks/{id}"],
    "update": ["PUT", "/accounts/{account_id}/devices/networks/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/devices/networks/{id}"],
    "list": "/accounts/{account_id}/devices/networks",
    "id": "network_id",
    "match": ["name"],
    "required": ["config", "name", "type"],
    "missing": [2053],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "config": dict(
        type="dict",
        options={
            "sha256": dict(type="str"),
            "tls_sockaddr": dict(type="str", required=True),
        },
    ),
    "name": dict(type="str"),
    "type": dict(type="str", choices=["tls"]),
    "match_on": dict(type="list", elements="str", choices=["name", "type"], default=["name"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
