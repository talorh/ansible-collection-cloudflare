#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: api_shield_operation
short_description: Manage Cloudflare API Shield endpoints
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Adds the endpoints of your API to API Shield, so it can protect and measure them.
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
      - The ID of an existing API endpoint.
      - You only need it to change O(method) and O(host) and O(endpoint), or when more than one object matches
        O(match_on).
    type: str
  endpoint:
    description:
      - The path. Put variables in braces, such as V(/accounts/{account_number}/balance).
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  host:
    description:
      - The hostname of the API.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  method:
    description:
      - The HTTP method.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - GET
      - POST
      - HEAD
      - OPTIONS
      - PUT
      - DELETE
      - CONNECT
      - PATCH
      - TRACE
  match_on:
    description:
      - The options that identify an existing API endpoint when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - endpoint
      - host
      - method
    default:
      - method
      - host
      - endpoint
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
  state:
    description:
      - Whether the API endpoint should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs at least one of these permissions, depending on what you manage - C(Account API
    Gateway), C(Account API Gateway Read), C(Domain API Gateway), C(Domain API Gateway Read).
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for API Shield endpoints
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/api-shield/management-and-monitoring/endpoint-management/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Add the account balance endpoint
  talorh.cloudflare.api_shield_operation:
    zone_id: example.com
    method: GET
    host: api.example.com
    endpoint: /accounts/{var1}/balance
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
    endpoint:
      description:
        - The path. Put variables in braces, such as V(/accounts/{account_number}/balance).
      returned: when Cloudflare returns it
      type: str
      sample: /api/v1/users/{var1}
    features:
      description:
        - The features.
      returned: when Cloudflare returns it
      type: dict
      contains:
        api_routing:
          description:
            - API Routing settings on endpoint.
          returned: when Cloudflare returns it
          type: dict
          contains:
            last_updated:
              description:
                - The last updated.
              returned: when Cloudflare returns it
              type: str
            route:
              description:
                - Target route.
              returned: when Cloudflare returns it
              type: str
        confidence_intervals:
          description:
            - The confidence intervals.
          returned: when Cloudflare returns it
          type: dict
          contains:
            last_updated:
              description:
                - The last updated.
              returned: when Cloudflare returns it
              type: str
            suggested_threshold:
              description:
                - The suggested threshold.
              returned: when Cloudflare returns it
              type: dict
              contains:
                confidence_intervals:
                  description:
                    - The confidence intervals.
                  returned: when Cloudflare returns it
                  type: dict
                  contains:
                    p90:
                      description:
                        - Upper and lower bound for percentile estimate.
                      returned: when Cloudflare returns it
                      type: dict
                      contains:
                        lower:
                          description:
                            - Lower bound for percentile estimate.
                          returned: when Cloudflare returns it
                          type: float
                        upper:
                          description:
                            - Upper bound for percentile estimate.
                          returned: when Cloudflare returns it
                          type: float
                    p95:
                      description:
                        - Upper and lower bound for percentile estimate.
                      returned: when Cloudflare returns it
                      type: dict
                      contains:
                        lower:
                          description:
                            - Lower bound for percentile estimate.
                          returned: when Cloudflare returns it
                          type: float
                        upper:
                          description:
                            - Upper bound for percentile estimate.
                          returned: when Cloudflare returns it
                          type: float
                    p99:
                      description:
                        - Upper and lower bound for percentile estimate.
                      returned: when Cloudflare returns it
                      type: dict
                      contains:
                        lower:
                          description:
                            - Lower bound for percentile estimate.
                          returned: when Cloudflare returns it
                          type: float
                        upper:
                          description:
                            - Upper bound for percentile estimate.
                          returned: when Cloudflare returns it
                          type: float
                mean:
                  description:
                    - Suggested threshold.
                  returned: when Cloudflare returns it
                  type: float
        parameter_schemas:
          description:
            - The parameter schemas.
          returned: when Cloudflare returns it
          type: dict
          contains:
            last_updated:
              description:
                - The last updated.
              returned: when Cloudflare returns it
              type: str
            parameter_schemas:
              description:
                - An operation schema object containing a response.
              returned: when Cloudflare returns it
              type: dict
              contains:
                parameters:
                  description:
                    - An array containing the learned parameter schemas.
                  returned: when Cloudflare returns it
                  type: list
                  elements: raw
                responses:
                  description:
                    - An empty response object. This field is required to yield a valid operation schema.
                  returned: when Cloudflare returns it
                  type: str
        schema_info:
          description:
            - The schema info.
          returned: when Cloudflare returns it
          type: dict
          contains:
            active_schema:
              description:
                - Schema active on endpoint.
              returned: when Cloudflare returns it
              type: dict
              contains:
                created_at:
                  description:
                    - The created at.
                  returned: when Cloudflare returns it
                  type: str
                id:
                  description:
                    - UUID.
                  returned: when Cloudflare returns it
                  type: str
                name:
                  description:
                    - Schema file name.
                  returned: when Cloudflare returns it
                  type: str
            mitigation_action:
              description:
                - Action taken on requests failing validation.
              returned: when Cloudflare returns it
              type: str
        thresholds:
          description:
            - The thresholds.
          returned: when Cloudflare returns it
          type: dict
          contains:
            auth_id_tokens:
              description:
                - The total number of auth-ids seen across this calculation.
              returned: when Cloudflare returns it
              type: int
            data_points:
              description:
                - The number of data points used for the threshold suggestion calculation.
              returned: when Cloudflare returns it
              type: int
            last_updated:
              description:
                - The last updated.
              returned: when Cloudflare returns it
              type: str
            p50:
              description:
                - The p50 quantile of requests (in period_seconds).
              returned: when Cloudflare returns it
              type: int
            p90:
              description:
                - The p90 quantile of requests (in period_seconds).
              returned: when Cloudflare returns it
              type: int
            p99:
              description:
                - The p99 quantile of requests (in period_seconds).
              returned: when Cloudflare returns it
              type: int
            period_seconds:
              description:
                - The period over which this threshold is suggested.
              returned: when Cloudflare returns it
              type: int
            requests:
              description:
                - The estimated number of requests covered by these calculations.
              returned: when Cloudflare returns it
              type: int
            suggested_threshold:
              description:
                - The suggested threshold in requests done by the same auth_id or period_seconds.
              returned: when Cloudflare returns it
              type: int
    host:
      description:
        - The hostname of the API.
      returned: when Cloudflare returns it
      type: str
      sample: www.example.com
    last_updated:
      description:
        - The last updated.
      returned: when Cloudflare returns it
      type: str
    method:
      description:
        - The HTTP method.
      returned: when Cloudflare returns it
      type: str
      sample: GET
    operation_id:
      description:
        - UUID.
      returned: when Cloudflare returns it
      type: str
    schemas:
      description:
        - OpenAPI JSON schemas for an operation, including both user-uploaded and Cloudflare-learned schemas.
      returned: when Cloudflare returns it
      type: dict
      contains:
        learned:
          description:
            - An OpenAPI operation object fragment containing schema information for an operation. May include
              parameter definitions, request body specifications, and a component schema extension.
          returned: when Cloudflare returns it
          type: dict
          contains:
            parameters:
              description:
                - OpenAPI parameter objects describing path, query, header, or cookie parameters.
              returned: when Cloudflare returns it
              type: list
              elements: dict
            request_body:
              description:
                - OpenAPI request body object describing the expected request payload.
              returned: when Cloudflare returns it
              type: dict
        uploaded:
          description:
            - An OpenAPI operation object fragment containing schema information for an operation. May include
              parameter definitions, request body specifications, and a component schema extension.
          returned: when Cloudflare returns it
          type: dict
          contains:
            parameters:
              description:
                - OpenAPI parameter objects describing path, query, header, or cookie parameters.
              returned: when Cloudflare returns it
              type: list
              elements: dict
            request_body:
              description:
                - OpenAPI request body object describing the expected request payload.
              returned: when Cloudflare returns it
              type: dict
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

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "api_shield_operation",
    "fields": {"endpoint": {}, "host": {"nocase": True}, "method": {"nocase": True}},
    "create": ["POST", "/zones/{zone_id}/api_gateway/operations/item"],
    "read": ["GET", "/zones/{zone_id}/api_gateway/operations/{id}"],
    "delete": ["DELETE", "/zones/{zone_id}/api_gateway/operations/{id}"],
    "list": "/zones/{zone_id}/api_gateway/operations",
    "id": "operation_id",
    "match": ["method", "host", "endpoint"],
    "required": ["endpoint", "host", "method"],
    "immutable": ["endpoint", "host", "method"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "id": dict(type="str"),
    "endpoint": dict(type="str"),
    "host": dict(type="str"),
    "method": dict(
        type="str", choices=["GET", "POST", "HEAD", "OPTIONS", "PUT", "DELETE", "CONNECT", "PATCH", "TRACE"]
    ),
    "match_on": dict(
        type="list", elements="str", choices=["endpoint", "host", "method"], default=["method", "host", "endpoint"]
    ),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
