#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: google_tag_gateway
short_description: Configure Cloudflare Google tag gateway
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Serves Google tags from your own domain.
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
      - Enables or disables Google Tag Gateway for this zone.
      - Required.
    type: bool
  endpoint:
    description:
      - Specifies the endpoint path for proxying Google Tag Manager requests. Use an absolute path starting
        with '/', with no nested paths and alphanumeric characters only (e.g. /metrics).
      - Required.
    type: str
  hide_original_ip:
    description:
      - 'Deprecated. This value is stored but has no effect on traffic. Optional in requests: if omitted, the
        previously stored value is kept. Responses always include it.'
      - Deprecated by Cloudflare. This attribute is deprecated.
    type: bool
  measurement_id:
    description:
      - Specify the Google Tag Manager container or measurement ID (e.g. GTM-XXXXXXX or G-XXXXXXXXXX).
      - Required.
    type: str
  set_up_tag:
    description:
      - Set up the associated Google Tag on the zone automatically when enabled.
    type: bool
notes:
  - The API token needs the C(Zone Settings Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for Google tag gateway
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/google-tag-gateway/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Serve the Google tag from our domain
  talorh.cloudflare.google_tag_gateway:
    zone_id: example.com
    enabled: true
    endpoint: /metrics
    hide_original_ip: true
    measurement_id: G-ABC1234567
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
        - Enables or disables Google Tag Gateway for this zone.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    endpoint:
      description:
        - Specifies the endpoint path for proxying Google Tag Manager requests. Use an absolute path starting
          with '/', with no nested paths and alphanumeric characters only (e.g. /metrics).
      returned: when Cloudflare returns it
      type: str
      sample: /metrics
    hide_original_ip:
      description:
        - 'Deprecated. This value is stored but has no effect on traffic. Optional in requests: if omitted,
          the previously stored value is kept. Responses always include it.'
      returned: when Cloudflare returns it
      type: bool
      sample: true
    measurement_id:
      description:
        - Specify the Google Tag Manager container or measurement ID (e.g. GTM-XXXXXXX or G-XXXXXXXXXX).
      returned: when Cloudflare returns it
      type: str
      sample: GTM-P2F3N47Q
    set_up_tag:
      description:
        - Set up the associated Google Tag on the zone automatically when enabled.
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
    "name": "google_tag_gateway",
    "fields": {
        "enabled": {},
        "endpoint": {},
        "hide_original_ip": {"wire": "hideOriginalIp"},
        "measurement_id": {"wire": "measurementId"},
        "set_up_tag": {"wire": "setUpTag"},
    },
    "create": ["PUT", "/zones/{zone_id}/settings/google-tag-gateway/config"],
    "read": ["GET", "/zones/{zone_id}/settings/google-tag-gateway/config"],
    "update": ["PUT", "/zones/{zone_id}/settings/google-tag-gateway/config"],
    "required": ["enabled", "endpoint", "measurement_id"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "enabled": dict(type="bool"),
    "endpoint": dict(type="str"),
    "hide_original_ip": dict(type="bool"),
    "measurement_id": dict(type="str"),
    "set_up_tag": dict(type="bool"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
