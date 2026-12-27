#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: pipeline_stream
short_description: Manage Cloudflare Pipelines streams
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Accepts events from Workers or over HTTP and keeps them for a pipeline to read.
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
      - The ID of an existing stream.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  format:
    description:
      - Defines the data format of the events.
      - Can't be changed on an existing object. See O(recreate).
    type: dict
    suboptions:
      compression:
        description:
          - The compression.
        type: str
        choices:
          - uncompressed
          - snappy
          - gzip
          - zstd
          - lz4
      decimal_encoding:
        description:
          - The decimal encoding.
        type: str
        choices:
          - number
          - string
          - bytes
      row_group_bytes:
        description:
          - The row group bytes.
        type: int
      timestamp_format:
        description:
          - The timestamp format.
        type: str
        choices:
          - rfc3339
          - unix_millis
      type:
        description:
          - The type.
        type: str
        choices:
          - json
          - parquet
        required: true
      unstructured:
        description:
          - The unstructured.
        type: bool
  http:
    description:
      - The HTTP.
    type: dict
    suboptions:
      authentication:
        description:
          - Whether senders need an API token. Cloudflare turns this off when HTTP is off.
        type: bool
        required: true
      cors:
        description:
          - Specifies the CORS options for the HTTP endpoint.
        type: dict
        suboptions:
          origins:
            description:
              - The origins.
            type: list
            elements: str
      enabled:
        description:
          - Indicates that the HTTP endpoint is enabled.
        type: bool
        required: true
  name:
    description:
      - The name of the stream. Use letters, numbers and underscores.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  schema:
    description:
      - Defines the schema of the events in the data stream.
      - Can't be changed on an existing object. See O(recreate).
    type: dict
    suboptions:
      fields:
        description:
          - The fields.
        type: list
        elements: dict
        suboptions:
          metadata_key:
            description:
              - The metadata key.
            type: str
          name:
            description:
              - The name.
            type: str
          required:
            description:
              - The required.
            type: bool
          sql_name:
            description:
              - The SQL name.
            type: str
          type:
            description:
              - The type.
            type: str
            choices:
              - int32
              - int64
              - float32
              - float64
              - bool
              - string
              - binary
              - timestamp
              - json
            required: true
          unit:
            description:
              - The unit.
            type: str
            choices:
              - second
              - millisecond
              - microsecond
              - nanosecond
      inferred:
        description:
          - The inferred.
        type: bool
  worker_binding:
    description:
      - The worker binding.
    type: dict
    suboptions:
      enabled:
        description:
          - Indicates that the worker binding is enabled.
        type: bool
        required: true
  match_on:
    description:
      - The options that identify an existing stream when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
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
      - Whether the stream should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Pipelines Write) permission.
