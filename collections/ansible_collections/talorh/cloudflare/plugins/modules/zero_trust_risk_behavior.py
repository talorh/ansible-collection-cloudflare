#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_risk_behavior
short_description: Configure Cloudflare risk behaviours
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Chooses which behaviours raise a user's risk score, such as signing in from two countries at once.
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
  behaviors:
    description:
      - The behaviours to change, with the name Cloudflare gives each one, such as V(imp_travel) or
        V(high_dlp). The others stay as they are.
      - Each key is a name you choose. Each value is a dictionary with these keys.
      - C(enabled) - Whether the behavior counts toward the risk score.
      - C(points) - Risk score points of the behavior. A null value is the same as an omitted value.
      - C(risk_level) - Risk level of a behavior or an event.
      - Required.
    type: dict
notes:
  - The API token needs the C(Zero Trust Write) permission.
  - Available on these zone plans - Enterprise.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for risk behaviours
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/team-and-resources/users/risk-score/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Treat impossible travel as a high risk
  talorh.cloudflare.zero_trust_risk_behavior:
    account_id: Example Bank
    behaviors:
      imp_travel:
        enabled: true
        risk_level: high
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
        - The account ID.
      returned: when Cloudflare returns it
      type: str
    behaviors:
      description:
        - The behaviours to change, with the name Cloudflare gives each one, such as V(imp_travel) or
          V(high_dlp). The others stay as they are.
      returned: when Cloudflare returns it
      type: dict
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.data_protection import RiskBehaviors
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "zero_trust_risk_behavior",
    "fields": {
        "behaviors": {
            "map": True,
            "fields": {"enabled": {}, "points": {"kept": True}, "risk_level": {"nocase": True, "kept": True}},
        }
    },
    "create": ["PUT", "/accounts/{account_id}/zt_risk_scoring/behaviors"],
    "read": ["GET", "/accounts/{account_id}/zt_risk_scoring/behaviors"],
    "update": ["PUT", "/accounts/{account_id}/zt_risk_scoring/behaviors"],
    "required": ["behaviors"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "behaviors": dict(type="dict"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=RiskBehaviors)


if __name__ == "__main__":
    main()
