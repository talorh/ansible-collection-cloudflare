#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_dlp_integration_entry
short_description: Configure Cloudflare DLP detections from other services
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Turns a detection that comes from another service on or off, such as a Microsoft Purview sensitivity
    label.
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
  entry_id:
    description:
      - The ID of the detection. You can use O(name) instead.
    type: str
  enabled:
    description:
      - Whether the detection is on.
      - Required.
    type: bool
  name:
    description:
      - The name of the detection, such as the name of the label.
    type: str
notes:
  - The API token needs the C(Zero Trust Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for DLP detections from other services
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/data-loss-prevention/dlp-profiles/integration-profiles/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Look for documents with the Confidential label
  talorh.cloudflare.zero_trust_dlp_integration_entry:
    account_id: Example Bank
    name: Confidential
    enabled: true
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
    case_sensitive:
      description:
        - 'For V(type: exact_data): Only applies to custom word lists. Determines if the words should be
          matched in a case-sensitive manner Cannot be set to false if secret is true.'
      returned: when Cloudflare returns it
      type: bool
    confidence:
      description:
        - The confidence.
      returned: when Cloudflare returns it
      type: dict
      contains:
        ai_context_available:
          description:
            - Indicates whether this entry has AI remote service validation.
          returned: when Cloudflare returns it
          type: bool
        available:
          description:
            - Indicates whether this entry has any form of validation that is not an AI remote service.
          returned: when Cloudflare returns it
          type: bool
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
    deprecated:
      description:
        - 'For V(type: predefined): Whether this entry is deprecated for new use. This is computed from the
          static catalog and emitted only when true.'
      returned: when Cloudflare returns it
      type: bool
    description:
      description:
        - 'For V(type: custom_prompt_topic): The optional description of the custom prompt topic entry.'
        - 'For V(type: exact_data): The optional description of the exact data entry.'
      returned: when Cloudflare returns it
      type: str
    enabled:
      description:
        - Whether the detection is on.
      returned: when Cloudflare returns it
      type: bool
    id:
      description:
        - The ID.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name of the detection, such as the name of the label.
      returned: when Cloudflare returns it
      type: str
    pattern:
      description:
        - The pattern.
      returned: when Cloudflare returns it
      type: dict
      contains:
        regex:
          description:
            - The regex.
          returned: when Cloudflare returns it
          type: str
        validation:
          description:
            - The validation.
          returned: when Cloudflare returns it
          type: str
    profiles:
      description:
        - The profiles.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        id:
          description:
            - The ID.
          returned: when Cloudflare returns it
          type: str
        name:
          description:
            - The name.
          returned: when Cloudflare returns it
          type: str
    secret:
      description:
        - The secret.
      returned: when Cloudflare returns it
      type: bool
    type:
      description:
        - The type.
      returned: when Cloudflare returns it
      type: str
    updated_at:
      description:
        - The updated at.
      returned: when Cloudflare returns it
      type: str
    upload_status:
      description:
        - The upload status.
      returned: when Cloudflare returns it
      type: str
    validator_ids:
      description:
        - 'For V(type: custom): Validators this entry references, by id, at most 10. An empty list means the
          entry references none.'
        - Returned by the entry endpoints. Not returned on entries embedded in other responses, such as
          profiles.
      returned: when Cloudflare returns it
      type: list
      elements: str
    variant:
      description:
        - 'For V(type: predefined): A Predefined AI prompt classification topic entry.'
      returned: when Cloudflare returns it
      type: dict
      contains:
        description:
          description:
            - 'For V(type: PromptTopic): A customer-facing explanation of what this predefined AI prompt topic
              represents.'
            - 'For V(type: General): A customer-facing explanation of what this predefined entry represents.'
          returned: when Cloudflare returns it
          type: str
        topic_type:
          description:
            - The topic type.
          returned: when Cloudflare returns it
          type: str
        type:
          description:
            - The type.
          returned: when Cloudflare returns it
          type: str
    word_list:
      description:
        - The word list.
      returned: when Cloudflare returns it
      type: list
      elements: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.data_protection import BuiltIn
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "zero_trust_dlp_integration_entry",
    "fields": {"enabled": {}},
    "create": ["PUT", "/accounts/{account_id}/dlp/entries/integration/{entry_id}"],
    "read": ["GET", "/accounts/{account_id}/dlp/entries/{entry_id}"],
    "update": ["PUT", "/accounts/{account_id}/dlp/entries/integration/{entry_id}"],
    "list": "/accounts/{account_id}/dlp/entries",
    "required": ["enabled"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "entry_id": dict(type="str"),
    "enabled": dict(type="bool"),
    "name": dict(type="str"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=BuiltIn)


if __name__ == "__main__":
    main()
