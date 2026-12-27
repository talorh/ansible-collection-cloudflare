#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zone
short_description: Manage Cloudflare zones
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Adds domains to an account and changes how they are set up.
  - A new zone stays pending until you point the domain's nameservers at the ones in the result.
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
      - The ID of an existing zone.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  name:
    description:
      - The domain name, such as V(example.com).
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  paused:
    description:
      - Whether to stop Cloudflare from handling the zone's traffic. DNS keeps working.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  type:
    description:
      - How the zone is set up. With V(full) Cloudflare hosts the DNS. With V(partial) you keep your DNS
        provider and send some hostnames to Cloudflare with CNAME records. With V(secondary) Cloudflare copies
        the zone from your primary nameservers. An V(internal) zone only answers private queries.
    type: str
    choices:
      - full
      - partial
      - secondary
      - internal
  vanity_name_servers:
    description:
      - Your own names for the zone's nameservers. Needs a Business or Enterprise plan.
    type: list
    elements: str
  match_on:
    description:
      - The options that identify an existing zone when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
      - type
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
      - Whether the zone should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - Deleting a zone also deletes everything in it, including DNS records and rules.
  - The API token needs the C(Zone Write) permission.
seealso:
  - name: Cloudflare documentation for zones
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/fundamentals/manage-domains/add-site/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Add a domain
  talorh.cloudflare.zone:
    account_id: Example Bank
    name: example.com
    type: full
    state: present
  register: new_zone
- name: Show the nameservers to set at the registrar
  ansible.builtin.debug:
    var: new_zone.resource.name_servers
