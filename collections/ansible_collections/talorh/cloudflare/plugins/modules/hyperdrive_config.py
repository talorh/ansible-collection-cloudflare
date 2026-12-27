#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: hyperdrive_config
short_description: Manage Cloudflare Hyperdrive configurations
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Speeds up connections from Workers to a PostgreSQL or MySQL database you already have.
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
      - The ID of an existing Hyperdrive configuration.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  caching:
    description:
      - The caching.
    type: dict
    suboptions:
      disabled:
        description:
          - The disabled.
        type: bool
      max_age:
        description:
          - Specify the maximum duration (in seconds) items should persist in the cache. Defaults to 60
            seconds if not specified.
        type: int
      stale_while_revalidate:
        description:
          - Specify the number of seconds the cache may serve a stale response. Defaults to 15 seconds if not
            specified.
        type: int
  integration:
    description:
      - Selects a PlanetScale database and provisions credentials managed by Cloudflare when creating a
        Hyperdrive configuration. The Cloudflare account must already be linked to PlanetScale in the
        Hyperdrive dashboard. The selection is returned as read-only metadata and cannot be changed with
        replace or update operations.
    type: str
  mtls:
    description:
      - MTLS configuration for the origin connection. Cannot be used with VPC Service origins; TLS must be
        managed on the VPC Service.
    type: dict
    suboptions:
      ca_certificate_id:
        description:
          - Define CA certificate ID obtained after uploading CA cert.
          - You can use a name in place of an ID.
        type: str
      mtls_certificate_id:
        description:
          - Define mTLS certificate ID obtained after uploading client cert.
          - You can use a name in place of an ID.
        type: str
      sslmode:
        description:
          - PostgreSQL accepts V(require), V(verify-ca), and V(verify-full). MySQL accepts V(REQUIRED),
            V(VERIFY_CA), and V(VERIFY_IDENTITY). The verify modes require a CA certificate; the require modes
            cannot be used with a CA certificate.
        type: str
  name:
    description:
      - The name of the configuration.
      - Required when the object doesn't exist yet.
    type: str
  origin:
    description:
      - Combines database connection fields with exactly one supported network location.
    type: dict
    suboptions:
      access_client_id:
        description:
          - The client ID of the Access service token for a database behind a tunnel.
        type: str
      access_client_secret:
        description:
          - The client secret of the Access service token.
        type: str
      database:
        description:
          - Set the name of your origin database.
        type: str
        required: true
      host:
        description:
          - Defines the publicly reachable hostname or IP of your origin database. Private, loopback, and
            link-local IP addresses are not allowed.
          - Defines the host (hostname or IP) of your origin database.
        type: str
      password:
        description:
          - The password. Cloudflare never returns it.
          - Needed to create or change this, because Cloudflare doesn't return it.
        type: str
      port:
        description:
          - Defines the port of your origin database. Defaults to 5432 for PostgreSQL or 3306 for MySQL if not
            specified.
          - Between 1 and 65535.
        type: int
      scheme:
        description:
          - Specifies the URL scheme used to connect to your origin database.
        type: str
        choices:
          - postgres
          - postgresql
          - mysql
        required: true
      service_id:
        description:
          - The identifier of the Workers VPC Service to connect through. Hyperdrive will egress through the
            specified VPC Service to reach the origin database.
        type: str
      user:
        description:
          - Set the user of your origin database.
        type: str
        required: true
  origin_connection_limit:
    description:
      - The (soft) maximum number of connections the Hyperdrive is allowed to make to the origin database.
      - 'Maximum allowed: 20 for free tier accounts, 100 for paid tier accounts. If not specified, defaults to
        20 for free tier and 60 for paid tier. Certain Cloudflare-managed origins may be permitted a higher
        limit. Contact Cloudflare if you need a higher limit.'
    type: int
  match_on:
    description:
      - The options that identify an existing Hyperdrive configuration when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
      - origin_connection_limit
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
      - Whether the Hyperdrive configuration should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - Cloudflare connects to the database before it saves the configuration, so the database must be reachable.
  - The API token needs the C(Hyperdrive Write) permission.
