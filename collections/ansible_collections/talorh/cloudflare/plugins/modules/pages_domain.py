#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: pages_domain
short_description: Manage Cloudflare Pages custom domains
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Serves a Pages project from your own hostname.
  - Create the DNS record as well.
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
  name:
    description:
      - The hostname.
    type: str
    required: true
  project_name:
    description:
      - The name of the project.
    type: str
    required: true
  state:
    description:
      - Whether the Pages custom domain should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Pages Write) permission.
seealso:
  - name: Cloudflare documentation for Pages custom domains
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/pages/configuration/custom-domains/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Serve the documentation from our own hostname
  talorh.cloudflare.pages_domain:
    account_id: Example Bank
    project_name: example-docs
    name: docs.example.com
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
    certificate_authority:
      description:
        - The certificate authority.
      returned: when Cloudflare returns it
      type: str
      sample: lets_encrypt
    created_on:
      description:
        - The created on.
      returned: when Cloudflare returns it
      type: str
    domain_id:
      description:
        - The domain ID.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The hostname.
      returned: when Cloudflare returns it
      type: str
      sample: example.com
    status:
      description:
        - The status.
      returned: when Cloudflare returns it
      type: str
    validation_data:
      description:
        - The validation data.
      returned: when Cloudflare returns it
      type: dict
      contains:
        error_message:
          description:
            - The error message.
          returned: when Cloudflare returns it
          type: str
        method:
          description:
            - The method.
          returned: when Cloudflare returns it
          type: str
        status:
          description:
            - The status.
          returned: when Cloudflare returns it
          type: str
        txt_name:
          description:
            - The txt name.
          returned: when Cloudflare returns it
          type: str
        txt_value:
          description:
            - The txt value.
          returned: when Cloudflare returns it
          type: str
    verification_data:
      description:
        - The verification data.
      returned: when Cloudflare returns it
      type: dict
      contains:
        error_message:
          description:
            - The error message.
          returned: when Cloudflare returns it
          type: str
        status:
          description:
            - The status.
          returned: when Cloudflare returns it
          type: str
    zone_tag:
      description:
        - The zone tag.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "pages_domain",
    "fields": {"name": {"nocase": True}},
    "create": ["POST", "/accounts/{account_id}/pages/projects/{project_name}/domains"],
    "read": ["GET", "/accounts/{account_id}/pages/projects/{project_name}/domains/{name}"],
    "update": ["PATCH", "/accounts/{account_id}/pages/projects/{project_name}/domains/{name}"],
    "delete": ["DELETE", "/accounts/{account_id}/pages/projects/{project_name}/domains/{name}"],
    "id": "name",
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "name": dict(type="str", required=True),
    "project_name": dict(type="str", required=True),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
