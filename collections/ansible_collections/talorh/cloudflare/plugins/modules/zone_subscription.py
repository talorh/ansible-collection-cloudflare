#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zone_subscription
short_description: Configure Cloudflare zone plans
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Changes the plan of a zone.
  - This affects your bill straight away, so check it with C(--check) first.
  - Enterprise plans are set up by your Cloudflare account team instead.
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
  frequency:
    description:
      - 'How often the subscription is renewed automatically. Note: Some plans may not support frequency
        configuration and will return "not-applicable".'
    type: str
    choices:
      - weekly
      - monthly
      - quarterly
      - yearly
      - not-applicable
  rate_plan:
    description:
      - The plan to put the zone on.
    type: dict
    suboptions:
      id:
        description:
          - The name of the plan.
        type: str
        choices:
          - free
          - lite
          - pro
          - pro_plus
          - business
          - enterprise
          - partners_free
          - partners_pro
          - partners_business
          - partners_enterprise
          - partners_ent
      scope:
        description:
          - What the plan applies to.
        type: str
notes:
  - The API token needs the C(Billing Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for zone plans
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/billing/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Move the zone to the Pro plan
  talorh.cloudflare.zone_subscription:
    zone_id: example.com
    rate_plan:
      id: pro
    frequency: monthly
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - The settings after the module ran.
  returned: success
  type: dict
  contains:
    currency:
      description:
        - The monetary unit in which pricing information is displayed.
      returned: when Cloudflare returns it
      type: str
      sample: USD
    current_period_end:
      description:
        - The end of the current period and also when the next billing is due.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-03-31T12:20:00Z'
    current_period_start:
      description:
        - When the current billing period started. May match initial_period_start if this is the first period.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-05-11T12:20:00Z'
    frequency:
      description:
        - 'How often the subscription is renewed automatically. Note: Some plans may not support frequency
          configuration and will return "not-applicable".'
      returned: when Cloudflare returns it
      type: str
    price:
      description:
        - The price of the subscription that will be billed, in US dollars.
      returned: when Cloudflare returns it
      type: float
      sample: 20
    rate_plan:
      description:
        - The plan to put the zone on.
      returned: when Cloudflare returns it
      type: dict
      contains:
        currency:
          description:
            - The currency applied to the rate plan subscription.
          returned: when Cloudflare returns it
          type: str
        externally_managed:
          description:
            - Whether this rate plan is managed externally from Cloudflare.
          returned: when Cloudflare returns it
          type: bool
        id:
          description:
            - The name of the plan.
          returned: when Cloudflare returns it
          type: str
        is_contract:
          description:
            - Whether a rate plan is enterprise-based (or newly adopted term contract).
          returned: when Cloudflare returns it
          type: bool
        public_name:
          description:
            - The full name of the rate plan.
          returned: when Cloudflare returns it
          type: str
        scope:
          description:
            - What the plan applies to.
          returned: when Cloudflare returns it
          type: str
        sets:
          description:
            - The list of sets this rate plan applies to. Returns array of strings.
          returned: when Cloudflare returns it
          type: list
          elements: str
    state:
      description:
        - The state that the subscription is in.
      returned: when Cloudflare returns it
      type: str
      sample: Paid
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zone_subscription",
    "fields": {"frequency": {"nocase": True}, "rate_plan": {"fields": {"id": {"nocase": True}, "scope": {}}}},
    "create": ["POST", "/zones/{zone_id}/subscription"],
    "read": ["GET", "/zones/{zone_id}/subscription"],
    "update": ["PUT", "/zones/{zone_id}/subscription"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "frequency": dict(type="str", choices=["weekly", "monthly", "quarterly", "yearly", "not-applicable"]),
    "rate_plan": dict(
        type="dict",
        options={
            "id": dict(
                type="str",
                choices=[
                    "free",
                    "lite",
                    "pro",
                    "pro_plus",
                    "business",
                    "enterprise",
                    "partners_free",
                    "partners_pro",
                    "partners_business",
                    "partners_enterprise",
                    "partners_ent",
                ],
            ),
            "scope": dict(type="str"),
        },
    ),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
