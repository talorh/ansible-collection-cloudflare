#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: security_txt
short_description: Manage Cloudflare security.txt files
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Publishes a security.txt file, which tells researchers how to report a vulnerability.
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
  acknowledgments:
    description:
      - Link(s) to a page where security researchers are recognised for their reports.
    type: list
    elements: str
  canonical:
    description:
      - Canonical URI where the security.txt file is located.
    type: list
    elements: str
  contact:
    description:
      - How to report a problem, as URLs such as V(mailto:security@example.com).
      - Required when the object doesn't exist yet.
    type: list
    elements: str
  enabled:
    description:
      - Whether to publish the file.
      - Required when the object doesn't exist yet.
    type: bool
  encryption:
    description:
      - URI(s) pointing to a location where an encryption key that researchers should use for encrypted
        communications can be retrieved. The key itself must not appear in this field.
    type: list
    elements: str
  expires:
    description:
      - When the file goes out of date, such as V(2027-12-31T00:00:00Z).
      - Required when the object doesn't exist yet.
    type: str
  hiring:
    description:
      - Link(s) to any security-related job positions.
    type: list
    elements: str
  policy:
    description:
      - Link(s) to where a vulnerability disclosure policy is located.
    type: list
    elements: str
  preferred_languages:
    description:
      - Comma-separated list of natural languages that are preferred when submitting security reports.
        Language codes should be as defined in RFC5646.
    type: str
  state:
    description:
      - Whether the security.txt file should exist.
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
  - name: Cloudflare documentation for security.txt files
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/security/security-insights/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Publish how to report a vulnerability
  talorh.cloudflare.security_txt:
    zone_id: example.com
    enabled: true
    contact:
      - mailto:security@example.com
    expires: '2027-12-31T00:00:00Z'
    policy:
      - https://www.example.com/security-policy
    preferred_languages: en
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
    acknowledgments:
      description:
        - Link(s) to a page where security researchers are recognised for their reports.
      returned: when Cloudflare returns it
      type: list
      elements: str
    canonical:
      description:
        - Canonical URI where the security.txt file is located.
      returned: when Cloudflare returns it
      type: list
      elements: str
    contact:
      description:
        - How to report a problem, as URLs such as V(mailto:security@example.com).
      returned: when Cloudflare returns it
      type: list
      elements: str
    enabled:
      description:
        - Whether to publish the file.
      returned: when Cloudflare returns it
      type: bool
    encryption:
      description:
        - URI(s) pointing to a location where an encryption key that researchers should use for encrypted
          communications can be retrieved. The key itself must not appear in this field.
      returned: when Cloudflare returns it
      type: list
      elements: str
    expires:
      description:
        - When the file goes out of date, such as V(2027-12-31T00:00:00Z).
      returned: when Cloudflare returns it
      type: str
    hiring:
      description:
        - Link(s) to any security-related job positions.
      returned: when Cloudflare returns it
      type: list
      elements: str
    policy:
      description:
        - Link(s) to where a vulnerability disclosure policy is located.
      returned: when Cloudflare returns it
      type: list
      elements: str
    preferred_languages:
      description:
        - Comma-separated list of natural languages that are preferred when submitting security reports.
          Language codes should be as defined in RFC5646.
      returned: when Cloudflare returns it
      type: str
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "security_txt",
    "fields": {
        "acknowledgments": {"unordered": True},
        "canonical": {"unordered": True},
        "contact": {"unordered": True},
        "enabled": {},
        "encryption": {"unordered": True},
        "expires": {},
        "hiring": {"unordered": True},
        "policy": {"unordered": True},
        "preferred_languages": {},
    },
    "create": ["PUT", "/zones/{zone_id}/security-center/securitytxt"],
    "read": ["GET", "/zones/{zone_id}/security-center/securitytxt"],
    "update": ["PUT", "/zones/{zone_id}/security-center/securitytxt"],
    "delete": ["DELETE", "/zones/{zone_id}/security-center/securitytxt"],
    "required": ["contact", "enabled", "expires"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "acknowledgments": dict(type="list", elements="str"),
    "canonical": dict(type="list", elements="str"),
    "contact": dict(type="list", elements="str"),
    "enabled": dict(type="bool"),
    "encryption": dict(type="list", elements="str"),
    "expires": dict(type="str"),
    "hiring": dict(type="list", elements="str"),
    "policy": dict(type="list", elements="str"),
    "preferred_languages": dict(type="str"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