- name: Pause Cloudflare on a zone
  talorh.cloudflare.zone:
    account_id: Example Bank
    name: example.com
    paused: true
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
    activated_on:
      description:
        - The last time proof of ownership was detected and the zone was made active.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-02T00:01:00.12345Z'
    cname_suffix:
      description:
        - Allows the customer to use a custom apex. *Tenants Only Configuration*.
      returned: when Cloudflare returns it
      type: str
      sample: cdn.cloudflare.com
    created_on:
      description:
        - When the zone was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    development_mode:
      description:
        - The interval (in seconds) from when development mode expires (positive integer) or last expired
          (negative integer) for the domain. If development mode has never been enabled, this value is 0.
      returned: when Cloudflare returns it
      type: float
      sample: 7200
    id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
      sample: 023e105f4ecef8ad9ca31a8372d0c353
    meta:
      description:
        - Metadata about the zone.
      returned: when Cloudflare returns it
      type: dict
      contains:
        cdn_only:
          description:
            - The zone is only configured for CDN.
          returned: when Cloudflare returns it
          type: bool
        custom_certificate_quota:
          description:
            - Number of Custom Certificates the zone can have.
          returned: when Cloudflare returns it
          type: int
        dns_only:
          description:
            - The zone is only configured for DNS.
          returned: when Cloudflare returns it
          type: bool
        foundation_dns:
          description:
            - The zone is setup with Foundation DNS.
          returned: when Cloudflare returns it
          type: bool
        page_rule_quota:
          description:
            - Number of Page Rules a zone can have.
          returned: when Cloudflare returns it
          type: int
        phishing_detected:
          description:
            - The zone has been flagged for phishing.
          returned: when Cloudflare returns it
          type: bool
        step:
          description:
            - The step.
          returned: when Cloudflare returns it
          type: int
    modified_on:
      description:
        - When the zone was last modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    name:
      description:
        - The domain name, such as V(example.com).
      returned: when Cloudflare returns it
      type: str
      sample: example.com
    name_servers:
      description:
        - The name servers Cloudflare assigns to a zone.
      returned: when Cloudflare returns it
      type: list
      elements: str
    original_dnshost:
      description:
        - DNS host at the time of switching to Cloudflare.
      returned: when Cloudflare returns it
      type: str
      sample: NameCheap
    original_name_servers:
      description:
        - Original name servers before moving to Cloudflare.
      returned: when Cloudflare returns it
      type: list
      elements: str
    original_registrar:
      description:
        - Registrar for the domain at the time of switching to Cloudflare.
      returned: when Cloudflare returns it
      type: str
      sample: GoDaddy
    owner:
      description:
        - The owner of the zone.
      returned: when Cloudflare returns it
      type: dict
      contains:
        id:
          description:
            - Identifier.
          returned: when Cloudflare returns it
          type: str
        name:
          description:
            - Name of the owner.
          returned: when Cloudflare returns it
          type: str
        type:
          description:
            - The type of owner.
          returned: when Cloudflare returns it
          type: str
    paused:
      description:
        - Whether to stop Cloudflare from handling the zone's traffic. DNS keeps working.
      returned: when Cloudflare returns it
      type: bool
    permissions:
      description:
        - Legacy permissions based on legacy user membership information.
      returned: when Cloudflare returns it
      type: list
      elements: str
    plan:
      description:
        - A Zones subscription information.
      returned: when Cloudflare returns it
      type: dict
      contains:
        can_subscribe:
          description:
            - States if the subscription can be activated.
          returned: when Cloudflare returns it
          type: bool
        currency:
          description:
            - The denomination of the customer.
          returned: when Cloudflare returns it
          type: str
        externally_managed:
          description:
            - If this Zone is managed by another company.
          returned: when Cloudflare returns it
          type: bool
        frequency:
          description:
            - How often the customer is billed.
          returned: when Cloudflare returns it
          type: str
        id:
          description:
            - Identifier.
          returned: when Cloudflare returns it
          type: str
        is_subscribed:
          description:
            - States if the subscription active.
          returned: when Cloudflare returns it
          type: bool
        legacy_discount:
          description:
            - If the legacy discount applies to this Zone.
          returned: when Cloudflare returns it
          type: bool
        legacy_id:
          description:
            - The legacy name of the plan.
          returned: when Cloudflare returns it
          type: str
        name:
          description:
            - Name of the owner.
          returned: when Cloudflare returns it
          type: str
        price:
          description:
            - How much the customer is paying.
          returned: when Cloudflare returns it
          type: float
    status:
      description:
        - The zone status on Cloudflare.
      returned: when Cloudflare returns it
      type: str
      sample: active
    tenant:
      description:
        - The root organizational unit that this zone belongs to (such as a tenant or organization).
      returned: when Cloudflare returns it
      type: dict
      contains:
        id:
          description:
            - Identifier.
          returned: when Cloudflare returns it
          type: str
        name:
          description:
            - The name of the Tenant account.
          returned: when Cloudflare returns it
          type: str
    tenant_unit:
      description:
        - The immediate parent organizational unit that this zone belongs to (such as under a tenant or
          sub-organization).
      returned: when Cloudflare returns it
      type: dict
      contains:
        id:
          description:
            - Identifier.
          returned: when Cloudflare returns it
          type: str
    type:
      description:
        - How the zone is set up. With V(full) Cloudflare hosts the DNS. With V(partial) you keep your DNS
          provider and send some hostnames to Cloudflare with CNAME records. With V(secondary) Cloudflare
          copies the zone from your primary nameservers. An V(internal) zone only answers private queries.
      returned: when Cloudflare returns it
      type: str
      sample: full
    vanity_name_servers:
      description:
        - Your own names for the zone's nameservers. Needs a Business or Enterprise plan.
      returned: when Cloudflare returns it
      type: list
      elements: str
    verification_key:
      description:
        - Verification key for partial zone setup.
      returned: when Cloudflare returns it
      type: str
      sample: 284344499-1084221259
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.accounts import Zone
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "zone",
    "fields": {
        "name": {"nocase": True},
        "paused": {},
        "type": {"nocase": True},
        "vanity_name_servers": {"unordered": True},
    },
    "create": ["POST", "/zones"],
    "read": ["GET", "/zones/{id}"],
    "update": ["PATCH", "/zones/{id}"],
    "delete": ["DELETE", "/zones/{id}"],
    "list": "/zones",
    "match": ["name"],
    "query": {"name": "name", "account_id": "account.id"},
    "required": ["name"],
    "immutable": ["name"],
    "defaults": {"paused": False, "type": "full"},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "name": dict(type="str"),
    "paused": dict(type="bool"),
    "type": dict(type="str", choices=["full", "partial", "secondary", "internal"]),
    "vanity_name_servers": dict(type="list", elements="str"),
    "match_on": dict(type="list", elements="str", choices=["name", "type"], default=["name"]),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=Zone)


if __name__ == "__main__":
    main()
