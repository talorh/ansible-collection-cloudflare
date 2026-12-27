#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: universal_ssl_setting
short_description: Configure Cloudflare Universal SSL
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Turns the free certificate for a zone on or off.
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
  enabled:
    description:
      - Disabling Universal SSL removes any currently active Universal SSL certificates for your zone from the
        edge and prevents any future Universal SSL certificates from being ordered. If there are no advanced
        certificates or custom certificates uploaded for the domain, visitors will be unable to access the
        domain over HTTPS.
      - By disabling Universal SSL, you understand that the following Cloudflare settings and preferences will
        result in visitors being unable to visit your domain unless you have uploaded a custom certificate or
        purchased an advanced certificate.
      - HSTS.
      - Always Use HTTPS.
      - Opportunistic Encryption.
      - Onion Routing.
      - Any Page Rules redirecting traffic to HTTPS.
      - Similarly, any HTTP redirect to HTTPS at the origin while the Cloudflare proxy is enabled will result
        in users being unable to visit your site without a valid certificate at Cloudflare's edge.
      - If you do not have a valid custom or advanced certificate at Cloudflare's edge and are unsure if any
        of the above Cloudflare settings are enabled, or if any HTTP redirects exist at your origin, we advise
        leaving Universal SSL enabled for your domain.
    type: bool
notes:
  - Upload or order another certificate before you turn Universal SSL off, or HTTPS stops working.
  - The API token needs the C(SSL and Certificates Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for Universal SSL
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/ssl/edge-certificates/universal-ssl/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Keep Universal SSL on
  talorh.cloudflare.universal_ssl_setting:
    zone_id: example.com
    enabled: true
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - The settings after the module ran.
  returned: success
  type: dict
  contains:
    enabled:
      description:
        - Disabling Universal SSL removes any currently active Universal SSL certificates for your zone from
          the edge and prevents any future Universal SSL certificates from being ordered. If there are no
          advanced certificates or custom certificates uploaded for the domain, visitors will be unable to
          access the domain over HTTPS.
        - By disabling Universal SSL, you understand that the following Cloudflare settings and preferences
          will result in visitors being unable to visit your domain unless you have uploaded a custom
          certificate or purchased an advanced certificate.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "universal_ssl_setting",
    "fields": {"enabled": {}},
    "create": ["PATCH", "/zones/{zone_id}/ssl/universal/settings"],
    "read": ["GET", "/zones/{zone_id}/ssl/universal/settings"],
    "update": ["PATCH", "/zones/{zone_id}/ssl/universal/settings"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "enabled": dict(type="bool"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
