#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: account_subscription
short_description: Manage Cloudflare account subscriptions
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Adds, changes and cancels paid subscriptions on an account.
  - These changes affect your bill straight away, so check them with C(--check) first.
  - Enterprise subscriptions are set up by your Cloudflare account team instead.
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
  id:
    description:
      - The ID of an existing account subscription.
      - You only need it to change O(rate_plan), or when more than one object matches O(match_on).
    type: str
  frequency:
    description:
      - How often the subscription is renewed automatically.
    type: str
    choices:
      - weekly
      - monthly
      - quarterly
      - yearly
      - not-applicable
  rate_plan:
    description:
      - The plan to subscribe to.
      - Required when the object doesn't exist yet.
    type: dict
    suboptions:
      id:
        description:
          - The ID of the rate plan, such as V(teams_standard).
        type: str
      scope:
        description:
          - Whether the plan applies to an account or a zone.
        type: str
  match_on:
    description:
      - The options that identify an existing account subscription when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - frequency
      - rate_plan
    default:
      - rate_plan
  state:
    description:
      - Whether the account subscription should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Billing Write) permission.
seealso:
  - name: Cloudflare documentation for account subscriptions
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/billing/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Pay for a subscription monthly
  talorh.cloudflare.account_subscription:
    account_id: Example Bank
    rate_plan:
      id: teams_standard
    frequency: monthly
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
        - The Account ID to use for this endpoint. Mutually exclusive with the Zone ID.
      returned: when Cloudflare returns it
      type: str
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
        - How often the subscription is renewed automatically.
      returned: when Cloudflare returns it
      type: str
      sample: monthly
    id:
      description:
        - Subscription identifier tag.
      returned: when Cloudflare returns it
      type: str
      sample: 506e3185e9c882d175a2d0cb0093d9f2
    price:
      description:
        - The price of the subscription that will be billed, in US dollars.
      returned: when Cloudflare returns it
      type: float
      sample: 20
    rate_plan:
      description:
        - The plan to subscribe to.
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
            - The ID of the rate plan, such as V(teams_standard).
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
            - Whether the plan applies to an account or a zone.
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
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "account_subscription",
    "fields": {"frequency": {"nocase": True}, "rate_plan": {"fields": {"id": {}, "scope": {}}}},
    "create": ["POST", "/accounts/{account_id}/subscriptions"],
    "update": ["PUT", "/accounts/{account_id}/subscriptions/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/subscriptions/{id}"],
    "list": "/accounts/{account_id}/subscriptions",
    "match": ["rate_plan"],
    "required": ["rate_plan"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "frequency": dict(type="str", choices=["weekly", "monthly", "quarterly", "yearly", "not-applicable"]),
    "rate_plan": dict(
        type="dict",
        options={
            "id": dict(type="str"),
            "scope": dict(type="str"),
        },
    ),
    "match_on": dict(type="list", elements="str", choices=["frequency", "rate_plan"], default=["rate_plan"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
