#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: workers_custom_domain
short_description: Manage Cloudflare Workers custom domains
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Serves a Worker from a hostname, without an origin server.
  - Cloudflare creates the DNS record and certificate.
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
      - The ID of an existing Workers custom domain.
      - You only need it to change O(hostname), or when more than one object matches O(match_on).
    type: str
  enabled:
    description:
      - Whether the configured hostname is routable for the domain. If disabled, then requests to the
        configured hostname will not be routed to the configured Worker. If disabled, then preview routing
        must be enabled, and only subdomains of the configured hostname will be routable.
      - Cloudflare uses V(true) if you never set it.
    type: bool
  hostname:
    description:
      - The hostname.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  previews_enabled:
    description:
      - Whether previews are routable for the domain. If enabled, previews will be routable as subdomains of
        the configured hostname. For example, if the configured hostname is V(app.example.com), then requests
        to V(my-feature.app.example.com) will be routed to the preview with slug V(my-feature), if such a
        preview exists. If preview routing is disabled, then hostname routing must be enabled.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  service:
    description:
      - The name of the Worker.
      - Required when the object doesn't exist yet.
    type: str
  zone_id:
    description:
      - The ID of the zone the hostname is in. Set this or O(zone_name).
    type: str
  zone_name:
    description:
      - The name of the zone the hostname is in. Set this or O(zone_id).
    type: str
  match_on:
    description:
      - The options that identify an existing Workers custom domain when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - hostname
      - service
    default:
      - hostname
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
      - Whether the Workers custom domain should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs at least one of these permissions, depending on what you manage - C(Workers Routes
    Write), C(Workers Scripts Write).
seealso:
  - name: Cloudflare documentation for Workers custom domains
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/workers/configuration/routing/custom-domains/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Serve the orders API from its own hostname
  talorh.cloudflare.workers_custom_domain:
    account_id: Example Bank
    hostname: orders.example.com
    service: orders-api
    zone_name: example.com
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
    cert_id:
      description:
        - ID of the TLS certificate issued for the domain.
      returned: when Cloudflare returns it
      type: str
      sample: 9fdf92c8-64c2-4a3d-b1af-e15304961145
    enabled:
      description:
        - Whether the configured hostname is routable for the domain. If disabled, then requests to the
          configured hostname will not be routed to the configured Worker. If disabled, then preview routing
          must be enabled, and only subdomains of the configured hostname will be routable.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    hostname:
      description:
        - The hostname.
      returned: when Cloudflare returns it
      type: str
      sample: app.example.com
    id:
      description:
        - Immutable ID of the domain.
      returned: when Cloudflare returns it
      type: str
      sample: dbe10b4bc17c295377eabd600e1787fd
    previews_enabled:
      description:
        - Whether previews are routable for the domain. If enabled, previews will be routable as subdomains of
          the configured hostname. For example, if the configured hostname is V(app.example.com), then
          requests to V(my-feature.app.example.com) will be routed to the preview with slug V(my-feature), if
          such a preview exists. If preview routing is disabled, then hostname routing must be enabled.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    service:
      description:
        - The name of the Worker.
      returned: when Cloudflare returns it
      type: str
      sample: my-worker
    zone_id:
      description:
        - The ID of the zone the hostname is in. Set this or V(zone_name).
      returned: when Cloudflare returns it
      type: str
      sample: 593c9c94de529bbbfaac7c53ced0447d
    zone_name:
      description:
        - The name of the zone the hostname is in. Set this or V(zone_id).
      returned: when Cloudflare returns it
      type: str
      sample: example.com
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "workers_custom_domain",
    "fields": {
        "enabled": {},
        "hostname": {"nocase": True},
        "previews_enabled": {},
        "service": {},
        "zone_id": {"hidden": True},
        "zone_name": {"hidden": True},
    },
    "create": ["PUT", "/accounts/{account_id}/workers/domains"],
    "read": ["GET", "/accounts/{account_id}/workers/domains/{id}"],
    "update": ["PUT", "/accounts/{account_id}/workers/domains"],
    "delete": ["DELETE", "/accounts/{account_id}/workers/domains/{id}"],
    "list": "/accounts/{account_id}/workers/domains",
    "match": ["hostname"],
    "query": {"hostname": "hostname"},
    "required": ["hostname", "service"],
    "immutable": ["hostname"],
    "defaults": {"enabled": True, "previews_enabled": False},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "enabled": dict(type="bool"),
    "hostname": dict(type="str"),
    "previews_enabled": dict(type="bool"),
    "service": dict(type="str"),
    "zone_id": dict(type="str"),
    "zone_name": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["hostname", "service"], default=["hostname"]),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
