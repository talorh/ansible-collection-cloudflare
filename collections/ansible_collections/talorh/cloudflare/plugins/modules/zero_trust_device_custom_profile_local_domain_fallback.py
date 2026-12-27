#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_device_custom_profile_local_domain_fallback
short_description: Configure Cloudflare the local domain list of a device profile
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Lists the domains that devices with a profile look up with your own DNS servers.
  - This is the complete list.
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
  policy_id:
    description:
      - The ID or name of the device profile.
    type: str
    required: true
  domains:
    description:
      - Every domain. A domain that isn't in the list is removed.
      - Required.
    type: list
    elements: dict
    suboptions:
      description:
        description:
          - A description of the fallback domain, displayed in the client UI. Null is treated as an empty
            description.
        type: str
      dns_server:
        description:
          - The addresses of your DNS servers.
        type: list
        elements: str
      suffix:
        description:
          - The domain, such as V(example.internal).
        type: str
        required: true
notes:
  - The API token needs the C(Zero Trust Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for the local domain list of a device profile
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/team-and-resources/devices/cloudflare-one-client/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Look up the names of the partner network
  talorh.cloudflare.zero_trust_device_custom_profile_local_domain_fallback:
    account_id: Example Bank
    policy_id: '{{ contractors.id }}'
    domains:
      - suffix: partners.example.internal
        dns_server:
          - 10.40.0.53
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
    domains:
      description:
        - Every domain. A domain that isn't in the list is removed.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        description:
          description:
            - A description of the fallback domain, displayed in the client UI. Null is treated as an empty
              description.
          returned: when Cloudflare returns it
          type: str
        dns_server:
          description:
            - The addresses of your DNS servers.
          returned: when Cloudflare returns it
          type: list
          elements: str
        suffix:
          description:
            - The domain, such as V(example.internal).
          returned: when Cloudflare returns it
          type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_device_custom_profile_local_domain_fallback",
    "fields": {"domains": {"unordered": True, "fields": {"description": {}, "dns_server": {}, "suffix": {}}}},
    "create": ["PUT", "/accounts/{account_id}/devices/policy/{policy_id}/fallback_domains"],
    "read": ["GET", "/accounts/{account_id}/devices/policy/{policy_id}/fallback_domains"],
    "update": ["PUT", "/accounts/{account_id}/devices/policy/{policy_id}/fallback_domains"],
    "required": ["domains"],
    "whole": "domains",
    "path_refs": {"policy_id": "device_profile"},
    "targets": {
        "device_profile": {
            "label": "device profile",
            "list": "/accounts/{account_id}/devices/policies",
            "name": "name",
            "id": "policy_id",
        }
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "policy_id": dict(type="str", required=True),
    "domains": dict(
        type="list",
        elements="dict",
        options={
            "description": dict(type="str"),
            "dns_server": dict(type="list", elements="str"),
            "suffix": dict(type="str", required=True),
        },
    ),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
