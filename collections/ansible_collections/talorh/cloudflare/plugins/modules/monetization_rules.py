#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: monetization_rules
short_description: Manage Cloudflare AI crawler payment rules
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Sets what AI crawlers pay to use your content.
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
      - Every payment rule. A rule that isn't in the list is removed.
      - Required when the object doesn't exist yet.
    type: list
    elements: dict
    suboptions:
      address:
        description:
          - 0x-prefixed 20-byte hexadecimal Ethereum address. Mixed-case addresses must carry a valid EIP-55
            checksum; all-lowercase or all-uppercase addresses are also accepted. The address must pass wallet
            screening whenever its rule is deployed or patched.
        type: str
        required: true
      description:
        description:
          - The description.
        type: str
      enabled:
        description:
          - The enabled.
          - Cloudflare uses V(true) if you never set it.
        type: bool
      expression:
        description:
          - Wirefilter expression identifying the requests that require payment. Forwarded verbatim to the
            Rulesets API, which validates its syntax.
        type: str
        required: true
      id:
        description:
          - Optional on input. Include the ID of an existing payment rule to update it in place, preserving
            its stable identity across the full-ruleset replacement; omit it to create a new rule. An ID that
            does not match an existing payment rule in the zone is rejected. Rules omitted from the request
            are deleted.
        type: str
      price:
        description:
          - 'For V(scheme: exact) or V(scheme: upto): Price in the smallest indivisible unit of the configured
            payment token, encoded as a decimal string. Must be a canonical decimal integer in [1000,
            100000000]: no leading zeros, and a bare JSON number is rejected. The price is required for the
            fixed-price schemes ("exact" and "upto") and must be at least 1000, the smallest amount the
            payment facilitator can settle ($0.001 for a 6-decimal token such as USDC), and at most 100000000
            ($100 for a 6-decimal token). When the scheme is "origin_controlled" the origin server sets
            pricing dynamically and the rule carries no price: the field must be omitted — any provided value,
            including "0", is rejected because it would not be enforced. Responses always encode this as a
            string and omit it for "origin_controlled" rules; the pattern matches exactly the set of values
            the server accepts.'
        type: str
      scheme:
        description:
          - 'For V(scheme: exact) or V(scheme: upto): X402 payment scheme. "exact" requires the specified
            payment amount; "upto" permits a payment up to the specified amount. Both fixed-price schemes
            require the price field.'
          - 'For V(scheme: origin_controlled): X402 payment scheme. "origin_controlled" lets the origin server
            set pricing dynamically; the rule carries no price and the price field must be omitted.'
        type: str
        choices:
          - exact
          - upto
          - origin_controlled
        required: true
  update_secrets:
    description:
      - When to send values that Cloudflare doesn't show again, such as passwords and keys.
      - With V(on_create) they are sent when the object is created, and may be sent along with other changes.
      - With V(always) they are sent on every run, which always reports a change.
    type: str
    choices:
      - on_create
      - always
    default: on_create
  state:
    description:
      - Whether the list of payment rules should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Zone Settings Write) permission.
seealso:
  - name: Cloudflare documentation for AI crawler payment rules
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/ai-crawl-control/features/pay-per-crawl/what-is-pay-per-crawl/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Charge crawlers for articles
  talorh.cloudflare.monetization_rules:
    zone_id: example.com
    rules:
      - description: Articles
        expression: starts_with(http.request.uri.path, "/articles/")
        scheme: exact
        price: '0.01'
        address: '0x0000000000000000000000000000000000000000'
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
        - Every payment rule. A rule that isn't in the list is removed.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        address:
          description:
            - 0x-prefixed 20-byte hexadecimal Ethereum address. Mixed-case addresses must carry a valid EIP-55
              checksum; all-lowercase or all-uppercase addresses are also accepted. The address must pass
              wallet screening whenever its rule is deployed or patched.
          returned: when Cloudflare returns it
          type: str
        description:
          description:
            - The description.
          returned: when Cloudflare returns it
          type: str
        enabled:
          description:
            - The enabled.
          returned: when Cloudflare returns it
          type: bool
        expression:
          description:
            - Wirefilter expression identifying the requests that require payment. Forwarded verbatim to the
              Rulesets API, which validates its syntax.
          returned: when Cloudflare returns it
          type: str
        id:
          description:
            - Optional on input. Include the ID of an existing payment rule to update it in place, preserving
              its stable identity across the full-ruleset replacement; omit it to create a new rule. An ID
              that does not match an existing payment rule in the zone is rejected. Rules omitted from the
              request are deleted.
          returned: when Cloudflare returns it
          type: str
        price:
          description:
            - 'For V(scheme: exact) or V(scheme: upto): Price in the smallest indivisible unit of the
              configured payment token, encoded as a decimal string. Must be a canonical decimal integer in
              [1000, 100000000]: no leading zeros, and a bare JSON number is rejected. The price is required
              for the fixed-price schemes ("exact" and "upto") and must be at least 1000, the smallest amount
              the payment facilitator can settle ($0.001 for a 6-decimal token such as USDC), and at most
              100000000 ($100 for a 6-decimal token). When the scheme is "origin_controlled" the origin server
              sets pricing dynamically and the rule carries no price: the field must be omitted — any provided
              value, including "0", is rejected because it would not be enforced. Responses always encode this
              as a string and omit it for "origin_controlled" rules; the pattern matches exactly the set of
              values the server accepts.'
          returned: when Cloudflare returns it
          type: str
        scheme:
          description:
            - 'For V(scheme: exact) or V(scheme: upto): X402 payment scheme. "exact" requires the specified
              payment amount; "upto" permits a payment up to the specified amount. Both fixed-price schemes
              require the price field.'
            - 'For V(scheme: origin_controlled): X402 payment scheme. "origin_controlled" lets the origin
              server set pricing dynamically; the rule carries no price and the price field must be omitted.'
          returned: when Cloudflare returns it
          type: str
    zone_id:
      description:
        - The unique ID of the zone.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "monetization_rules",
    "fields": {
        "rules": {
            "fields": {
                "address": {},
                "description": {},
                "enabled": {"default": True},
                "expression": {},
                "id": {"hidden": True},
                "price": {},
                "scheme": {"nocase": True},
            }
        }
    },
    "create": ["PUT", "/zones/{zone_id}/monetization/rules"],
    "read": ["GET", "/zones/{zone_id}/monetization/rules"],
    "update": ["PUT", "/zones/{zone_id}/monetization/rules"],
    "delete": ["DELETE", "/zones/{zone_id}/monetization/rules"],
    "required": ["rules"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "rules": dict(
        type="list",
        elements="dict",
        options={
            "address": dict(type="str", required=True),
            "description": dict(type="str"),
            "enabled": dict(type="bool"),
            "expression": dict(type="str", required=True),
            "id": dict(type="str"),
            "price": dict(type="str"),
            "scheme": dict(type="str", choices=["exact", "upto", "origin_controlled"], required=True),
        },
    ),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
