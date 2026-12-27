#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: sso_connector
short_description: Manage Cloudflare dashboard single sign-on connectors
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Makes everyone with an email address in your domain sign in to the Cloudflare dashboard through your
    identity provider.
  - Set up the identity provider in Zero Trust first.
  - Cloudflare checks a DNS record to prove that you own the domain, and the result includes that record.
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
      - The ID of an existing single sign-on connector.
      - You only need it to change O(email_domain), or when more than one object matches O(match_on).
    type: str
  begin_verification:
    description:
      - Begin the verification process after creation.
      - Cloudflare uses V(true) if you never set it.
      - Can't be changed on an existing object. See O(recreate).
    type: bool
  email_domain:
    description:
      - Email domain of the new SSO connector.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  enabled:
    description:
      - SSO Connector enabled state.
    type: bool
  use_fedramp_language:
    description:
      - Controls the display of FedRAMP language to the user during SSO login.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  match_on:
    description:
      - The options that identify an existing single sign-on connector when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - email_domain
    default:
      - email_domain
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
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
  state:
    description:
      - Whether the single sign-on connector should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - Test sign-in with one person before you set O(enabled=true), because everyone in the domain is affected at
    once.
  - The API token needs the C(SSO Connector Write) permission.
seealso:
  - name: Cloudflare documentation for dashboard single sign-on connectors
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/fundamentals/manage-members/dashboard-sso/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Prepare single sign-on without turning it on
  talorh.cloudflare.sso_connector:
    account_id: Example Bank
    email_domain: example.com
    enabled: false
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
        - Account identifier tag.
      returned: when Cloudflare returns it
      type: str
    begin_verification:
      description:
        - Begin the verification process after creation.
      returned: when Cloudflare returns it
      type: bool
    created_on:
      description:
        - Timestamp for the creation of the SSO connector.
      returned: when Cloudflare returns it
      type: str
      sample: '2025-01-01T12:21:02.0000Z'
    email_domain:
      description:
        - Email domain of the new SSO connector.
      returned: when Cloudflare returns it
      type: str
      sample: example.com
    enabled:
      description:
        - SSO Connector enabled state.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    id:
      description:
        - SSO Connector identifier tag.
      returned: when Cloudflare returns it
      type: str
    updated_on:
      description:
        - Timestamp for the last update of the SSO connector.
      returned: when Cloudflare returns it
      type: str
      sample: '2025-01-01T12:21:02.0000Z'
    use_fedramp_language:
      description:
        - Controls the display of FedRAMP language to the user during SSO login.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    verification:
      description:
        - The verification.
      returned: when Cloudflare returns it
      type: dict
      contains:
        code:
          description:
            - DNS verification code. Add this entire string to the DNS TXT record of the email domain to
              validate ownership.
          returned: when Cloudflare returns it
          type: str
        status:
          description:
            - The status of the verification code from the verification process.
          returned: when Cloudflare returns it
          type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "sso_connector",
    "fields": {
        "begin_verification": {"hidden": True},
        "email_domain": {"nocase": True},
        "enabled": {},
        "use_fedramp_language": {},
    },
    "create": ["POST", "/accounts/{account_id}/sso_connectors"],
    "read": ["GET", "/accounts/{account_id}/sso_connectors/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/sso_connectors/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/sso_connectors/{id}"],
    "list": "/accounts/{account_id}/sso_connectors",
    "match": ["email_domain"],
    "required": ["email_domain"],
    "immutable": ["begin_verification", "email_domain"],
    "defaults": {"begin_verification": True, "use_fedramp_language": False},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "begin_verification": dict(type="bool"),
    "email_domain": dict(type="str"),
    "enabled": dict(type="bool"),
    "use_fedramp_language": dict(type="bool"),
    "match_on": dict(type="list", elements="str", choices=["email_domain"], default=["email_domain"]),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
