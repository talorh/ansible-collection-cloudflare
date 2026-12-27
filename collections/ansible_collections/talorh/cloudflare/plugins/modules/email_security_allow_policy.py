#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: email_security_allow_policy
short_description: Manage Cloudflare Email security allow policies
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Lets messages from a trusted address, domain or IP range through some or all of the checks.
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
      - The ID of an existing allow policy.
      - You only need it to change O(pattern), or when more than one object matches O(match_on).
    type: str
  comments:
    description:
      - The comments.
    type: str
  expires_at:
    description:
      - Timestamp at which the policy expires. After this time, Email Security ignores the policy. The value
        must lie in the future. Send V(null) to clear the expiration.
    type: str
  is_acceptable_sender:
    description:
      - Exempts messages from this sender from Spam, Spoof and Bulk dispositions only; Malicious and
        Suspicious dispositions still apply.
      - Required when the object doesn't exist yet.
    type: bool
  is_exempt_recipient:
    description:
      - Bypasses all detections for messages to this recipient.
      - Required when the object doesn't exist yet.
    type: bool
  is_regex:
    description:
      - The is regex.
      - Required when the object doesn't exist yet.
    type: bool
  is_trusted_sender:
    description:
      - Bypasses all detections and link following for messages from this sender.
      - Required when the object doesn't exist yet.
    type: bool
  pattern:
    description:
      - The address, domain, IP range or regular expression to match.
      - Required when the object doesn't exist yet.
    type: str
  pattern_type:
    description:
      - Type of pattern matching.
      - 'EMAIL: matches a full email address (e.g. V(user@example.com)).'
      - 'DOMAIN: matches a domain name (e.g. V(example.com)).'
      - 'IP: matches a plain IPv4 or IPv6 address (e.g. V(1.2.3.4) or V(2606:4700:4700::1111)) or CIDR block
        (e.g. V(1.2.3.0/24) or V(2606:4700:4700::/48)). The API rejects private or unique-local, loopback,
        link-local, unspecified, and IPv4 broadcast addresses, including their IPv4-mapped IPv6 equivalents.'
      - 'UNKNOWN: deprecated; you cannot use this when creating or updating policies, but it may appear on
        existing entries.'
      - Required when the object doesn't exist yet.
    type: str
    choices:
      - EMAIL
      - DOMAIN
      - IP
      - UNKNOWN
  verify_sender:
    description:
      - Enforce DMARC, SPF or DKIM authentication. When on, Email Security only honors policies that pass
        authentication.
      - Required when the object doesn't exist yet.
    type: bool
  match_on:
    description:
      - The options that identify an existing allow policy when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - comments
      - expires_at
      - pattern
      - pattern_type
    default:
      - pattern
  state:
    description:
      - Whether the allow policy should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - 'The API token needs the C(Cloud Email Security: Write) permission.'
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for Email security allow policies
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/email-security/settings/detection-settings/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Accept messages from the payroll provider
  talorh.cloudflare.email_security_allow_policy:
    account_id: Example Bank
    pattern: payroll.example.org
    pattern_type: DOMAIN
    is_regex: false
    is_acceptable_sender: true
    is_exempt_recipient: false
    is_trusted_sender: false
    verify_sender: true
    comments: Approved by the security team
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
        - Identifier.
      returned: when Cloudflare returns it
      type: str
    comments:
      description:
        - The comments.
      returned: when Cloudflare returns it
      type: str
      sample: Trust all messages send from test@example.com
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
    expires_at:
      description:
        - Timestamp at which the policy expires. After this time, Email Security ignores the policy. The value
          must lie in the future. Send V(null) to clear the expiration.
      returned: when Cloudflare returns it
      type: str
      sample: '2027-01-01T00:00:00Z'
    id:
      description:
        - Allow policy identifier.
      returned: when Cloudflare returns it
      type: str
    is_acceptable_sender:
      description:
        - Exempts messages from this sender from Spam, Spoof and Bulk dispositions only; Malicious and
          Suspicious dispositions still apply.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    is_exempt_recipient:
      description:
        - Bypasses all detections for messages to this recipient.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    is_regex:
      description:
        - The is regex.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    is_trusted_sender:
      description:
        - Bypasses all detections and link following for messages from this sender.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    last_modified:
      description:
        - 'Deprecated, use V(modified_at) instead. End of life: November 1, 2026.'
      returned: when Cloudflare returns it
      type: str
    modified_at:
      description:
        - The modified at.
      returned: when Cloudflare returns it
      type: str
    pattern:
      description:
        - The address, domain, IP range or regular expression to match.
      returned: when Cloudflare returns it
      type: str
      sample: test@example.com
    pattern_type:
      description:
        - Type of pattern matching.
        - 'EMAIL: matches a full email address (e.g. V(user@example.com)).'
      returned: when Cloudflare returns it
      type: str
      sample: EMAIL
    verify_sender:
      description:
        - Enforce DMARC, SPF or DKIM authentication. When on, Email Security only honors policies that pass
          authentication.
      returned: when Cloudflare returns it
      type: bool
      sample: true
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "email_security_allow_policy",
    "fields": {
        "comments": {},
        "expires_at": {},
        "is_acceptable_sender": {},
        "is_exempt_recipient": {},
        "is_regex": {},
        "is_trusted_sender": {},
        "pattern": {"nocase": True},
        "pattern_type": {"nocase": True},
        "verify_sender": {},
    },
    "create": ["POST", "/accounts/{account_id}/email-security/settings/allow_policies"],
    "read": ["GET", "/accounts/{account_id}/email-security/settings/allow_policies/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/email-security/settings/allow_policies/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/email-security/settings/allow_policies/{id}"],
    "list": "/accounts/{account_id}/email-security/settings/allow_policies",
    "match": ["pattern"],
    "required": [
        "is_acceptable_sender",
        "is_exempt_recipient",
        "is_regex",
        "is_trusted_sender",
        "pattern",
        "pattern_type",
        "verify_sender",
    ],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "comments": dict(type="str"),
    "expires_at": dict(type="str"),
    "is_acceptable_sender": dict(type="bool"),
    "is_exempt_recipient": dict(type="bool"),
    "is_regex": dict(type="bool"),
    "is_trusted_sender": dict(type="bool"),
    "pattern": dict(type="str"),
    "pattern_type": dict(type="str", choices=["EMAIL", "DOMAIN", "IP", "UNKNOWN"]),
    "verify_sender": dict(type="bool"),
    "match_on": dict(
        type="list", elements="str", choices=["comments", "expires_at", "pattern", "pattern_type"], default=["pattern"]
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
