#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_dlp_predefined_profile
short_description: Configure Cloudflare predefined DLP profiles
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Chooses which detections are on in a DLP profile that Cloudflare provides, such as the one for financial
    information.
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
  profile_id:
    description:
      - The ID of the profile. You can use O(name) instead.
    type: str
  ai_context_enabled:
    description:
      - The AI context enabled.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  allowed_match_count:
    description:
      - How many matches to allow before the profile counts as matched. With V(0), one match is enough.
      - Between 0 and 1000.
    type: int
  confidence_threshold:
    description:
      - How sure Cloudflare has to be. A higher value finds less, with fewer mistakes.
      - Cloudflare uses V(low) if you never set it.
    type: str
    choices:
      - low
      - medium
      - high
      - very_high
  enabled_entries:
    description:
      - The names or IDs of the detections that are on. Every other detection in the profile is off.
    type: list
    elements: str
  ocr_enabled:
    description:
      - Whether to look for text in images.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  name:
    description:
      - The name of the profile, such as V(Financial Information).
    type: str
notes:
  - The API token needs the C(Zero Trust Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for predefined DLP profiles
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/data-loss-prevention/dlp-profiles/predefined-profiles/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Look for card numbers in the financial profile
  talorh.cloudflare.zero_trust_dlp_predefined_profile:
    account_id: Example Bank
    name: Financial Information
    enabled_entries:
      - Visa Card Number
      - Mastercard Card Number
    confidence_threshold: high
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
    ai_context_enabled:
      description:
        - The AI context enabled.
      returned: when Cloudflare returns it
      type: bool
    allowed_match_count:
      description:
        - How many matches to allow before the profile counts as matched. With V(0), one match is enough.
      returned: when Cloudflare returns it
      type: int
    confidence_threshold:
      description:
        - How sure Cloudflare has to be. A higher value finds less, with fewer mistakes.
      returned: when Cloudflare returns it
      type: str
    enabled_entries:
      description:
        - The names or IDs of the detections that are on. Every other detection in the profile is off.
      returned: when Cloudflare returns it
      type: list
      elements: str
    name:
      description:
        - The name of the profile, such as V(Financial Information).
      returned: when Cloudflare returns it
      type: str
    ocr_enabled:
      description:
        - Whether to look for text in images.
      returned: when Cloudflare returns it
      type: bool
    open_access:
      description:
        - Whether this profile can be accessed by anyone.
      returned: when Cloudflare returns it
      type: bool
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.data_protection import PredefinedProfile
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "zero_trust_dlp_predefined_profile",
    "fields": {
        "ai_context_enabled": {},
        "allowed_match_count": {},
        "confidence_threshold": {},
        "enabled_entries": {"unordered": True},
        "ocr_enabled": {},
    },
    "create": ["PUT", "/accounts/{account_id}/dlp/profiles/predefined/{profile_id}/config"],
    "read": ["GET", "/accounts/{account_id}/dlp/profiles/predefined/{profile_id}/config"],
    "update": ["PUT", "/accounts/{account_id}/dlp/profiles/predefined/{profile_id}/config"],
    "list": "/accounts/{account_id}/dlp/profiles",
    "defaults": {
        "ai_context_enabled": False,
        "allowed_match_count": 0,
        "confidence_threshold": "low",
        "ocr_enabled": False,
    },
    "list_query": {"all": True},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "profile_id": dict(type="str"),
    "ai_context_enabled": dict(type="bool"),
    "allowed_match_count": dict(type="int"),
    "confidence_threshold": dict(type="str", choices=["low", "medium", "high", "very_high"]),
    "enabled_entries": dict(type="list", elements="str"),
    "ocr_enabled": dict(type="bool"),
    "name": dict(type="str"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=PredefinedProfile)


if __name__ == "__main__":
    main()
