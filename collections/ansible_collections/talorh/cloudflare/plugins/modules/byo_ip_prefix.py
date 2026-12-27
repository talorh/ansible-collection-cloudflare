#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: byo_ip_prefix
short_description: Manage Cloudflare bring your own IP prefixes
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Adds a network you own to Cloudflare, so Cloudflare can announce it.
  - Cloudflare approves each prefix before you can use it.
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
      - The ID of an existing IP prefix.
      - You only need it to change O(cidr), or when more than one object matches O(match_on).
    type: str
  asn:
    description:
      - The autonomous system number that will announce the network.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: int
  cidr:
    description:
      - The network to add.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  delegate_loa_creation:
    description:
      - Whether Cloudflare writes the letter of agency for you.
      - Cloudflare uses V(false) if you never set it.
      - Can't be changed on an existing object. See O(recreate).
    type: bool
  description:
    description:
      - Description of the prefix.
    type: str
  loa_document_id:
    description:
      - The ID of the letter of agency that shows you own the network.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  match_on:
    description:
      - The options that identify an existing IP prefix when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - asn
      - cidr
      - loa_document_id
    default:
      - cidr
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
      - Whether the IP prefix should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - 'The API token needs the C(IP Prefixes: Write) permission.'
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for bring your own IP prefixes
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/byoip/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Add a network we own
  talorh.cloudflare.byo_ip_prefix:
    account_id: Example Bank
    cidr: 192.0.2.0/24
    asn: 64500
    description: Public services
    delegate_loa_creation: true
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
        - Identifier of a Cloudflare account.
      returned: when Cloudflare returns it
      type: str
      sample: 258def64c72dae45f3e4c8516e2111f2
    advertised:
      description:
        - Prefix advertisement status to the Internet. This field is only not 'null' if on demand is enabled.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    advertised_modified_at:
      description:
        - Last time the advertisement status was changed. This field is only not 'null' if on demand is
          enabled.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    approved:
      description:
        - Approval state of the prefix (P = pending, V = approved). Approval does not advertise the prefix or
          activate traffic.
      returned: when Cloudflare returns it
      type: str
      sample: P
    asn:
      description:
        - The autonomous system number that will announce the network.
      returned: when Cloudflare returns it
      type: int
      sample: 13335
    asn_ownership_validation_state:
      description:
        - State of ASN ownership validation for a customer-owned Autonomous System Number (ASN). Returned when
          an ASN ownership validation result exists. Omitted when validation does not apply, such as for
          Cloudflare-owned ASNs. Verification is reused for prefixes with the same account and ASN. Refer to
          L(ASN ownership validation states,
          https://developers.cloudflare.com/byoip/troubleshooting/prefix-validation/#asn-ownership-validation)
          for state meanings and resolutions.
      returned: when Cloudflare returns it
      type: str
      sample: pending
    aspa_validation_state:
      description:
        - State of Autonomous System Provider Authorization (ASPA) validation for a customer-owned ASN.
          Returned when an ASPA validation result exists. Publishing an ASPA is optional. A published ASPA
          must authorize AS13335 as a provider. An invalid result blocks approval. If omitted, no ASPA
          validation result is available. Omission does not indicate successful validation or confirm that no
          ASPA exists. Refer to L(ASPA validation states,
          https://developers.cloudflare.com/byoip/troubleshooting/prefix-validation/#aspa-validation) for
          state meanings and resolutions, and L(ASPA authorization,
          https://developers.cloudflare.com/byoip/concepts/route-filtering-rpki/#aspa-authorization) for
          publication guidance.
      returned: when Cloudflare returns it
      type: str
      sample: pending
    cidr:
      description:
        - The network to add.
      returned: when Cloudflare returns it
      type: str
      sample: 192.0.2.0/24
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    delegate_loa_creation:
      description:
        - Whether Cloudflare writes the letter of agency for you.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    description:
      description:
        - Description of the prefix.
      returned: when Cloudflare returns it
      type: str
      sample: Internal test prefix
    id:
      description:
        - Identifier of an IP Prefix.
      returned: when Cloudflare returns it
      type: str
      sample: 2af39739cc4e3b5910c918468bb89828
    irr_validation_state:
      description:
        - State of one kind of validation for an IP prefix.
      returned: when Cloudflare returns it
      type: str
      sample: pending
    loa_document_id:
      description:
        - The ID of the letter of agency that shows you own the network.
      returned: when Cloudflare returns it
      type: str
      sample: d933b1530bc56c9953cf8ce166da8004
    modified_at:
      description:
        - The modified at.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    on_demand_enabled:
      description:
        - Whether advertisement of the prefix to the Internet may be dynamically enabled or disabled.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    on_demand_locked:
      description:
        - Whether advertisement status of the prefix is locked, meaning it cannot be changed.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    ownership_validation_state:
      description:
        - State of one kind of validation for an IP prefix.
      returned: when Cloudflare returns it
      type: str
      sample: pending
    ownership_validation_token:
      description:
        - Token used to verify ownership of the prefix and, when applicable, its ASN. Use the same token for
          both checks. Refer to the L(BYOIP onboarding guide,
          https://developers.cloudflare.com/byoip/get-started/) for verification instructions.
      returned: when Cloudflare returns it
      type: str
      sample: 1234a5b6-1234-1abc-12a3-1234a5b6789c
    rpki_validation_state:
      description:
        - State of one kind of validation for an IP prefix.
      returned: when Cloudflare returns it
      type: str
      sample: pending
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "byo_ip_prefix",
    "fields": {
        "asn": {},
        "cidr": {},
        "delegate_loa_creation": {"hidden": True},
        "description": {},
        "loa_document_id": {},
    },
    "create": ["POST", "/accounts/{account_id}/addressing/prefixes"],
    "read": ["GET", "/accounts/{account_id}/addressing/prefixes/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/addressing/prefixes/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/addressing/prefixes/{id}"],
    "list": "/accounts/{account_id}/addressing/prefixes",
    "match": ["cidr"],
    "required": ["asn", "cidr"],
    "immutable": ["asn", "cidr", "delegate_loa_creation", "loa_document_id"],
    "defaults": {"delegate_loa_creation": False},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "asn": dict(type="int"),
    "cidr": dict(type="str"),
    "delegate_loa_creation": dict(type="bool"),
    "description": dict(type="str"),
    "loa_document_id": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["asn", "cidr", "loa_document_id"], default=["cidr"]),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
