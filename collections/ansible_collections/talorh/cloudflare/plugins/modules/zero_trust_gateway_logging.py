#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_gateway_logging
short_description: Configure Cloudflare Gateway logging settings
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Chooses which Gateway activity Cloudflare keeps in its logs.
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
  redact_pii:
    description:
      - Whether to leave personal details, such as names and email addresses, out of the logs.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  settings_by_rule_type:
    description:
      - Configure logging settings for each rule type.
    type: dict
    suboptions:
      dns:
        description:
          - Configure logging settings for DNS firewall.
        type: dict
        suboptions:
          log_all:
            description:
              - Specify whether to log all requests to this service.
              - Cloudflare uses V(false) if you never set it.
            type: bool
          log_blocks:
            description:
              - Specify whether to log only blocking requests to this service.
              - Cloudflare uses V(false) if you never set it.
            type: bool
      http:
        description:
          - Configure logging settings for HTTP/HTTPS firewall.
        type: dict
        suboptions:
          log_all:
            description:
              - Specify whether to log all requests to this service.
              - Cloudflare uses V(false) if you never set it.
            type: bool
          log_blocks:
            description:
              - Specify whether to log only blocking requests to this service.
              - Cloudflare uses V(false) if you never set it.
            type: bool
      l4:
        description:
          - Configure logging settings for Network firewall.
        type: dict
        suboptions:
          log_all:
            description:
              - Specify whether to log all requests to this service.
              - Cloudflare uses V(false) if you never set it.
            type: bool
          log_blocks:
            description:
              - Specify whether to log only blocking requests to this service.
              - Cloudflare uses V(false) if you never set it.
            type: bool
notes:
  - The API token needs the C(Zero Trust Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for Gateway logging settings
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/insights/logs/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Log blocked requests only, without personal details
  talorh.cloudflare.zero_trust_gateway_logging:
    account_id: Example Bank
    redact_pii: true
    settings_by_rule_type:
      dns:
        log_all: false
        log_blocks: true
      http:
        log_all: false
        log_blocks: true
      l4:
        log_all: false
        log_blocks: true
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
        - Specify the Cloudflare account identifier.
      returned: when Cloudflare returns it
      type: str
    redact_pii:
      description:
        - Whether to leave personal details, such as names and email addresses, out of the logs.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    settings_by_rule_type:
      description:
        - Configure logging settings for each rule type.
      returned: when Cloudflare returns it
      type: dict
      contains:
        dns:
          description:
            - Configure logging settings for DNS firewall.
          returned: when Cloudflare returns it
          type: dict
          contains:
            log_all:
              description:
                - Specify whether to log all requests to this service.
              returned: when Cloudflare returns it
              type: bool
            log_blocks:
              description:
                - Specify whether to log only blocking requests to this service.
              returned: when Cloudflare returns it
              type: bool
        http:
          description:
            - Configure logging settings for HTTP/HTTPS firewall.
          returned: when Cloudflare returns it
          type: dict
          contains:
            log_all:
              description:
                - Specify whether to log all requests to this service.
              returned: when Cloudflare returns it
              type: bool
            log_blocks:
              description:
                - Specify whether to log only blocking requests to this service.
              returned: when Cloudflare returns it
              type: bool
        l4:
          description:
            - Configure logging settings for Network firewall.
          returned: when Cloudflare returns it
          type: dict
          contains:
            log_all:
              description:
                - Specify whether to log all requests to this service.
              returned: when Cloudflare returns it
              type: bool
            log_blocks:
              description:
                - Specify whether to log only blocking requests to this service.
              returned: when Cloudflare returns it
              type: bool
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_gateway_logging",
    "fields": {
        "redact_pii": {},
        "settings_by_rule_type": {
            "fields": {
                "dns": {"fields": {"log_all": {}, "log_blocks": {}}},
                "http": {"fields": {"log_all": {}, "log_blocks": {}}},
                "l4": {"fields": {"log_all": {}, "log_blocks": {}}},
            }
        },
    },
    "create": ["PUT", "/accounts/{account_id}/gateway/logging"],
    "read": ["GET", "/accounts/{account_id}/gateway/logging"],
    "update": ["PUT", "/accounts/{account_id}/gateway/logging"],
    "defaults": {"redact_pii": False},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "redact_pii": dict(type="bool"),
    "settings_by_rule_type": dict(
        type="dict",
        options={
            "dns": dict(
                type="dict",
                options={
                    "log_all": dict(type="bool"),
                    "log_blocks": dict(type="bool"),
                },
            ),
            "http": dict(
                type="dict",
                options={
                    "log_all": dict(type="bool"),
                    "log_blocks": dict(type="bool"),
                },
            ),
            "l4": dict(
                type="dict",
                options={
                    "log_all": dict(type="bool"),
                    "log_blocks": dict(type="bool"),
                },
            ),
        },
    ),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
