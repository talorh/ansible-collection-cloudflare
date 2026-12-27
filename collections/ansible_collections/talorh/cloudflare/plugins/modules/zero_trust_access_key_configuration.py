#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_access_key_configuration
short_description: Configure Cloudflare Access signing key rotation
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Sets how often Access replaces the keys that sign its tokens.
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
  key_rotation_interval_days:
    description:
      - The number of days between rotations.
      - Between 21 and 365.
      - Required.
    type: float
notes:
  - 'The API token needs the C(Access: Keys Write) permission.'
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for Access signing key rotation
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/access-controls/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Rotate the signing keys every 30 days
  talorh.cloudflare.zero_trust_access_key_configuration:
    account_id: Example Bank
    key_rotation_interval_days: 30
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
        - Identifier.
      returned: when Cloudflare returns it
      type: str
    days_until_next_rotation:
      description:
        - The number of days until the next key rotation.
      returned: when Cloudflare returns it
      type: float
      sample: 1
    key_rotation_interval_days:
      description:
        - The number of days between rotations.
      returned: when Cloudflare returns it
      type: float
      sample: 30
    last_key_rotation_at:
      description:
        - The timestamp of the previous key rotation.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_access_key_configuration",
    "fields": {"key_rotation_interval_days": {}},
    "create": ["PUT", "/accounts/{account_id}/access/keys"],
    "read": ["GET", "/accounts/{account_id}/access/keys"],
    "update": ["PUT", "/accounts/{account_id}/access/keys"],
    "required": ["key_rotation_interval_days"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "key_rotation_interval_days": dict(type="float", no_log=False),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
