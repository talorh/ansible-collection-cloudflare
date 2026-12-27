#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: email_sending_subdomain
short_description: Manage Cloudflare Email Sending domains
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Lets Workers and applications send mail from a domain or subdomain.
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
  id:
    description:
      - The ID of an existing Email Sending domain.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  drop_suppressed_recipients:
    description:
      - Whether a send request that includes a recipient suppressed on this subdomain drops that recipient and
        still delivers to the rest, instead of failing the entire request.
    type: bool
  name:
    description:
      - The domain to send from, such as V(notify.example.com).
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  preview_enabled:
    description:
      - Whether sent messages from this subdomain can be previewed in the activity log.
    type: bool
  match_on:
    description:
      - The options that identify an existing Email Sending domain when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
    default:
      - name
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
  state:
    description:
      - Whether the Email Sending domain should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - Cloudflare adds the DNS records that sending needs. Deleting the domain leaves its C(_dmarc) record
    behind.
  - The API token needs the C(Email Sending Write) permission.
seealso:
  - name: Cloudflare documentation for Email Sending domains
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/email-service/configuration/domains/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Send notifications from a subdomain
  talorh.cloudflare.email_sending_subdomain:
    zone_id: example.com
    name: notify.example.com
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
        - The date and time the destination address has been created.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-02T02:20:00Z'
    dkim_selector:
      description:
        - The DKIM selector used for email signing. Wildcard rows publish the selector and sign with V(d=).
      returned: when Cloudflare returns it
      type: str
      sample: cf-bounce
    drop_suppressed_recipients:
      description:
        - Whether a send request that includes a recipient suppressed on this subdomain drops that recipient
          and still delivers to the rest, instead of failing the entire request.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    enabled:
      description:
        - Whether Email Sending is enabled on this subdomain.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    modified:
      description:
        - The date and time the destination address was last modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-02T02:20:00Z'
    name:
      description:
        - The domain to send from, such as V(notify.example.com).
      returned: when Cloudflare returns it
      type: str
      sample: sub.example.com
    preview_enabled:
      description:
        - Whether sent messages from this subdomain can be previewed in the activity log.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    return_path_domain:
      description:
        - The return-path domain used for bounce handling. Wildcard rows use V(cf-bounce.).
      returned: when Cloudflare returns it
      type: str
      sample: cf-bounce.sub.example.com
    tag:
      description:
        - Sending subdomain identifier.
      returned: when Cloudflare returns it
      type: str
      sample: aabbccdd11223344aabbccdd11223344
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "email_sending_subdomain",
    "fields": {"drop_suppressed_recipients": {}, "name": {"nocase": True}, "preview_enabled": {}},
    "create": ["POST", "/zones/{zone_id}/email/sending/subdomains"],
    "read": ["GET", "/zones/{zone_id}/email/sending/subdomains/{id}"],
    "update": ["PATCH", "/zones/{zone_id}/email/sending/subdomains/{id}"],
    "delete": ["DELETE", "/zones/{zone_id}/email/sending/subdomains/{id}"],
    "list": "/zones/{zone_id}/email/sending/subdomains",
    "id": "tag",
    "match": ["name"],
    "required": ["name"],
    "immutable": ["name"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "id": dict(type="str"),
    "drop_suppressed_recipients": dict(type="bool"),
    "name": dict(type="str"),
    "preview_enabled": dict(type="bool"),
    "match_on": dict(type="list", elements="str", choices=["name"], default=["name"]),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
