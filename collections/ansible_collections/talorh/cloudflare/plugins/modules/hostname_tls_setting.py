#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: hostname_tls_setting
short_description: Manage Cloudflare TLS settings of a hostname
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Sets the minimum TLS version, ciphers or HTTP/2 for one hostname.
  - Needs Advanced Certificate Manager.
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
  hostname:
    description:
      - The hostname to change it for.
    type: str
    required: true
  setting_id:
    description:
      - The setting to change.
    type: str
    choices:
      - ciphers
      - min_tls_version
      - http2
    required: true
  value:
    description:
      - The setting's value. V(min_tls_version) takes a version such as V(1.2), V(ciphers) takes a list, and
        V(http2) takes V(on) or V(off).
      - Required when the object doesn't exist yet.
    type: raw
  state:
    description:
      - Whether the hostname TLS setting should exist.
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
  - name: Cloudflare documentation for TLS settings of a hostname
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/ssl/edge-certificates/additional-options/minimum-tls/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Require TLS 1.3 on the payments hostname
  talorh.cloudflare.hostname_tls_setting:
    zone_id: example.com
    setting_id: min_tls_version
    hostname: payments.example.com
    value: '1.3'
    state: present
- name: Limit the ciphers of a legacy hostname
  talorh.cloudflare.hostname_tls_setting:
    zone_id: example.com
    setting_id: ciphers
    hostname: legacy.example.com
    value:
      - ECDHE-RSA-AES128-GCM-SHA256
      - ECDHE-RSA-AES256-GCM-SHA384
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
        - This is the time the tls setting was originally created for this hostname.
      returned: when Cloudflare returns it
      type: str
      sample: '2023-07-10T20:01:50.219171Z'
    status:
      description:
        - Deployment status for the given tls setting.
      returned: when Cloudflare returns it
      type: str
      sample: pending_deployment
    updated_at:
      description:
        - This is the time the tls setting was updated.
      returned: when Cloudflare returns it
      type: str
      sample: '2023-07-10T20:01:50.219171Z'
    value:
      description:
        - The setting's value. V(min_tls_version) takes a version such as V(1.2), V(ciphers) takes a list, and
          V(http2) takes V(on) or V(off).
      returned: when Cloudflare returns it
      type: raw
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "hostname_tls_setting",
    "fields": {"value": {}},
    "create": ["PUT", "/zones/{zone_id}/hostnames/settings/{setting_id}/{hostname}"],
    "read": ["GET", "/zones/{zone_id}/hostnames/settings/{setting_id}/{hostname}"],
    "update": ["PUT", "/zones/{zone_id}/hostnames/settings/{setting_id}/{hostname}"],
    "delete": ["DELETE", "/zones/{zone_id}/hostnames/settings/{setting_id}/{hostname}"],
    "required": ["value"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "hostname": dict(type="str", required=True),
    "setting_id": dict(type="str", choices=["ciphers", "min_tls_version", "http2"], required=True),
    "value": dict(type="raw"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
