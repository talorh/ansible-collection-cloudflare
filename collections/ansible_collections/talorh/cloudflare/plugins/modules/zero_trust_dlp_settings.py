#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_dlp_settings
short_description: Configure Cloudflare DLP settings
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Changes the DLP settings of the whole account, such as reading text in images and storing what was found.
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
  ai_context_analysis:
    description:
      - Whether to use AI to look at the text around a match and make fewer mistakes.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  ocr:
    description:
      - Whether to look for text in images.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  payload_logging:
    description:
      - How to store the text that was found.
    type: dict
    suboptions:
      masking_level:
        description:
          - How much of the text to hide.
          - Cloudflare uses V(default) if you never set it.
        type: str
        choices:
          - full
          - partial
          - clear
          - default
      public_key:
        description:
          - The public key that Cloudflare encrypts the text with. Only somebody with the private key can read
            it.
        type: str
notes:
  - The API token needs the C(Zero Trust Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for DLP settings
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/data-loss-prevention/dlp-settings/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Store what was found, but hide part of it
  talorh.cloudflare.zero_trust_dlp_settings:
    account_id: Example Bank
    payload_logging:
      public_key: EmpOvSXw8BfbrGCi0fhGiD/3yXk2SiV1Nzg2lru3oj0=
      masking_level: partial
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
    ai_context_analysis:
      description:
        - Whether to use AI to look at the text around a match and make fewer mistakes.
      returned: when Cloudflare returns it
      type: bool
    ocr:
      description:
        - Whether to look for text in images.
      returned: when Cloudflare returns it
      type: bool
    payload_logging:
      description:
        - How to store the text that was found.
      returned: when Cloudflare returns it
      type: dict
      contains:
        masking_level:
          description:
            - How much of the text to hide.
          returned: when Cloudflare returns it
          type: str
        public_key:
          description:
            - The public key that Cloudflare encrypts the text with. Only somebody with the private key can
              read it.
          returned: when Cloudflare returns it
          type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_dlp_settings",
    "fields": {
        "ai_context_analysis": {},
        "ocr": {},
        "payload_logging": {"fields": {"masking_level": {"nocase": True}, "public_key": {}}},
    },
    "create": ["PUT", "/accounts/{account_id}/dlp/settings"],
    "read": ["GET", "/accounts/{account_id}/dlp/settings"],
    "update": ["PUT", "/accounts/{account_id}/dlp/settings"],
    "defaults": {"ai_context_analysis": False, "ocr": False},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "ai_context_analysis": dict(type="bool"),
    "ocr": dict(type="bool"),
    "payload_logging": dict(
        type="dict",
        options={
            "masking_level": dict(type="str", choices=["full", "partial", "clear", "default"]),
            "public_key": dict(type="str", no_log=False),
        },
    ),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
