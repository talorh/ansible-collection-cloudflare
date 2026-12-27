#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: schema_validation_settings
short_description: Configure Cloudflare API schema validation settings
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Sets what happens to requests that don't match an API schema.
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
  validation_default_mitigation_action:
    description:
      - 'The default mitigation action used Mitigation actions are as follows:'
      - V("log") - log request when request does not conform to schema.
      - V("block") - deny access to the site when request does not conform to schema.
      - V("none") - skip running schema validation.
      - Required.
    type: str
    choices:
      - none
      - log
      - block
  validation_override_mitigation_action:
    description:
      - When set, this overrides both zone level and operation level mitigation actions.
      - V("none") - skip running schema validation entirely for the request.
      - V(null) - clears any existing override.
    type: str
    choices:
      - none
notes:
  - The API token needs at least one of these permissions, depending on what you manage - C(Account API
    Gateway), C(Account API Gateway Read), C(Domain API Gateway), C(Domain API Gateway Read).
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for API schema validation settings
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/api-shield/security/schema-validation/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Log requests that don't match
  talorh.cloudflare.schema_validation_settings:
    zone_id: example.com
    validation_default_mitigation_action: log
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - The settings after the module ran.
  returned: success
  type: dict
  contains:
    validation_default_mitigation_action:
      description:
        - 'The default mitigation action used Mitigation actions are as follows:'
        - V("log") - log request when request does not conform to schema.
      returned: when Cloudflare returns it
      type: str
      sample: block
    validation_override_mitigation_action:
      description:
        - When set, this overrides both zone level and operation level mitigation actions.
        - V("none") - skip running schema validation entirely for the request.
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
    "name": "schema_validation_settings",
    "fields": {
        "validation_default_mitigation_action": {"nocase": True},
        "validation_override_mitigation_action": {"nocase": True},
    },
    "create": ["PUT", "/zones/{zone_id}/schema_validation/settings"],
    "read": ["GET", "/zones/{zone_id}/schema_validation/settings"],
    "update": ["PUT", "/zones/{zone_id}/schema_validation/settings"],
    "required": ["validation_default_mitigation_action"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "validation_default_mitigation_action": dict(type="str", choices=["none", "log", "block"]),
    "validation_override_mitigation_action": dict(type="str", choices=["none"]),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
