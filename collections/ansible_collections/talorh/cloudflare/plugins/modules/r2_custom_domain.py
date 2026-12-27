#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: r2_custom_domain
short_description: Manage Cloudflare R2 custom domains
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Serves a public bucket from a hostname in one of your zones.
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
  bucket_name:
    description:
      - The name of the bucket.
    type: str
    required: true
  domain:
    description:
      - The hostname.
    type: str
    required: true
  ciphers:
    description:
      - An allowlist of ciphers for TLS termination. These ciphers must be in the BoringSSL format.
    type: list
    elements: str
  enabled:
    description:
      - Whether people can use the hostname.
      - Required when the object doesn't exist yet.
    type: bool
  min_tls:
    description:
      - Minimum TLS Version the custom domain will accept for incoming connections. If not set, defaults to
        1.0.
    type: str
    choices:
      - '1.0'
      - '1.1'
      - '1.2'
      - '1.3'
  zone_id:
    description:
      - The ID of the zone the hostname is in.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  jurisdiction:
    description:
      - The jurisdiction the bucket is in.
    type: str
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
  state:
    description:
      - Whether the R2 custom domain should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Workers R2 Storage Write) permission.
seealso:
  - name: Cloudflare documentation for R2 custom domains
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/r2/buckets/public-buckets/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Serve images from our own hostname
  talorh.cloudflare.r2_custom_domain:
    account_id: Example Bank
    bucket_name: example-images
    domain: images.example.com
    zone_id: 023e105f4ecef8ad9ca31a8372d0c353
    enabled: true
    min_tls: '1.2'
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
        - Cloudflare account ID that owns the R2 resource.
      returned: when Cloudflare returns it
      type: str
    ciphers:
      description:
        - An allowlist of ciphers for TLS termination. These ciphers must be in the BoringSSL format.
      returned: when Cloudflare returns it
      type: list
      elements: str
    domain:
      description:
        - The hostname.
      returned: when Cloudflare returns it
      type: str
    enabled:
      description:
        - Whether people can use the hostname.
      returned: when Cloudflare returns it
      type: bool
    min_tls:
      description:
        - Minimum TLS Version the custom domain will accept for incoming connections. If not set, defaults to
          1.0.
      returned: when Cloudflare returns it
      type: str
    status:
      description:
        - The status.
      returned: when Cloudflare returns it
      type: dict
      contains:
        ownership:
          description:
            - Ownership status of the domain.
          returned: when Cloudflare returns it
          type: str
        ssl:
          description:
            - SSL certificate status.
          returned: when Cloudflare returns it
          type: str
    zone_id:
      description:
        - The ID of the zone the hostname is in.
      returned: when Cloudflare returns it
      type: str
    zone_name:
      description:
        - Zone that the custom domain resides in.
      returned: when Cloudflare returns it
      type: str
    jurisdiction:
      description:
        - The jurisdiction the bucket is in.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.storage import R2CustomDomain
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "r2_custom_domain",
    "fields": {
        "ciphers": {"unordered": True},
        "enabled": {},
        "min_tls": {"wire": "minTLS", "nocase": True},
        "zone_id": {"wire": "zoneId"},
        "jurisdiction": {},
        "domain": {"nocase": True},
    },
    "create": ["POST", "/accounts/{account_id}/r2/buckets/{bucket_name}/domains/custom"],
    "read": ["GET", "/accounts/{account_id}/r2/buckets/{bucket_name}/domains/custom/{domain}"],
    "update": ["PUT", "/accounts/{account_id}/r2/buckets/{bucket_name}/domains/custom/{domain}"],
    "delete": ["DELETE", "/accounts/{account_id}/r2/buckets/{bucket_name}/domains/custom/{domain}"],
    "id": "domain",
    "required": ["enabled", "zone_id"],
    "immutable": ["zone_id"],
    "option_headers": {"jurisdiction": "cf-r2-jurisdiction"},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "bucket_name": dict(type="str", required=True),
    "domain": dict(type="str", required=True),
    "ciphers": dict(type="list", elements="str"),
    "enabled": dict(type="bool"),
    "min_tls": dict(type="str", choices=["1.0", "1.1", "1.2", "1.3"]),
    "zone_id": dict(type="str"),
    "jurisdiction": dict(type="str"),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=R2CustomDomain)


if __name__ == "__main__":
    main()
