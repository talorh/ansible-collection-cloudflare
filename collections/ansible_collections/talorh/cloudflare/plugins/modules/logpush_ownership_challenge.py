#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: logpush_ownership_challenge
short_description: Configure Cloudflare Logpush ownership challenges
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Writes a file to a storage bucket that proves you own it.
  - Read the token from the file, then pass it to M(talorh.cloudflare.logpush_job) as
    O(talorh.cloudflare.logpush_job#module:ownership_challenge).
extends_documentation_fragment:
  - talorh.cloudflare.auth
  - talorh.cloudflare.attributes
options:
  account_id:
    description:
      - The ID or name of the account.
      - Set this for an account, or O(zone_id) instead. Exactly one is required.
    type: str
  zone_id:
    description:
      - The ID or name of the zone.
      - Set this for a zone, or O(account_id) instead. Exactly one is required.
    type: str
  destination_conf:
    description:
      - Where to write the file, in the same form as a Logpush job.
      - Needed to create or change this, because Cloudflare doesn't return it.
      - Required.
      - Can't be changed once it is set.
    type: str
  update_secrets:
    description:
      - When to send values that Cloudflare doesn't show again, such as passwords and keys.
      - With V(on_create) they are sent when the object is created, and may be sent along with other changes.
      - With V(always) they are sent on every run, which always reports a change.
    type: str
    choices:
      - on_create
      - always
    default: on_create
notes:
  - Cloudflare writes a new file every time, so this module always reports a change.
  - The API token needs the C(Logs Write) permission.
  - Available on these zone plans - Enterprise.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for Logpush ownership challenges
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/logs/logpush/logpush-job/logpush-ownership-challenge/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Ask Cloudflare to write a challenge file
  talorh.cloudflare.logpush_ownership_challenge:
    zone_id: example.com
    destination_conf: s3://example-logs/http?region=ap-southeast-2
  register: challenge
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
        - The Account ID to use for this endpoint. Mutually exclusive with the Zone ID.
      returned: when Cloudflare returns it
      type: str
    destination_conf:
      description:
        - Where to write the file, in the same form as a Logpush job.
      returned: when Cloudflare returns it
      type: str
    filename:
      description:
        - The filename.
      returned: when Cloudflare returns it
      type: str
      sample: logs/challenge-filename.txt
    message:
      description:
        - The message.
      returned: when Cloudflare returns it
      type: str
      sample: ''
    valid:
      description:
        - The valid.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    zone_id:
      description:
        - The Zone ID to use for this endpoint. Mutually exclusive with the Account ID.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module

DEFINITION = {
    "name": "logpush_ownership_challenge",
    "fields": {"destination_conf": {"secret": True, "needed": True}},
    "create": ["POST", "/{scope}/logpush/ownership"],
    "required": ["destination_conf"],
    "immutable": ["destination_conf"],
}

ARGUMENT_SPEC = {
    "account_id": dict(type="str"),
    "zone_id": dict(type="str"),
    "destination_conf": dict(type="str", no_log=True),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
}


def main():
    run_module(
        DEFINITION,
        ARGUMENT_SPEC,
        mutually_exclusive=[("account_id", "zone_id")],
        required_one_of=[("account_id", "zone_id")],
    )


if __name__ == "__main__":
    main()
