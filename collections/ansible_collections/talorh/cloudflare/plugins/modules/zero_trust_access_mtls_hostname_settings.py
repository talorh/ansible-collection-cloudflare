#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_access_mtls_hostname_settings
short_description: Configure Cloudflare Access mTLS hostname settings
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Chooses what Access does with client certificates for each hostname.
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
  settings:
    description:
      - The settings of every hostname.
      - Required.
    type: list
    elements: dict
    suboptions:
      china_network:
        description:
          - Whether to ask for client certificates on the China Network too.
          - Cloudflare uses V(false) if you never set it.
        type: bool
      client_certificate_forwarding:
        description:
          - Whether to send the client certificate to your origin server in the V(Cf-Client-Cert-Der-Base64)
            header.
          - Cloudflare uses V(false) if you never set it.
        type: bool
      hostname:
        description:
          - The hostname that these settings apply to.
        type: str
        required: true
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
  - 'The API token needs the C(Access: Mutual TLS Certificates Write) permission.'
  - Available on these zone plans - Enterprise.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for Access mTLS hostname settings
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/access-controls/service-credentials/mutual-tls-authentication/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Send the client certificate to the origin server
  talorh.cloudflare.zero_trust_access_mtls_hostname_settings:
    account_id: Example Bank
    settings:
      - hostname: partners.example.com
        client_certificate_forwarding: true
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
    china_network:
      description:
        - Request client certificates for this hostname in China. Can only be set to true if this zone is
          china network enabled.
      returned: when Cloudflare returns it
      type: bool
    client_certificate_forwarding:
      description:
        - Client Certificate Forwarding is a feature that takes the client cert provided by the eyeball to the
          edge, and forwards it to the origin as a HTTP header to allow logging on the origin.
      returned: when Cloudflare returns it
      type: bool
    hostname:
      description:
        - The hostname that these settings apply to.
      returned: when Cloudflare returns it
      type: str
    settings:
      description:
        - The settings of every hostname.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        china_network:
          description:
            - Whether to ask for client certificates on the China Network too.
          returned: when Cloudflare returns it
          type: bool
        client_certificate_forwarding:
          description:
            - Whether to send the client certificate to your origin server in the V(Cf-Client-Cert-Der-Base64)
              header.
          returned: when Cloudflare returns it
          type: bool
        hostname:
          description:
            - The hostname that these settings apply to.
          returned: when Cloudflare returns it
          type: str
    zone_id:
      description:
        - The Zone ID to use for this endpoint. Mutually exclusive with the Account ID.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.access import HostnameSettings
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
)

DEFINITION = {
    "name": "zero_trust_access_mtls_hostname_settings",
    "fields": {
        "settings": {
            "unordered": True,
            "hidden": True,
            "fields": {
                "china_network": {"default": False},
                "client_certificate_forwarding": {"default": False},
                "hostname": {"nocase": True},
            },
        }
    },
    "create": ["PUT", "/{scope}/access/certificates/settings"],
    "read": ["GET", "/{scope}/access/certificates/settings"],
    "update": ["PUT", "/{scope}/access/certificates/settings"],
    "required": ["settings"],
}

ARGUMENT_SPEC = {
    "account_id": dict(type="str"),
    "zone_id": dict(type="str"),
    "settings": dict(
        type="list",
        elements="dict",
        options={
            "china_network": dict(type="bool"),
            "client_certificate_forwarding": dict(type="bool"),
            "hostname": dict(type="str", required=True),
        },
    ),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
}


def main():
    run_module(
        DEFINITION,
        ARGUMENT_SPEC,
        resource_class=HostnameSettings,
        mutually_exclusive=[("account_id", "zone_id")],
        required_one_of=[("account_id", "zone_id")],
    )


if __name__ == "__main__":
    main()
