#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_device_posture_integration
short_description: Manage Cloudflare device posture integrations
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Gets device information from another service, such as CrowdStrike or Microsoft Intune.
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
      - The ID of an existing posture integration.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  config:
    description:
      - How to sign in to the service.
      - Required when the object doesn't exist yet.
    type: dict
    suboptions:
      access_client_id:
        description:
          - If present, this id will be passed in the V(CF-Access-Client-ID) header when hitting the
            O(config.api_url).
          - This id will be passed in the V(CF-Access-Client-ID) header when hitting the O(config.api_url).
        type: str
      access_client_secret:
        description:
          - If present, this secret will be passed in the V(CF-Access-Client-Secret) header when hitting the
            O(config.api_url).
          - This secret will be passed in the V(CF-Access-Client-Secret) header when hitting the
            O(config.api_url).
        type: str
      api_url:
        description:
          - The Workspace One API URL provided in the Workspace One Admin Dashboard.
          - The Crowdstrike API URL.
          - The Uptycs API URL.
          - The Tanium API URL.
          - The SentinelOne S2S API URL.
          - The Custom Device Posture Integration API URL.
        type: str
      auth_url:
        description:
          - The Workspace One Authorization URL depending on your region.
        type: str
      client_id:
        description:
          - The Workspace One client ID provided in the Workspace One Admin Dashboard.
          - The Crowdstrike client ID.
          - The Intune client ID.
          - The Kolide client ID.
        type: str
      client_key:
        description:
          - The Uptycs client secret.
        type: str
      client_secret:
        description:
          - The Workspace One client secret provided in the Workspace One Admin Dashboard.
          - The Crowdstrike client secret.
          - The Uptycs client secret.
          - The Intune client secret.
          - The Kolide client secret.
          - The Tanium client secret.
          - The SentinelOne S2S client secret.
        type: str
      customer_id:
        description:
          - The Crowdstrike customer ID.
          - The Uptycs customer ID.
          - The Intune customer ID.
        type: str
  interval:
    description:
      - How often to ask the service, such as V(10m).
      - Required when the object doesn't exist yet.
    type: str
  name:
    description:
      - The name of the integration.
      - Required when the object doesn't exist yet.
    type: str
  type:
    description:
      - The type of device posture integration.
      - Required when the object doesn't exist yet.
    type: str
    choices:
      - workspace_one
      - crowdstrike_s2s
      - uptycs
      - intune
      - kolide
      - tanium_s2s
      - sentinelone_s2s
      - custom_s2s
  match_on:
    description:
      - The options that identify an existing posture integration when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - interval
      - name
      - type
    default:
      - name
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
      - Whether the posture integration should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - 'The API token needs the C(Access: Device Posture Write) permission.'
seealso:
  - name: Cloudflare documentation for device posture integrations
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/integrations/service-providers/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Get device scores from CrowdStrike
  talorh.cloudflare.zero_trust_device_posture_integration:
    account_id: Example Bank
    name: CrowdStrike
    type: crowdstrike_s2s
    interval: 10m
    config:
      api_url: https://api.crowdstrike.com
      customer_id: 1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d-10
      client_id: 1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d
      client_secret: '{{ vault_crowdstrike_client_secret }}'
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
        - The account ID.
      returned: when Cloudflare returns it
      type: str
    config:
      description:
        - How to sign in to the service.
      returned: when Cloudflare returns it
      type: dict
      contains:
        access_client_id:
          description:
            - If present, this id will be passed in the V(CF-Access-Client-ID) header when hitting the
              V(api_url).
            - This id will be passed in the V(CF-Access-Client-ID) header when hitting the V(api_url).
          returned: when Cloudflare returns it
          type: str
        access_client_secret:
          description:
            - If present, this secret will be passed in the V(CF-Access-Client-Secret) header when hitting the
              V(api_url).
            - This secret will be passed in the V(CF-Access-Client-Secret) header when hitting the V(api_url).
          returned: when Cloudflare returns it
          type: str
        api_url:
          description:
            - The Workspace One API URL provided in the Workspace One Admin Dashboard.
            - The Crowdstrike API URL.
          returned: when Cloudflare returns it
          type: str
        auth_url:
          description:
            - The Workspace One Authorization URL depending on your region.
          returned: when Cloudflare returns it
          type: str
        client_id:
          description:
            - The Workspace One client ID provided in the Workspace One Admin Dashboard.
            - The Crowdstrike client ID.
          returned: when Cloudflare returns it
          type: str
        client_key:
          description:
            - The Uptycs client secret.
          returned: when Cloudflare returns it
          type: str
        client_secret:
          description:
            - The Workspace One client secret provided in the Workspace One Admin Dashboard.
            - The Crowdstrike client secret.
          returned: when Cloudflare returns it
          type: str
        customer_id:
          description:
            - The Crowdstrike customer ID.
            - The Uptycs customer ID.
          returned: when Cloudflare returns it
          type: str
    id:
      description:
        - API UUID.
      returned: when Cloudflare returns it
      type: str
      sample: f174e90a-fafe-4643-bbbc-4a0ed4fc8415
    interval:
      description:
        - How often to ask the service, such as V(10m).
      returned: when Cloudflare returns it
      type: str
      sample: 10m
    name:
      description:
        - The name of the integration.
      returned: when Cloudflare returns it
      type: str
      sample: My Workspace One Integration
    type:
      description:
        - The type of device posture integration.
      returned: when Cloudflare returns it
      type: str
      sample: workspace_one
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_device_posture_integration",
    "fields": {
        "config": {
            "fields": {
                "access_client_id": {"hidden": True},
                "access_client_secret": {"secret": True},
                "api_url": {},
                "auth_url": {},
                "client_id": {},
                "client_key": {"secret": True},
                "client_secret": {"secret": True},
                "customer_id": {"hidden": True},
            }
        },
        "interval": {"duration": True},
        "name": {},
        "type": {"nocase": True},
    },
    "create": ["POST", "/accounts/{account_id}/devices/posture/integration"],
    "read": ["GET", "/accounts/{account_id}/devices/posture/integration/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/devices/posture/integration/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/devices/posture/integration/{id}"],
    "list": "/accounts/{account_id}/devices/posture/integration",
    "match": ["name"],
    "required": ["config", "interval", "name", "type"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "config": dict(
        type="dict",
        options={
            "access_client_id": dict(type="str"),
            "access_client_secret": dict(type="str", no_log=True),
            "api_url": dict(type="str"),
            "auth_url": dict(type="str"),
            "client_id": dict(type="str"),
            "client_key": dict(type="str", no_log=True),
            "client_secret": dict(type="str", no_log=True),
            "customer_id": dict(type="str"),
        },
    ),
    "interval": dict(type="str"),
    "name": dict(type="str"),
    "type": dict(
        type="str",
        choices=[
            "workspace_one",
            "crowdstrike_s2s",
            "uptycs",
            "intune",
            "kolide",
            "tanium_s2s",
            "sentinelone_s2s",
            "custom_s2s",
        ],
    ),
    "match_on": dict(type="list", elements="str", choices=["interval", "name", "type"], default=["name"]),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
