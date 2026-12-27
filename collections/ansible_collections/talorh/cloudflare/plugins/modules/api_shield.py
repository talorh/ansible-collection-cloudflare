#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: api_shield
short_description: Configure Cloudflare API Shield session identifiers
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Tells API Shield which header, cookie or token claim identifies a session, so it can group requests by
    user.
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
  auth_id_characteristics:
    description:
      - What identifies a session.
      - Required.
    type: list
    elements: dict
    suboptions:
      name:
        description:
          - 'For V(type: header) or V(type: cookie): The name of the characteristic field, i.e., the header or
            cookie name.'
          - 'For V(type: jwt): Claim location expressed as "$(token_config_id):$(json_path)", where
            V(token_config_id) is the ID of the token configuration used in validating the JWT, and
            V(json_path) is a RFC 9535 JSONPath (https://goessner.net/articles/JsonPath/,
            U(https://www.rfc-editor.org/rfc/rfc9535.html)). The JSONPath expression may be in dot or bracket
            notation, may only specify literal keys or array indexes, and must return a singleton value, which
            will be interpreted as a string.'
        type: str
        required: true
      type:
        description:
          - The type of characteristic.
        type: str
        choices:
          - header
          - cookie
          - jwt
        required: true
notes:
  - The API token needs at least one of these permissions, depending on what you manage - C(Account API
    Gateway), C(Account API Gateway Read), C(Domain API Gateway), C(Domain API Gateway Read).
  - Available on these zone plans - Enterprise.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for API Shield session identifiers
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/api-shield/management-and-monitoring/session-identifiers/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Identify sessions by the Authorization header
  talorh.cloudflare.api_shield:
    zone_id: example.com
    auth_id_characteristics:
      - type: header
        name: authorization
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - The settings after the module ran.
  returned: success
  type: dict
  contains:
    auth_id_characteristics:
      description:
        - What identifies a session.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        name:
          description:
            - 'For V(type: header) or V(type: cookie): The name of the characteristic field, i.e., the header
              or cookie name.'
            - 'For V(type: jwt): Claim location expressed as "$(token_config_id):$(json_path)", where
              V(token_config_id) is the ID of the token configuration used in validating the JWT, and
              V(json_path) is a RFC 9535 JSONPath (https://goessner.net/articles/JsonPath/,
              U(https://www.rfc-editor.org/rfc/rfc9535.html)). The JSONPath expression may be in dot or
              bracket notation, may only specify literal keys or array indexes, and must return a singleton
              value, which will be interpreted as a string.'
          returned: when Cloudflare returns it
          type: str
        type:
          description:
            - The type of characteristic.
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
    "name": "api_shield",
    "fields": {"auth_id_characteristics": {"unordered": True, "fields": {"name": {}, "type": {"nocase": True}}}},
    "create": ["PUT", "/zones/{zone_id}/api_gateway/configuration"],
    "read": ["GET", "/zones/{zone_id}/api_gateway/configuration"],
    "update": ["PUT", "/zones/{zone_id}/api_gateway/configuration"],
    "required": ["auth_id_characteristics"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "auth_id_characteristics": dict(
        type="list",
        elements="dict",
        options={
            "name": dict(type="str", required=True),
            "type": dict(type="str", choices=["header", "cookie", "jwt"], required=True),
        },
    ),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