seealso:
  - name: Cloudflare documentation for Hyperdrive configurations
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/hyperdrive/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Connect to the orders database
  talorh.cloudflare.hyperdrive_config:
    account_id: Example Bank
    name: orders-db
    origin:
      scheme: postgres
      host: orders-db.example.com
      port: 5432
      database: orders
      user: worker
      password: '{{ vault_orders_db_password }}'
    caching:
      disabled: false
      max_age: 60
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
        - Define configurations using a unique string identifier.
      returned: when Cloudflare returns it
      type: str
    caching:
      description:
        - The caching.
      returned: when Cloudflare returns it
      type: dict
      contains:
        disabled:
          description:
            - The disabled.
          returned: when Cloudflare returns it
          type: bool
        max_age:
          description:
            - Specify the maximum duration (in seconds) items should persist in the cache. Defaults to 60
              seconds if not specified.
          returned: when Cloudflare returns it
          type: int
        stale_while_revalidate:
          description:
            - Specify the number of seconds the cache may serve a stale response. Defaults to 15 seconds if
              not specified.
          returned: when Cloudflare returns it
          type: int
    created_on:
      description:
        - Defines the creation time of the Hyperdrive configuration.
      returned: when Cloudflare returns it
      type: str
      sample: '2017-01-01T00:00:00Z'
    id:
      description:
        - Define configurations using a unique string identifier.
      returned: when Cloudflare returns it
      type: str
      sample: 023e105f4ecef8ad9ca31a8372d0c353
    integration:
      description:
        - Selects a PlanetScale database and provisions credentials managed by Cloudflare when creating a
          Hyperdrive configuration. The Cloudflare account must already be linked to PlanetScale in the
          Hyperdrive dashboard. The selection is returned as read-only metadata and cannot be changed with
          replace or update operations.
      returned: when Cloudflare returns it
      type: str
    modified_on:
      description:
        - Defines the last modified time of the Hyperdrive configuration.
      returned: when Cloudflare returns it
      type: str
      sample: '2017-01-01T00:00:00Z'
    mtls:
      description:
        - MTLS configuration for the origin connection. Cannot be used with VPC Service origins; TLS must be
          managed on the VPC Service.
      returned: when Cloudflare returns it
      type: dict
      contains:
        ca_certificate_id:
          description:
            - Define CA certificate ID obtained after uploading CA cert.
          returned: when Cloudflare returns it
          type: str
        mtls_certificate_id:
          description:
            - Define mTLS certificate ID obtained after uploading client cert.
          returned: when Cloudflare returns it
          type: str
        sslmode:
          description:
            - PostgreSQL accepts V(require), V(verify-ca), and V(verify-full). MySQL accepts V(REQUIRED),
              V(VERIFY_CA), and V(VERIFY_IDENTITY). The verify modes require a CA certificate; the require
              modes cannot be used with a CA certificate.
          returned: when Cloudflare returns it
          type: str
    name:
      description:
        - The name of the configuration.
      returned: when Cloudflare returns it
      type: str
      sample: example-hyperdrive
    origin:
      description:
        - Combines database connection fields with exactly one supported network location.
      returned: when Cloudflare returns it
      type: dict
      contains:
        access_client_id:
          description:
            - The client ID of the Access service token for a database behind a tunnel.
          returned: when Cloudflare returns it
          type: str
        access_client_secret:
          description:
            - The client secret of the Access service token.
          returned: when Cloudflare returns it
          type: str
        database:
          description:
            - Set the name of your origin database.
          returned: when Cloudflare returns it
          type: str
        host:
          description:
            - Defines the publicly reachable hostname or IP of your origin database. Private, loopback, and
              link-local IP addresses are not allowed.
            - Defines the host (hostname or IP) of your origin database.
          returned: when Cloudflare returns it
          type: str
        password:
          description:
            - The password. Cloudflare never returns it.
          returned: when Cloudflare returns it
          type: str
        port:
          description:
            - Defines the port of your origin database. Defaults to 5432 for PostgreSQL or 3306 for MySQL if
              not specified.
          returned: when Cloudflare returns it
          type: int
        scheme:
          description:
            - Specifies the URL scheme used to connect to your origin database.
          returned: when Cloudflare returns it
          type: str
        service_id:
          description:
            - The identifier of the Workers VPC Service to connect through. Hyperdrive will egress through the
              specified VPC Service to reach the origin database.
          returned: when Cloudflare returns it
          type: str
        user:
          description:
            - Set the user of your origin database.
          returned: when Cloudflare returns it
          type: str
    origin_connection_limit:
      description:
        - The (soft) maximum number of connections the Hyperdrive is allowed to make to the origin database.
        - 'Maximum allowed: 20 for free tier accounts, 100 for paid tier accounts. If not specified, defaults
          to 20 for free tier and 60 for paid tier. Certain Cloudflare-managed origins may be permitted a
          higher limit. Contact Cloudflare if you need a higher limit.'
      returned: when Cloudflare returns it
      type: int
      sample: 60
    restarted_on:
      description:
        - Defines the last time the Hyperdrive connection pool was explicitly restarted via the restart
          endpoint. Omitted if the pool has never been explicitly restarted.
      returned: when Cloudflare returns it
      type: str
      sample: '2017-01-01T00:00:00Z'
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "hyperdrive_config",
    "fields": {
        "caching": {"fields": {"disabled": {}, "max_age": {}, "stale_while_revalidate": {}}},
        "integration": {"hidden": True},
        "mtls": {
            "fields": {
                "ca_certificate_id": {"ref": "mtls_certificate"},
                "mtls_certificate_id": {"ref": "mtls_certificate"},
                "sslmode": {},
            }
        },
        "name": {},
        "origin": {
            "fields": {
                "access_client_id": {},
                "access_client_secret": {"secret": True},
                "database": {},
                "host": {},
                "password": {"secret": True, "needed": True},
                "port": {},
                "scheme": {"nocase": True, "accepts": {"postgres": ["postgresql"], "postgresql": ["postgres"]}},
                "service_id": {},
                "user": {},
            }
        },
        "origin_connection_limit": {},
    },
    "create": ["POST", "/accounts/{account_id}/hyperdrive/configs"],
    "read": ["GET", "/accounts/{account_id}/hyperdrive/configs/{id}"],
    "update": ["PUT", "/accounts/{account_id}/hyperdrive/configs/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/hyperdrive/configs/{id}"],
    "list": "/accounts/{account_id}/hyperdrive/configs",
    "match": ["name"],
    "required": ["name"],
    "targets": {
        "mtls_certificate": {
            "label": "mTLS certificate",
            "list": "/accounts/{account_id}/mtls_certificates",
            "name": "name",
            "id": "id",
        }
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "caching": dict(
        type="dict",
        options={
            "disabled": dict(type="bool"),
            "max_age": dict(type="int"),
            "stale_while_revalidate": dict(type="int"),
        },
    ),
    "integration": dict(type="str"),
    "mtls": dict(
        type="dict",
        options={
            "ca_certificate_id": dict(type="str"),
            "mtls_certificate_id": dict(type="str"),
            "sslmode": dict(type="str"),
        },
    ),
    "name": dict(type="str"),
    "origin": dict(
        type="dict",
        options={
            "access_client_id": dict(type="str"),
            "access_client_secret": dict(type="str", no_log=True),
            "database": dict(type="str", required=True),
            "host": dict(type="str"),
            "password": dict(type="str", no_log=True),
            "port": dict(type="int"),
            "scheme": dict(type="str", choices=["postgres", "postgresql", "mysql"], required=True),
            "service_id": dict(type="str"),
            "user": dict(type="str", required=True),
        },
    ),
    "origin_connection_limit": dict(type="int"),
    "match_on": dict(type="list", elements="str", choices=["name", "origin_connection_limit"], default=["name"]),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
