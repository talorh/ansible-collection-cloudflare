#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: email_security_domain
short_description: Manage Cloudflare Email security domains
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Adds a mail domain to Email security and chooses how Cloudflare scans its messages.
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
      - The ID of an existing protected domain.
      - You only need it to change O(domain), or when more than one object matches O(match_on).
    type: str
  allowed_delivery_modes:
    description:
      - Delivery modes to onboard the domain through.
      - Required when the object doesn't exist yet.
    type: list
    elements: str
  domain:
    description:
      - The domain to protect.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  drop_dispositions:
    description:
      - Dispositions to drop instead of delivering, e.g. V(["MALICIOUS", "SPAM"]).
      - Required when the object doesn't exist yet.
    type: list
    elements: str
  folder:
    description:
      - The mailbox folder to scan, for API-scanning domains.
    type: str
    choices:
      - AllItems
      - Inbox
  integration_id:
    description:
      - Identifier of the CASB integration that authorizes this domain. The integration also enables API
        scanning, post-delivery actions, and directory sync.
    type: str
  ip_restrictions:
    description:
      - Source IP ranges mail is accepted from. Any other source is rejected.
      - Required when the object doesn't exist yet.
    type: list
    elements: str
  lookback_hops:
    description:
      - Number of hops to trace back through received headers when reconstructing the original message (1-20).
    type: int
  regions:
    description:
      - Regions that process messages for this domain, e.g. V(["GLOBAL"]) or V(["US"]).
      - Required when the object doesn't exist yet.
    type: list
    elements: str
  require_tls_inbound:
    description:
      - Require TLS on inbound connections.
    type: bool
  require_tls_outbound:
    description:
      - Require TLS on outbound connections.
    type: bool
  transport:
    description:
      - The mail transport hostname for MX/Inline delivery — the MX record Cloudflare delivers email to (e.g.
        V(mx.example.com)).
    type: str
  match_on:
    description:
      - The options that identify an existing protected domain when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - domain
      - folder
      - integration_id
      - lookback_hops
      - transport
    default:
      - domain
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
  state:
    description:
      - Whether the protected domain should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - 'The API token needs the C(Cloud Email Security: Write) permission.'
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for Email security domains
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/email-security/setup/manage-domains/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Protect the company's mail
  talorh.cloudflare.email_security_domain:
    account_id: Example Bank
    domain: example.com
    allowed_delivery_modes:
      - DIRECT
    drop_dispositions:
      - MALICIOUS
      - SPAM
    ip_restrictions: []
    regions:
      - GLOBAL
    lookback_hops: 2
    transport: example-com.mail.protection.outlook.com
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
    allowed_delivery_modes:
      description:
        - Delivery modes to onboard the domain through.
      returned: when Cloudflare returns it
      type: list
      elements: str
    authorization:
      description:
        - The authorization.
      returned: when Cloudflare returns it
      type: dict
      contains:
        authorized:
          description:
            - The authorized.
          returned: when Cloudflare returns it
          type: bool
        status_message:
          description:
            - The status message.
          returned: when Cloudflare returns it
          type: str
        timestamp:
          description:
            - The timestamp.
          returned: when Cloudflare returns it
          type: str
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
    dmarc_status:
      description:
        - The dmarc status.
      returned: when Cloudflare returns it
      type: str
    domain:
      description:
        - The domain to protect.
      returned: when Cloudflare returns it
      type: str
      sample: example.com
    drop_dispositions:
      description:
        - Dispositions to drop instead of delivering, e.g. V(["MALICIOUS", "SPAM"]).
      returned: when Cloudflare returns it
      type: list
      elements: str
    emails_processed:
      description:
        - The emails processed.
      returned: when Cloudflare returns it
      type: dict
      contains:
        timestamp:
          description:
            - The timestamp.
          returned: when Cloudflare returns it
          type: str
        total_emails_processed:
          description:
            - The total emails processed.
          returned: when Cloudflare returns it
          type: int
        total_emails_processed_previous:
          description:
            - The total emails processed previous.
          returned: when Cloudflare returns it
          type: int
    folder:
      description:
        - The mailbox folder to scan, for API-scanning domains.
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - Domain identifier.
      returned: when Cloudflare returns it
      type: str
      sample: f174e90a-fafe-4643-bbbc-4a0ed4fc8415
    inbox_provider:
      description:
        - The inbox provider.
      returned: when Cloudflare returns it
      type: str
    integration_id:
      description:
        - Identifier of the CASB integration that authorizes this domain. The integration also enables API
          scanning, post-delivery actions, and directory sync.
      returned: when Cloudflare returns it
      type: str
    ip_restrictions:
      description:
        - Source IP ranges mail is accepted from. Any other source is rejected.
      returned: when Cloudflare returns it
      type: list
      elements: str
    last_modified:
      description:
        - 'Deprecated, use V(modified_at) instead. End of life: November 1, 2026.'
      returned: when Cloudflare returns it
      type: str
    lookback_hops:
      description:
        - Number of hops to trace back through received headers when reconstructing the original message
          (1-20).
      returned: when Cloudflare returns it
      type: int
    modified_at:
      description:
        - The modified at.
      returned: when Cloudflare returns it
      type: str
    o365_tenant_id:
      description:
        - The o365 tenant ID.
      returned: when Cloudflare returns it
      type: str
    regions:
      description:
        - Regions that process messages for this domain, e.g. V(["GLOBAL"]) or V(["US"]).
      returned: when Cloudflare returns it
      type: list
      elements: str
    require_tls_inbound:
      description:
        - Require TLS on inbound connections.
      returned: when Cloudflare returns it
      type: bool
    require_tls_outbound:
      description:
        - Require TLS on outbound connections.
      returned: when Cloudflare returns it
      type: bool
    spf_status:
      description:
        - The spf status.
      returned: when Cloudflare returns it
      type: str
    status:
      description:
        - The status.
      returned: when Cloudflare returns it
      type: str
    transport:
      description:
        - The mail transport hostname for MX/Inline delivery — the MX record Cloudflare delivers email to
          (e.g. V(mx.example.com)).
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "email_security_domain",
    "fields": {
        "allowed_delivery_modes": {"unordered": True},
        "domain": {"nocase": True},
        "drop_dispositions": {"unordered": True},
        "folder": {"nocase": True},
        "integration_id": {},
        "ip_restrictions": {"unordered": True},
        "lookback_hops": {},
        "regions": {"unordered": True},
        "require_tls_inbound": {},
        "require_tls_outbound": {},
        "transport": {},
    },
    "create": ["POST", "/accounts/{account_id}/email-security/settings/domains"],
    "read": ["GET", "/accounts/{account_id}/email-security/settings/domains/{id}"],
    "update": ["PUT", "/accounts/{account_id}/email-security/settings/domains/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/email-security/settings/domains/{id}"],
    "list": "/accounts/{account_id}/email-security/settings/domains",
    "match": ["domain"],
    "required": ["allowed_delivery_modes", "domain", "drop_dispositions", "ip_restrictions", "regions"],
    "immutable": ["domain"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "allowed_delivery_modes": dict(type="list", elements="str"),
    "domain": dict(type="str"),
    "drop_dispositions": dict(type="list", elements="str"),
    "folder": dict(type="str", choices=["AllItems", "Inbox"]),
    "integration_id": dict(type="str"),
    "ip_restrictions": dict(type="list", elements="str"),
    "lookback_hops": dict(type="int"),
    "regions": dict(type="list", elements="str"),
    "require_tls_inbound": dict(type="bool"),
    "require_tls_outbound": dict(type="bool"),
    "transport": dict(type="str"),
    "match_on": dict(
        type="list",
        elements="str",
        choices=["domain", "folder", "integration_id", "lookback_hops", "transport"],
        default=["domain"],
    ),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
