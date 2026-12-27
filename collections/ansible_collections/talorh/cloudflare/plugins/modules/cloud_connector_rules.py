#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: cloud_connector_rules
short_description: Manage Cloudflare Cloud Connector rules
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Sends requests to object storage, such as an S3 bucket, without an origin server in between.
  - This is the complete list of rules.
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
  rules:
    description:
      - Every Cloud Connector rule, in order. A rule that isn't in the list is removed.
      - Required when the object doesn't exist yet.
    type: list
    elements: dict
    suboptions:
      cloud_connector_rules_provider:
        description:
          - The storage service.
        type: str
        choices:
          - aws_s3
          - cloudflare_r2
          - gcp_storage
          - azure_storage
          - oci_storage
      description:
        description:
          - The description.
        type: str
      enabled:
        description:
          - Whether the rule runs.
        type: bool
      expression:
        description:
          - Which requests go to the bucket, in the Rules language.
        type: str
      parameters:
        description:
          - Settings for the bucket.
        type: dict
        suboptions:
          host:
            description:
              - The hostname of the bucket.
            type: str
  state:
    description:
      - Whether the list of Cloud Connector rules should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Cloud Connector Write) permission.
seealso:
  - name: Cloudflare documentation for Cloud Connector rules
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/rules/cloud-connector/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Serve images from an S3 bucket
  talorh.cloudflare.cloud_connector_rules:
    zone_id: example.com
    rules:
      - description: Images
        enabled: true
        expression: starts_with(http.request.uri.path, "/images/")
        cloud_connector_rules_provider: aws_s3
        parameters:
          host: example-images.s3.ap-southeast-2.amazonaws.com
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
    rules:
      description:
        - Every Cloud Connector rule, in order. A rule that isn't in the list is removed.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        cloud_connector_rules_provider:
          description:
            - The storage service.
          returned: when Cloudflare returns it
          type: str
        description:
          description:
            - The description.
          returned: when Cloudflare returns it
          type: str
        enabled:
          description:
            - Whether the rule runs.
          returned: when Cloudflare returns it
          type: bool
        expression:
          description:
            - Which requests go to the bucket, in the Rules language.
          returned: when Cloudflare returns it
          type: str
        id:
          description:
            - The ID.
          returned: when Cloudflare returns it
          type: str
        parameters:
          description:
            - Settings for the bucket.
          returned: when Cloudflare returns it
          type: dict
          contains:
            host:
              description:
                - The hostname of the bucket.
              returned: when Cloudflare returns it
              type: str
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "cloud_connector_rules",
    "fields": {
        "rules": {
            "fields": {
                "cloud_connector_rules_provider": {"wire": "provider", "nocase": True},
                "description": {},
                "enabled": {},
                "expression": {},
                "parameters": {"fields": {"host": {}}},
            }
        }
    },
    "create": ["PUT", "/zones/{zone_id}/cloud_connector/rules"],
    "read": ["GET", "/zones/{zone_id}/cloud_connector/rules"],
    "update": ["PUT", "/zones/{zone_id}/cloud_connector/rules"],
    "delete": ["PUT", "/zones/{zone_id}/cloud_connector/rules", []],
    "required": ["rules"],
    "gone": {"rules": [[]]},
    "whole": "rules",
    "missing": [10003],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "rules": dict(
        type="list",
        elements="dict",
        options={
            "cloud_connector_rules_provider": dict(
                type="str", choices=["aws_s3", "cloudflare_r2", "gcp_storage", "azure_storage", "oci_storage"]
            ),
            "description": dict(type="str"),
            "enabled": dict(type="bool"),
            "expression": dict(type="str"),
            "parameters": dict(
                type="dict",
                options={
                    "host": dict(type="str"),
                },
            ),
        },
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
