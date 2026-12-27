#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: r2_managed_domain
short_description: Configure Cloudflare the public r2.dev address of a bucket
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Turns a bucket's public `r2.dev` address on or off.
  - The address is limited and only meant for testing.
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
  enabled:
    description:
      - Whether anybody can read the bucket at its public address.
      - Required.
    type: bool
  jurisdiction:
    description:
      - The jurisdiction the bucket is in.
    type: str
notes:
  - The API token needs the C(Workers R2 Storage Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for the public r2.dev address of a bucket
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/r2/buckets/public-buckets/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Make sure the bucket has no public address
  talorh.cloudflare.r2_managed_domain:
    account_id: Example Bank
    bucket_name: example-logs
    enabled: false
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
        - Cloudflare account ID that owns the R2 resource.
      returned: when Cloudflare returns it
      type: str
    bucket_id:
      description:
        - Bucket ID.
      returned: when Cloudflare returns it
      type: str
    domain:
      description:
        - Domain name of the bucket's r2.dev domain.
      returned: when Cloudflare returns it
      type: str
    enabled:
      description:
        - Whether anybody can read the bucket at its public address.
      returned: when Cloudflare returns it
      type: bool
    jurisdiction:
      description:
        - The jurisdiction the bucket is in.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "r2_managed_domain",
    "fields": {"enabled": {}, "jurisdiction": {}},
    "create": ["PUT", "/accounts/{account_id}/r2/buckets/{bucket_name}/domains/managed"],
    "read": ["GET", "/accounts/{account_id}/r2/buckets/{bucket_name}/domains/managed"],
    "update": ["PUT", "/accounts/{account_id}/r2/buckets/{bucket_name}/domains/managed"],
    "required": ["enabled"],
    "option_headers": {"jurisdiction": "cf-r2-jurisdiction"},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "bucket_name": dict(type="str", required=True),
    "enabled": dict(type="bool"),
    "jurisdiction": dict(type="str"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