seealso:
  - name: Cloudflare documentation for Pipelines streams
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/basin-pipelines/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Accept click events
  talorh.cloudflare.pipeline_stream:
    account_id: Example Bank
    name: clicks
    http:
      enabled: true
      authentication: true
    worker_binding:
      enabled: true
    schema:
      fields:
        - name: url
          type: string
          required: true
        - name: clicked_at
          type: timestamp
          unit: millisecond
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
        - Specifies the public ID of the account.
      returned: when Cloudflare returns it
      type: str
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
    endpoint:
      description:
        - Indicates the endpoint URL of this stream.
      returned: when Cloudflare returns it
      type: str
      sample: https://01234567890123457689012345678901.ingest.cloudflare.com/v1
    format:
      description:
        - Defines the data format of the events.
      returned: when Cloudflare returns it
      type: dict
      contains:
        compression:
          description:
            - The compression.
          returned: when Cloudflare returns it
          type: str
        decimal_encoding:
          description:
            - The decimal encoding.
          returned: when Cloudflare returns it
          type: str
        row_group_bytes:
          description:
            - The row group bytes.
          returned: when Cloudflare returns it
          type: int
        timestamp_format:
          description:
            - The timestamp format.
          returned: when Cloudflare returns it
          type: str
        type:
          description:
            - The type.
          returned: when Cloudflare returns it
          type: str
        unstructured:
          description:
            - The unstructured.
          returned: when Cloudflare returns it
          type: bool
    http:
      description:
        - The HTTP.
      returned: when Cloudflare returns it
      type: dict
      contains:
        authentication:
          description:
            - Whether senders need an API token. Cloudflare turns this off when HTTP is off.
          returned: when Cloudflare returns it
          type: bool
        cors:
          description:
            - Specifies the CORS options for the HTTP endpoint.
          returned: when Cloudflare returns it
          type: dict
          contains:
            origins:
              description:
                - The origins.
              returned: when Cloudflare returns it
              type: list
              elements: str
        enabled:
          description:
            - Indicates that the HTTP endpoint is enabled.
          returned: when Cloudflare returns it
          type: bool
    id:
      description:
        - Indicates a unique identifier for this stream.
      returned: when Cloudflare returns it
      type: str
      sample: 01234567890123457689012345678901
    modified_at:
      description:
        - The modified at.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name of the stream. Use letters, numbers and underscores.
      returned: when Cloudflare returns it
      type: str
      sample: my_stream
    schema:
      description:
        - Defines the schema of the events in the data stream.
      returned: when Cloudflare returns it
      type: dict
      contains:
        fields:
          description:
            - The fields.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            metadata_key:
              description:
                - The metadata key.
              returned: when Cloudflare returns it
              type: str
            name:
              description:
                - The name.
              returned: when Cloudflare returns it
              type: str
            required:
              description:
                - The required.
              returned: when Cloudflare returns it
              type: bool
            sql_name:
              description:
                - The SQL name.
              returned: when Cloudflare returns it
              type: str
            type:
              description:
                - The type.
              returned: when Cloudflare returns it
              type: str
            unit:
              description:
                - The unit.
              returned: when Cloudflare returns it
              type: str
        inferred:
          description:
            - The inferred.
          returned: when Cloudflare returns it
          type: bool
    version:
      description:
        - Indicates the current version of this stream.
      returned: when Cloudflare returns it
      type: int
      sample: 3
    worker_binding:
      description:
        - The worker binding.
      returned: when Cloudflare returns it
      type: dict
      contains:
        enabled:
          description:
            - Indicates that the worker binding is enabled.
          returned: when Cloudflare returns it
          type: bool
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "pipeline_stream",
    "fields": {
        "format": {
            "fields": {
                "compression": {"nocase": True},
                "decimal_encoding": {"nocase": True},
                "row_group_bytes": {},
                "timestamp_format": {"nocase": True},
                "type": {"nocase": True},
                "unstructured": {},
            }
        },
        "http": {"fields": {"authentication": {}, "cors": {"fields": {"origins": {}}}, "enabled": {}}},
        "name": {},
        "schema": {
            "fields": {
                "fields": {
                    "fields": {
                        "metadata_key": {},
                        "name": {},
                        "required": {},
                        "sql_name": {},
                        "type": {"nocase": True},
                        "unit": {"nocase": True},
                    }
                },
                "inferred": {},
            }
        },
        "worker_binding": {"fields": {"enabled": {}}},
    },
    "create": ["POST", "/accounts/{account_id}/pipelines/v1/streams"],
    "read": ["GET", "/accounts/{account_id}/pipelines/v1/streams/{id}"],
    "update": ["PATCH", "/accounts/{account_id}/pipelines/v1/streams/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/pipelines/v1/streams/{id}"],
    "list": "/accounts/{account_id}/pipelines/v1/streams",
    "match": ["name"],
    "query": {"name": "name"},
    "required": ["name"],
    "immutable": ["format", "name", "schema"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "format": dict(
        type="dict",
        options={
            "compression": dict(type="str", choices=["uncompressed", "snappy", "gzip", "zstd", "lz4"]),
            "decimal_encoding": dict(type="str", choices=["number", "string", "bytes"]),
            "row_group_bytes": dict(type="int"),
            "timestamp_format": dict(type="str", choices=["rfc3339", "unix_millis"]),
            "type": dict(type="str", choices=["json", "parquet"], required=True),
            "unstructured": dict(type="bool"),
        },
    ),
    "http": dict(
        type="dict",
        options={
            "authentication": dict(type="bool", required=True),
            "cors": dict(
                type="dict",
                options={
                    "origins": dict(type="list", elements="str"),
                },
            ),
            "enabled": dict(type="bool", required=True),
        },
    ),
    "name": dict(type="str"),
    "schema": dict(
        type="dict",
        options={
            "fields": dict(
                type="list",
                elements="dict",
                options={
                    "metadata_key": dict(type="str", no_log=False),
                    "name": dict(type="str"),
                    "required": dict(type="bool"),
                    "sql_name": dict(type="str"),
                    "type": dict(
                        type="str",
                        choices=[
                            "int32",
                            "int64",
                            "float32",
                            "float64",
                            "bool",
                            "string",
                            "binary",
                            "timestamp",
                            "json",
                        ],
                        required=True,
                    ),
                    "unit": dict(type="str", choices=["second", "millisecond", "microsecond", "nanosecond"]),
                },
            ),
            "inferred": dict(type="bool"),
        },
    ),
    "worker_binding": dict(
        type="dict",
        options={
            "enabled": dict(type="bool", required=True),
        },
    ),
    "match_on": dict(type="list", elements="str", choices=["name"], default=["name"]),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
