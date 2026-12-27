#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: ai_security_custom_topics
short_description: Configure Cloudflare AI Security custom topics
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Sets the topics of your own that AI Security for Apps looks for in prompts.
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
  topics:
    description:
      - Every custom topic. A topic that isn't in the list is removed.
    type: list
    elements: dict
    suboptions:
      label:
        description:
          - Unique label identifier. Must contain only lowercase letters (a–z), digits (0–9), and hyphens.
        type: str
        required: true
      topic:
        description:
          - Description of the topic category. Must contain 2–50 UTF-8 bytes. Text in any language is
            supported, including spaces, numbers, punctuation, and symbols. Tabs, line breaks, invalid text,
            and invisible formatting characters are not allowed.
        type: str
        required: true
notes:
  - The API token needs the C(Zone WAF Write) permission.
  - Available on these zone plans - Enterprise.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for AI Security custom topics
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/waf/detections/ai-security-for-apps/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Look for prompts about unreleased products
  talorh.cloudflare.ai_security_custom_topics:
    zone_id: example.com
    topics:
      - label: unreleased
        topic: Products that haven't been announced
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - The settings after the module ran.
  returned: success
  type: dict
  contains:
    topics:
      description:
        - Every custom topic. A topic that isn't in the list is removed.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        label:
          description:
            - Unique label identifier. Must contain only lowercase letters (a–z), digits (0–9), and hyphens.
          returned: when Cloudflare returns it
          type: str
        topic:
          description:
            - Description of the topic category. Must contain 2–50 UTF-8 bytes. Text in any language is
              supported, including spaces, numbers, punctuation, and symbols. Tabs, line breaks, invalid text,
              and invisible formatting characters are not allowed.
          returned: when Cloudflare returns it
          type: str
    zone_id:
      description:
        - Defines the zone.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "ai_security_custom_topics",
    "fields": {"topics": {"unordered": True, "fields": {"label": {}, "topic": {}}}},
    "create": ["PUT", "/zones/{zone_id}/ai-security/custom-topics"],
    "read": ["GET", "/zones/{zone_id}/ai-security/custom-topics"],
    "update": ["PUT", "/zones/{zone_id}/ai-security/custom-topics"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "topics": dict(
        type="list",
        elements="dict",
        options={
            "label": dict(type="str", required=True),
            "topic": dict(type="str", required=True),
        },
    ),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
