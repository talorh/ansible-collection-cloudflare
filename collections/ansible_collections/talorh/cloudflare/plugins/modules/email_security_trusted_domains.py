#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: email_security_trusted_domains
short_description: Manage Cloudflare Email security trusted domains
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Stops Email security from treating a domain as suspicious because it is new or looks like yours.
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
      - The ID of an existing trusted domain.
      - You only need it to change O(pattern), or when more than one object matches O(match_on).
    type: str
  comments:
    description:
      - The comments.
    type: str
  is_recent:
    description:
      - Select to prevent recently registered domains from triggering a Suspicious or Malicious disposition.
      - Required when the object doesn't exist yet.
    type: bool
  is_regex:
    description:
      - Whether O(pattern) is a regular expression instead of a literal domain.
      - Required when the object doesn't exist yet.
    type: bool
  is_similarity:
    description:
      - Select for partner or other approved domains that have similar spelling to your connected domains.
        Prevents listed domains from triggering a Spoof disposition.
      - Required when the object doesn't exist yet.
    type: bool
  pattern:
    description:
      - The domain or regular expression to match.
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing trusted domain when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - comments
      - pattern
    default:
      - pattern
  state:
    description:
      - Whether the trusted domain should exist.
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
  - name: Cloudflare documentation for Email security trusted domains
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/email-security/settings/detection-settings/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Trust our new brand
  talorh.cloudflare.email_security_trusted_domains:
    account_id: Example Bank
    pattern: example-payments.com
    is_recent: true
    is_regex: false
    is_similarity: true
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
      sample: Trusted partner domain
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - Trusted domain identifier.
      returned: when Cloudflare returns it
      type: str
    is_recent:
      description:
        - Select to prevent recently registered domains from triggering a Suspicious or Malicious disposition.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    is_regex:
      description:
        - Whether V(pattern) is a regular expression instead of a literal domain.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    is_similarity:
      description:
        - Select for partner or other approved domains that have similar spelling to your connected domains.
          Prevents listed domains from triggering a Spoof disposition.
      returned: when Cloudflare returns it
      type: bool
      sample: false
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
        - The domain or regular expression to match.
      returned: when Cloudflare returns it
      type: str
      sample: example.com
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "email_security_trusted_domains",
    "fields": {"comments": {}, "is_recent": {}, "is_regex": {}, "is_similarity": {}, "pattern": {"nocase": True}},
    "create": ["POST", "/accounts/{account_id}/email-security/settings/trusted_domains"],
    "read": ["GET", "/accounts/{account_id}/email-security/settings/trusted_domains/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/email-security/settings/trusted_domains/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/email-security/settings/trusted_domains/{id}"],
    "list": "/accounts/{account_id}/email-security/settings/trusted_domains",
    "match": ["pattern"],
    "required": ["is_recent", "is_regex", "is_similarity", "pattern"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "comments": dict(type="str"),
    "is_recent": dict(type="bool"),
    "is_regex": dict(type="bool"),
    "is_similarity": dict(type="bool"),
    "pattern": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["comments", "pattern"], default=["pattern"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
