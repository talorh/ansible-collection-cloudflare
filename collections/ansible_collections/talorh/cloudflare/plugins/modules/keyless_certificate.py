#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: keyless_certificate
short_description: Manage Cloudflare Keyless SSL certificates
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Uses a certificate whose private key stays on a key server in your own network.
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
      - The ID of an existing Keyless SSL certificate.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  bundle_method:
    description:
      - A ubiquitous bundle has the highest probability of being verified everywhere, even by clients using
        outdated or unusual trust stores. An optimal bundle uses the shortest chain and newest intermediates.
        And the force bundle verifies the chain, but does not otherwise modify it.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - ubiquitous
      - optimal
      - force
  certificate:
    description:
      - The certificate in PEM format.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  enabled:
    description:
      - Whether to use the key server.
      - Deprecated by Cloudflare. This attribute is deprecated.
    type: bool
  host:
    description:
      - The hostname of your key server.
      - Required when the object doesn't exist yet.
    type: str
  name:
    description:
      - A name for the key server.
    type: str
  port:
    description:
      - The port of your key server.
      - Cloudflare uses V(24008) if you never set it.
    type: int
  tunnel:
    description:
      - Reach the key server through Cloudflare Tunnel instead of the internet.
    type: dict
    suboptions:
      private_ip:
        description:
          - The private address of the key server.
        type: str
        required: true
      vnet_id:
        description:
          - The ID or name of the virtual network the address belongs to.
        type: str
        required: true
  match_on:
    description:
      - The options that identify an existing Keyless SSL certificate when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - host
      - name
      - port
    default:
      - name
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
      - Whether the Keyless SSL certificate should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - Cloudflare doesn't return the certificate, so the module can't tell when O(certificate) has changed.
    Delete the old one to replace it.
  - The API token needs the C(SSL and Certificates Write) permission.
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for Keyless SSL certificates
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/ssl/keyless-ssl/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Use the key server in the data centre
  talorh.cloudflare.keyless_certificate:
    zone_id: example.com
    name: datacentre-keys
    host: keyserver.example.com
    port: 2407
    enabled: true
    certificate: '{{ lookup(''ansible.builtin.file'', ''files/www.example.com.pem'') }}'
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
    bundle_method:
      description:
        - A ubiquitous bundle has the highest probability of being verified everywhere, even by clients using
          outdated or unusual trust stores. An optimal bundle uses the shortest chain and newest
          intermediates. And the force bundle verifies the chain, but does not otherwise modify it.
      returned: when Cloudflare returns it
      type: str
    certificate:
      description:
        - The certificate in PEM format.
      returned: when Cloudflare returns it
      type: str
    created_on:
      description:
        - When the Keyless SSL was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00Z'
    enabled:
      description:
        - Whether to use the key server.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    host:
      description:
        - The hostname of your key server.
      returned: when Cloudflare returns it
      type: str
      sample: example.com
    id:
      description:
        - Keyless certificate identifier tag.
      returned: when Cloudflare returns it
      type: str
      sample: 4d2844d2ce78891c34d0b6c0535a291e
    modified_on:
      description:
        - When the Keyless SSL was last modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00Z'
    name:
      description:
        - A name for the key server.
      returned: when Cloudflare returns it
      type: str
      sample: example.com Keyless SSL
    permissions:
      description:
        - Available permissions for the Keyless SSL for the current user requesting the item.
      returned: when Cloudflare returns it
      type: list
      elements: str
    port:
      description:
        - The port of your key server.
      returned: when Cloudflare returns it
      type: int
      sample: 24008
    status:
      description:
        - Status of the Keyless SSL.
      returned: when Cloudflare returns it
      type: str
      sample: active
    tunnel:
      description:
        - Reach the key server through Cloudflare Tunnel instead of the internet.
      returned: when Cloudflare returns it
      type: dict
      contains:
        private_ip:
          description:
            - The private address of the key server.
          returned: when Cloudflare returns it
          type: str
        vnet_id:
          description:
            - The ID of the virtual network the address belongs to.
          returned: when Cloudflare returns it
          type: str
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
    "name": "keyless_certificate",
    "fields": {
        "bundle_method": {"hidden": True, "nocase": True},
        "certificate": {"hidden": True},
        "enabled": {},
        "host": {},
        "name": {},
        "port": {},
        "tunnel": {"fields": {"private_ip": {}, "vnet_id": {"ref": "virtual_network"}}},
    },
    "create": ["POST", "/zones/{zone_id}/keyless_certificates"],
    "read": ["GET", "/zones/{zone_id}/keyless_certificates/{id}"],
    "update": ["PATCH", "/zones/{zone_id}/keyless_certificates/{id}"],
    "delete": ["DELETE", "/zones/{zone_id}/keyless_certificates/{id}"],
    "list": "/zones/{zone_id}/keyless_certificates",
    "match": ["name"],
    "required": ["certificate", "host"],
    "immutable": ["bundle_method", "certificate"],
    "defaults": {"bundle_method": "ubiquitous", "port": 24008},
    "targets": {
        "virtual_network": {
            "label": "virtual network",
            "list": "/accounts/{account_id}/teamnet/virtual_networks",
            "name": "name",
            "id": "id",
            "list_query": {"is_deleted": False},
            "dead": {"deleted_at": ["*"]},
        }
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "id": dict(type="str"),
    "bundle_method": dict(type="str", choices=["ubiquitous", "optimal", "force"]),
    "certificate": dict(type="str"),
    "enabled": dict(type="bool"),
    "host": dict(type="str"),
    "name": dict(type="str"),
    "port": dict(type="int"),
    "tunnel": dict(
        type="dict",
        options={
            "private_ip": dict(type="str", required=True),
            "vnet_id": dict(type="str", required=True),
        },
    ),
    "match_on": dict(type="list", elements="str", choices=["host", "name", "port"], default=["name"]),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
