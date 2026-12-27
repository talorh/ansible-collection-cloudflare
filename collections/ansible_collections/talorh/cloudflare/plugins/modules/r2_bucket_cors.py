#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: r2_bucket_cors
short_description: Manage Cloudflare R2 CORS policies
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Lets web pages on other domains read from or write to a bucket.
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
  rules:
    description:
      - Every CORS rule. A rule that isn't in the list is removed.
      - Required when the object doesn't exist yet.
    type: list
    elements: dict
    suboptions:
      allowed:
        description:
          - Object specifying allowed origins, methods and headers for this CORS rule.
        type: dict
        required: true
        suboptions:
          headers:
            description:
              - Specifies the value for the Access-Control-Allow-Headers header R2 sets when requesting
                objects in this bucket from a browser. Cross-origin requests that include custom headers (e.g.
                x-user-id) should specify these headers as AllowedHeaders.
            type: list
            elements: str
          methods:
            description:
              - Specifies the value for the Access-Control-Allow-Methods header R2 sets when requesting
                objects in a bucket from a browser.
            type: list
            elements: str
            choices:
              - GET
              - PUT
              - POST
              - DELETE
              - HEAD
            required: true
          origins:
            description:
              - Specifies the value for the Access-Control-Allow-Origin header R2 sets when requesting objects
                in a bucket from a browser.
            type: list
            elements: str
            required: true
      expose_headers:
        description:
          - Specifies the headers that can be exposed back, and accessed by, the JavaScript making the
            cross-origin request. If you need to access headers beyond the safelisted response headers, such
            as Content-Encoding or cf-cache-status, you must specify it here.
        type: list
        elements: str
      id:
        description:
          - A name for the rule.
        type: str
      max_age_seconds:
        description:
          - Specifies the amount of time (in seconds) browsers are allowed to cache CORS preflight responses.
            Browsers may limit this to 2 hours or less, even if the maximum value (86400) is specified.
        type: int
  jurisdiction:
    description:
      - The jurisdiction the bucket is in.
    type: str
  state:
    description:
      - Whether the CORS policy should exist.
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
  - name: Cloudflare documentation for R2 CORS policies
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/r2/buckets/cors/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Let the website read images
  talorh.cloudflare.r2_bucket_cors:
    account_id: Example Bank
    bucket_name: example-images
    rules:
      - id: website
        allowed:
          methods:
            - GET
          origins:
            - https://www.example.com
        max_age_seconds: 3600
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
    rules:
      description:
        - Every CORS rule. A rule that isn't in the list is removed.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        allowed:
          description:
            - Object specifying allowed origins, methods and headers for this CORS rule.
          returned: when Cloudflare returns it
          type: dict
          contains:
            headers:
              description:
                - Specifies the value for the Access-Control-Allow-Headers header R2 sets when requesting
                  objects in this bucket from a browser. Cross-origin requests that include custom headers
                  (e.g. x-user-id) should specify these headers as AllowedHeaders.
              returned: when Cloudflare returns it
              type: list
              elements: str
            methods:
              description:
                - Specifies the value for the Access-Control-Allow-Methods header R2 sets when requesting
                  objects in a bucket from a browser.
              returned: when Cloudflare returns it
              type: list
              elements: str
            origins:
              description:
                - Specifies the value for the Access-Control-Allow-Origin header R2 sets when requesting
                  objects in a bucket from a browser.
              returned: when Cloudflare returns it
              type: list
              elements: str
        expose_headers:
          description:
            - Specifies the headers that can be exposed back, and accessed by, the JavaScript making the
              cross-origin request. If you need to access headers beyond the safelisted response headers, such
              as Content-Encoding or cf-cache-status, you must specify it here.
          returned: when Cloudflare returns it
          type: list
          elements: str
        id:
          description:
            - A name for the rule.
          returned: when Cloudflare returns it
          type: str
        max_age_seconds:
          description:
            - Specifies the amount of time (in seconds) browsers are allowed to cache CORS preflight
              responses. Browsers may limit this to 2 hours or less, even if the maximum value (86400) is
              specified.
          returned: when Cloudflare returns it
          type: int
    jurisdiction:
      description:
        - The jurisdiction the bucket is in.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "r2_bucket_cors",
    "fields": {
        "rules": {
            "fields": {
                "allowed": {
                    "fields": {
                        "headers": {"unordered": True},
                        "methods": {"unordered": True, "nocase": True},
                        "origins": {"unordered": True},
                    }
                },
                "expose_headers": {"wire": "exposeHeaders", "unordered": True},
                "id": {},
                "max_age_seconds": {"wire": "maxAgeSeconds"},
            }
        },
        "jurisdiction": {},
    },
    "create": ["PUT", "/accounts/{account_id}/r2/buckets/{bucket_name}/cors"],
    "read": ["GET", "/accounts/{account_id}/r2/buckets/{bucket_name}/cors"],
    "update": ["PUT", "/accounts/{account_id}/r2/buckets/{bucket_name}/cors"],
    "delete": ["DELETE", "/accounts/{account_id}/r2/buckets/{bucket_name}/cors"],
    "required": ["rules"],
    "option_headers": {"jurisdiction": "cf-r2-jurisdiction"},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "bucket_name": dict(type="str", required=True),
    "rules": dict(
        type="list",
        elements="dict",
        options={
            "allowed": dict(
                type="dict",
                required=True,
                options={
                    "headers": dict(type="list", elements="str"),
                    "methods": dict(
                        type="list", elements="str", choices=["GET", "PUT", "POST", "DELETE", "HEAD"], required=True
                    ),
                    "origins": dict(type="list", elements="str", required=True),
                },
            ),
            "expose_headers": dict(type="list", elements="str"),
            "id": dict(type="str"),
            "max_age_seconds": dict(type="int"),
        },
    ),
    "jurisdiction": dict(type="str"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
