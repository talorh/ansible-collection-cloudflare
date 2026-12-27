#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: pipeline_sink
short_description: Manage Cloudflare Pipelines sinks
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Chooses the bucket or catalog a pipeline writes to.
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
      - The ID of an existing sink.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  config:
    description:
      - Defines the configuration of the R2 Sink.
      - Can't be changed on an existing object. See O(recreate).
    type: dict
    suboptions:
      account_id:
        description:
          - Cloudflare Account ID for the bucket.
          - Cloudflare Account ID.
        type: str
        required: true
      bucket:
        description:
          - R2 Bucket to write to.
          - The R2 Bucket that hosts this catalog.
        type: str
        required: true
      credentials:
        description:
          - The credentials.
        type: dict
        suboptions:
          access_key_id:
            description:
              - Cloudflare Account ID for the bucket.
            type: str
            required: true
          secret_access_key:
            description:
              - Cloudflare Account ID for the bucket.
              - Needed to create or change this, because Cloudflare doesn't return it.
            type: str
      file_naming:
        description:
          - Controls filename prefix/suffix and strategy.
        type: dict
        suboptions:
          prefix:
            description:
              - The prefix to use in file name. i.e prefix-.parquet.
            type: str
          strategy:
            description:
              - Filename generation strategy.
            type: str
            choices:
              - serial
              - uuid
              - uuid_v7
              - ulid
          suffix:
            description:
              - This will overwrite the default file suffix. i.e .parquet, use with caution.
            type: str
      jurisdiction:
        description:
          - Jurisdiction this bucket is hosted in.
        type: str
      namespace:
        description:
          - Table namespace.
        type: str
      partitioning:
        description:
          - Data-layout partitioning for sinks.
        type: dict
        suboptions:
          time_pattern:
            description:
              - The pattern of the date string.
            type: str
      path:
        description:
          - Subpath within the bucket to write to.
        type: str
      rolling_policy:
        description:
          - Rolling policy for file sinks (when & why to close a file and open a new one).
        type: dict
        suboptions:
          file_size_bytes:
            description:
              - Files will be rolled after reaching this number of bytes.
            type: int
          inactivity_seconds:
            description:
              - Number of seconds of inactivity to wait before rolling over to a new file.
            type: int
          interval_seconds:
            description:
              - Number of seconds to wait before rolling over to a new file.
            type: int
      table_name:
        description:
          - Table name.
        type: str
      token:
        description:
          - Authentication token.
        type: str
  format:
    description:
      - Defines the output data format of a sink.
      - Can't be changed on an existing object. See O(recreate).
    type: dict
    suboptions:
      compression:
        description:
          - 'For V(type: json): Specifies the compression applied to JSON sink output.'
        type: str
        choices:
          - uncompressed
          - gzip
          - snappy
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
  name:
    description:
      - The name of the sink. Use letters, numbers and underscores.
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
  type:
    description:
      - Specifies the type of sink.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - r2
      - r2_data_catalog
      - basin_catalog
  match_on:
    description:
      - The options that identify an existing sink when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
      - type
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
      - Whether the sink should exist.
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
  - name: Cloudflare documentation for Pipelines sinks
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/basin-pipelines/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Write events to a bucket as Parquet files
  talorh.cloudflare.pipeline_sink:
    account_id: Example Bank
    name: clicks_bucket
    type: r2
    format:
      type: parquet
      compression: zstd
    config:
      account_id: 01a7362d577a6c3019a474fd6f485823
      bucket: example-analytics
      path: clicks/
      credentials:
        access_key_id: '{{ vault_r2_access_key_id }}'
        secret_access_key: '{{ vault_r2_secret_access_key }}'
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
    config:
      description:
        - Defines the configuration of the R2 Sink.
      returned: when Cloudflare returns it
      type: dict
      contains:
        account_id:
          description:
            - Cloudflare Account ID for the bucket.
            - Cloudflare Account ID.
          returned: when Cloudflare returns it
          type: str
        bucket:
          description:
            - R2 Bucket to write to.
            - The R2 Bucket that hosts this catalog.
          returned: when Cloudflare returns it
          type: str
        credentials:
          description:
            - The credentials.
          returned: when Cloudflare returns it
          type: dict
          contains:
            access_key_id:
              description:
                - Cloudflare Account ID for the bucket.
              returned: when Cloudflare returns it
              type: str
            secret_access_key:
              description:
                - Cloudflare Account ID for the bucket.
              returned: when Cloudflare returns it
              type: str
        file_naming:
          description:
            - Controls filename prefix/suffix and strategy.
          returned: when Cloudflare returns it
          type: dict
          contains:
            prefix:
              description:
                - The prefix to use in file name. i.e prefix-.parquet.
              returned: when Cloudflare returns it
              type: str
            strategy:
              description:
                - Filename generation strategy.
              returned: when Cloudflare returns it
              type: str
            suffix:
              description:
                - This will overwrite the default file suffix. i.e .parquet, use with caution.
              returned: when Cloudflare returns it
              type: str
        jurisdiction:
          description:
            - Jurisdiction this bucket is hosted in.
          returned: when Cloudflare returns it
          type: str
        namespace:
          description:
            - Table namespace.
          returned: when Cloudflare returns it
          type: str
        partitioning:
          description:
            - Data-layout partitioning for sinks.
          returned: when Cloudflare returns it
          type: dict
          contains:
            time_pattern:
              description:
                - The pattern of the date string.
              returned: when Cloudflare returns it
              type: str
        path:
          description:
            - Subpath within the bucket to write to.
          returned: when Cloudflare returns it
          type: str
        rolling_policy:
          description:
            - Rolling policy for file sinks (when & why to close a file and open a new one).
          returned: when Cloudflare returns it
          type: dict
          contains:
            file_size_bytes:
              description:
                - Files will be rolled after reaching this number of bytes.
              returned: when Cloudflare returns it
              type: int
            inactivity_seconds:
              description:
                - Number of seconds of inactivity to wait before rolling over to a new file.
              returned: when Cloudflare returns it
              type: int
            interval_seconds:
              description:
                - Number of seconds to wait before rolling over to a new file.
              returned: when Cloudflare returns it
              type: int
        table_name:
          description:
            - Table name.
          returned: when Cloudflare returns it
          type: str
        token:
          description:
            - Authentication token.
          returned: when Cloudflare returns it
          type: str
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
    format:
      description:
        - Defines the output data format of a sink.
      returned: when Cloudflare returns it
      type: dict
      contains:
        compression:
          description:
            - 'For V(type: json): Specifies the compression applied to JSON sink output.'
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
    id:
      description:
        - Indicates a unique identifier for this sink.
      returned: when Cloudflare returns it
      type: str
      sample: 01234567890123457689012345678901
    latest:
      description:
        - Indicates the latest version of this sink.
      returned: when Cloudflare returns it
      type: int
    modified_at:
      description:
        - The modified at.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name of the sink. Use letters, numbers and underscores.
      returned: when Cloudflare returns it
      type: str
      sample: my_sink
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
    type:
      description:
        - Specifies the type of sink.
      returned: when Cloudflare returns it
      type: str
      sample: r2
    used_by:
      description:
        - Lists the pipelines that use this sink. Omitted when no pipeline uses it.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        href:
          description:
            - Indicates the API URL of the pipeline.
          returned: when Cloudflare returns it
          type: str
        id:
          description:
            - Indicates the unique identifier of the pipeline.
          returned: when Cloudflare returns it
          type: str
        type:
          description:
            - Indicates the type of resource using this sink.
          returned: when Cloudflare returns it
          type: str
    version:
      description:
        - Indicates the version of this sink.
      returned: when Cloudflare returns it
      type: int
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "pipeline_sink",
    "fields": {
        "config": {
            "fields": {
                "account_id": {},
                "bucket": {},
                "credentials": {
                    "hidden": True,
                    "fields": {"access_key_id": {}, "secret_access_key": {"secret": True, "needed": True}},
                },
                "file_naming": {"fields": {"prefix": {}, "strategy": {"nocase": True}, "suffix": {}}},
                "jurisdiction": {},
                "namespace": {},
                "partitioning": {"fields": {"time_pattern": {}}},
                "path": {},
                "rolling_policy": {"fields": {"file_size_bytes": {}, "inactivity_seconds": {}, "interval_seconds": {}}},
                "table_name": {},
                "token": {"secret": True},
            }
        },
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
        "type": {"nocase": True},
    },
    "create": ["POST", "/accounts/{account_id}/pipelines/v1/sinks"],
    "read": ["GET", "/accounts/{account_id}/pipelines/v1/sinks/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/pipelines/v1/sinks/{id}"],
    "list": "/accounts/{account_id}/pipelines/v1/sinks",
    "match": ["name"],
    "query": {"name": "name"},
    "required": ["name", "type"],
    "immutable": ["config", "format", "name", "schema", "type"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "config": dict(
        type="dict",
        options={
            "account_id": dict(type="str", required=True),
            "bucket": dict(type="str", required=True),
            "credentials": dict(
                type="dict",
                options={
                    "access_key_id": dict(type="str", required=True, no_log=False),
                    "secret_access_key": dict(type="str", no_log=True),
                },
            ),
            "file_naming": dict(
                type="dict",
                options={
                    "prefix": dict(type="str"),
                    "strategy": dict(type="str", choices=["serial", "uuid", "uuid_v7", "ulid"]),
                    "suffix": dict(type="str"),
                },
            ),
            "jurisdiction": dict(type="str"),
            "namespace": dict(type="str"),
            "partitioning": dict(
                type="dict",
                options={
                    "time_pattern": dict(type="str"),
                },
            ),
            "path": dict(type="str"),
            "rolling_policy": dict(
                type="dict",
                options={
                    "file_size_bytes": dict(type="int"),
                    "inactivity_seconds": dict(type="int"),
                    "interval_seconds": dict(type="int"),
                },
            ),
            "table_name": dict(type="str"),
            "token": dict(type="str", no_log=True),
        },
    ),
    "format": dict(
        type="dict",
        options={
            "compression": dict(type="str", choices=["uncompressed", "gzip", "snappy", "zstd", "lz4"]),
            "decimal_encoding": dict(type="str", choices=["number", "string", "bytes"]),
            "row_group_bytes": dict(type="int"),
            "timestamp_format": dict(type="str", choices=["rfc3339", "unix_millis"]),
            "type": dict(type="str", choices=["json", "parquet"], required=True),
            "unstructured": dict(type="bool"),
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
    "type": dict(type="str", choices=["r2", "r2_data_catalog", "basin_catalog"]),
    "match_on": dict(type="list", elements="str", choices=["name", "type"], default=["name"]),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
