#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: email_routing_dns
short_description: Manage Cloudflare Email Routing
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Turns on Email Routing for a zone or subdomain by adding the mail records it needs, and locks them so
    nobody changes them by mistake.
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
  name:
    description:
      - The subdomain to use, such as V(mail.example.com). Leave it out for the zone itself.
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
  state:
    description:
      - Whether the set of Email Routing DNS records should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - Mail for the domain goes to Cloudflare once the records exist. Set up your addresses first.
  - Deleting removes the mail records, so mail for the domain stops.
  - The API token needs the C(Zone Settings Write) permission.
seealso:
  - name: Cloudflare documentation for Email Routing
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/email-service/configuration/domains/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Turn on Email Routing
  talorh.cloudflare.email_routing_dns:
    zone_id: example.com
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
    created:
      description:
        - The date and time the settings have been created.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-02T02:20:00Z'
    enabled:
      description:
        - State of the zone settings for Email Routing.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    modified:
      description:
        - The date and time the settings have been modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-02T02:20:00Z'
    name:
      description:
        - The subdomain to use, such as V(mail.example.com). Leave it out for the zone itself.
      returned: when Cloudflare returns it
      type: str
      sample: example.net
    skip_wizard:
      description:
        - Flag to check if the user skipped the configuration wizard.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    status:
      description:
        - Show the state of your account, and the type or configuration error.
      returned: when Cloudflare returns it
      type: str
      sample: ready
    support_subaddress:
      description:
        - Whether subaddressing (plus-addressing) is honored when matching incoming mail against routing
          rules.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    tag:
      description:
        - Email Routing settings tag. (Deprecated, replaced by Email Routing settings identifier).
      returned: when Cloudflare returns it
      type: str
      sample: 75610dab9e69410a82cf7e400a09ecec
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.email_routing import RoutingDns
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "email_routing_dns",
    "fields": {"name": {"hidden": True}},
    "create": ["POST", "/zones/{zone_id}/email/routing/dns"],
    "read": ["GET", "/zones/{zone_id}/email/routing/dns"],
    "update": ["PATCH", "/zones/{zone_id}/email/routing/dns"],
    "delete": ["DELETE", "/zones/{zone_id}/email/routing/dns"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "name": dict(type="str"),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=RoutingDns)


if __name__ == "__main__":
    main()
