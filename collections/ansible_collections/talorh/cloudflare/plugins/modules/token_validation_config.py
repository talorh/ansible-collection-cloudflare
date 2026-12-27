#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: token_validation_config
short_description: Manage Cloudflare JWT validation configurations
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Uploads the public keys that Cloudflare uses to check the JSON Web Tokens sent to your API.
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
      - The ID of an existing JWT validation configuration.
      - You only need it to change O(title), or when more than one object matches O(match_on).
    type: str
  credentials:
    description:
      - The keys that sign your tokens.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: dict
    suboptions:
      keys:
        description:
          - The public keys in JWK format.
        type: list
        elements: dict
        required: true
        suboptions:
          alg:
            description:
              - Algorithm.
            type: str
            choices:
              - RS256
              - RS384
              - RS512
              - PS256
              - PS384
              - PS512
              - ES256
              - ES384
              - HS256
              - HS384
              - HS512
            required: true
          crv:
            description:
              - 'For V(alg: ES256) or V(alg: ES384): Curve.'
            type: str
            choices:
              - P-256
              - P-384
          e:
            description:
              - 'For V(alg: RS256) or V(alg: RS384) or V(alg: RS512) or V(alg: PS256) or V(alg: PS384) or
                V(alg: PS512): RSA exponent.'
            type: str
          k:
            description:
              - 'For V(alg: HS256) or V(alg: HS384) or V(alg: HS512): Symmetric key material. Required for
                create and PUT update requests.'
            type: str
          kid:
            description:
              - Key ID.
            type: str
            required: true
          kty:
            description:
              - Key Type.
            type: str
            choices:
              - RSA
              - EC
              - oct
            required: true
          "n":
            description:
              - 'For V(alg: RS256) or V(alg: RS384) or V(alg: RS512) or V(alg: PS256) or V(alg: PS384) or
                V(alg: PS512): RSA modulus.'
            type: str
          x:
            description:
              - 'For V(alg: ES256) or V(alg: ES384): X EC coordinate.'
            type: str
          "y":
            description:
              - 'For V(alg: ES256) or V(alg: ES384): Y EC coordinate.'
            type: str
  description:
    description:
      - What the configuration is for.
      - Required when the object doesn't exist yet.
    type: str
  title:
    description:
      - The name of the configuration.
      - Required when the object doesn't exist yet.
    type: str
  token_sources:
    description:
      - Where to find the token, as Rules language fields.
      - Required when the object doesn't exist yet.
    type: list
    elements: str
  token_type:
    description:
      - The token type.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - JWT
  match_on:
    description:
      - The options that identify an existing JWT validation configuration when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - title
      - token_type
    default:
      - title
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
      - Whether the JWT validation configuration should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs at least one of these permissions, depending on what you manage - C(Account API
    Gateway), C(Account API Gateway Read), C(Domain API Gateway), C(Domain API Gateway Read).
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for JWT validation configurations
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/api-shield/security/jwt-validation/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Check tokens from our identity provider
  talorh.cloudflare.token_validation_config:
    zone_id: example.com
    title: Customer identity
    description: Keys of the customer sign-in service
    token_type: JWT
    token_sources:
      - http.request.headers["authorization"][0]
    credentials:
      keys:
        - alg: ES256
          kty: EC
          crv: P-256
          kid: 2027-01
          x: KVLzmVkAxiyUuvCxyUyHEOBdWMSQ0SCnjZqrmSzvPnM
          "y": SjYJ60SrjuakBnaBUuUJzNIbZ2oUHD8PQVGA9KRPD5U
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
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
    credentials:
      description:
        - The keys that sign your tokens.
      returned: when Cloudflare returns it
      type: dict
      contains:
        keys:
          description:
            - The public keys in JWK format.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            alg:
              description:
                - Algorithm.
              returned: when Cloudflare returns it
              type: str
            crv:
              description:
                - 'For V(alg: ES256) or V(alg: ES384): Curve.'
              returned: when Cloudflare returns it
              type: str
            e:
              description:
                - 'For V(alg: RS256) or V(alg: RS384) or V(alg: RS512) or V(alg: PS256) or V(alg: PS384) or
                  V(alg: PS512): RSA exponent.'
              returned: when Cloudflare returns it
              type: str
            k:
              description:
                - 'For V(alg: HS256) or V(alg: HS384) or V(alg: HS512): Symmetric key material. Required for
                  create and PUT update requests.'
              returned: when Cloudflare returns it
              type: str
            kid:
              description:
                - Key ID.
              returned: when Cloudflare returns it
              type: str
            kty:
              description:
                - Key Type.
              returned: when Cloudflare returns it
              type: str
            "n":
              description:
                - 'For V(alg: RS256) or V(alg: RS384) or V(alg: RS512) or V(alg: PS256) or V(alg: PS384) or
                  V(alg: PS512): RSA modulus.'
              returned: when Cloudflare returns it
              type: str
            x:
              description:
                - 'For V(alg: ES256) or V(alg: ES384): X EC coordinate.'
              returned: when Cloudflare returns it
              type: str
            "y":
              description:
                - 'For V(alg: ES256) or V(alg: ES384): Y EC coordinate.'
              returned: when Cloudflare returns it
              type: str
    description:
      description:
        - What the configuration is for.
      returned: when Cloudflare returns it
      type: str
      sample: Long description for Token Validation Configuration
    id:
      description:
        - UUID.
      returned: when Cloudflare returns it
      type: str
    last_updated:
      description:
        - The last updated.
      returned: when Cloudflare returns it
      type: str
    title:
      description:
        - The name of the configuration.
      returned: when Cloudflare returns it
      type: str
      sample: Example Token Validation Configuration
    token_sources:
      description:
        - Where to find the token, as Rules language fields.
      returned: when Cloudflare returns it
      type: list
      elements: str
    token_type:
      description:
        - The token type.
      returned: when Cloudflare returns it
      type: str
      sample: JWT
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
    "name": "token_validation_config",
    "fields": {
        "credentials": {
            "fields": {
                "keys": {
                    "unordered": True,
                    "fields": {
                        "alg": {"nocase": True},
                        "crv": {"nocase": True},
                        "e": {},
                        "k": {"hidden": True},
                        "kid": {},
                        "kty": {"nocase": True},
                        "n": {},
                        "x": {},
                        "y": {},
                    },
                }
            }
        },
        "description": {},
        "title": {},
        "token_sources": {"unordered": True},
        "token_type": {"nocase": True},
    },
    "create": ["POST", "/zones/{zone_id}/token_validation/config"],
    "read": ["GET", "/zones/{zone_id}/token_validation/config/{id}"],
    "update": ["PATCH", "/zones/{zone_id}/token_validation/config/{id}"],
    "delete": ["DELETE", "/zones/{zone_id}/token_validation/config/{id}"],
    "list": "/zones/{zone_id}/token_validation/config",
    "match": ["title"],
    "required": ["credentials", "description", "title", "token_sources", "token_type"],
    "immutable": ["credentials", "token_type"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "id": dict(type="str"),
    "credentials": dict(
        type="dict",
        options={
            "keys": dict(
                type="list",
                elements="dict",
                required=True,
                options={
                    "alg": dict(
                        type="str",
                        choices=[
                            "RS256",
                            "RS384",
                            "RS512",
                            "PS256",
                            "PS384",
                            "PS512",
                            "ES256",
                            "ES384",
                            "HS256",
                            "HS384",
                            "HS512",
                        ],
                        required=True,
                    ),
                    "crv": dict(type="str", choices=["P-256", "P-384"]),
                    "e": dict(type="str"),
                    "k": dict(type="str"),
                    "kid": dict(type="str", required=True),
                    "kty": dict(type="str", choices=["RSA", "EC", "oct"], required=True),
                    "n": dict(type="str"),
                    "x": dict(type="str"),
                    "y": dict(type="str"),
                },
                no_log=False,
            ),
        },
    ),
    "description": dict(type="str"),
    "title": dict(type="str"),
    "token_sources": dict(type="list", elements="str", no_log=False),
    "token_type": dict(type="str", choices=["JWT"]),
    "match_on": dict(type="list", elements="str", choices=["title", "token_type"], default=["title"]),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
