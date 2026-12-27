#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: r2_data_catalog
short_description: Manage Cloudflare Basin Catalog
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Turns a bucket into an Apache Iceberg catalog, so query engines can read it as tables.
  - Basin Catalog used to be called R2 Data Catalog.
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
  bucket_name:
    description:
      - The name of the bucket.
    type: str
    required: true
  credential:
    description:
      - The credential the catalog uses to maintain its tables.
      - Can't be changed on an existing object. See O(recreate).
    type: dict
    suboptions:
      token:
        description:
          - Provides the Cloudflare API token for accessing R2.
          - Needed to create or change this, because Cloudflare doesn't return it.
        type: str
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
      - Whether the catalog should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs at least one of these permissions, depending on what you manage - C(Workers R2 Data
    Catalog Write), C(Workers R2 Storage Write).
seealso:
  - name: Cloudflare documentation for Basin Catalog
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/basin-catalog/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Turn the analytics bucket into a catalog
  talorh.cloudflare.r2_data_catalog:
    account_id: Example Bank
    bucket_name: example-analytics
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
        - Use this to identify the account.
      returned: when Cloudflare returns it
      type: str
    bucket:
      description:
        - Specifies the associated R2 bucket name.
      returned: when Cloudflare returns it
      type: str
    catalog_uri:
      description:
        - Specifies the Iceberg REST catalog URI that clients use to connect to the catalog.
      returned: when Cloudflare returns it
      type: str
      sample: https://catalog.cloudflarestorage.com/account123/my-bucket
    credential:
      description:
        - The credential the catalog uses to maintain its tables.
      returned: when Cloudflare returns it
      type: dict
      contains:
        token:
          description:
            - Provides the Cloudflare API token for accessing R2.
          returned: when Cloudflare returns it
          type: str
    credential_status:
      description:
        - Shows the credential configuration status.
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - Use this to uniquely identify the activated catalog.
      returned: when Cloudflare returns it
      type: str
      sample: 550e8400-e29b-41d4-a716-446655440000
    jurisdiction:
      description:
        - Specifies the data-locality jurisdiction of the catalog. The first enable sets it, and it cannot
          change. Currently always V(default).
      returned: when Cloudflare returns it
      type: str
    maintenance_config:
      description:
        - Configures maintenance for the catalog.
      returned: when Cloudflare returns it
      type: dict
      contains:
        compaction:
          description:
            - Configures compaction for catalog maintenance.
          returned: when Cloudflare returns it
          type: dict
          contains:
            state:
              description:
                - Specifies the state of maintenance operations.
              returned: when Cloudflare returns it
              type: str
            target_size_mb:
              description:
                - Sets the target file size for compaction in megabytes. Defaults to "128".
              returned: when Cloudflare returns it
              type: str
        interval:
          description:
            - Scheduling interval between normal table maintenance runs.
          returned: when Cloudflare returns it
          type: str
        snapshot_expiration:
          description:
            - Configures snapshot expiration settings.
          returned: when Cloudflare returns it
          type: dict
          contains:
            max_snapshot_age:
              description:
                - 'Specifies the maximum age for snapshots. The system deletes snapshots older than this age.
                  Format: where unit is d (days), h (hours), m (minutes), or s (seconds). Examples: "7d" (7
                  days), "48h" (48 hours), "2880m" (2,880 minutes). Defaults to "7d".'
              returned: when Cloudflare returns it
              type: str
            min_snapshots_to_keep:
              description:
                - Specifies the minimum number of snapshots to retain. Defaults to 100.
              returned: when Cloudflare returns it
              type: int
            state:
              description:
                - Specifies the state of maintenance operations.
              returned: when Cloudflare returns it
              type: str
    name:
      description:
        - Specifies the catalog name (generated from account and bucket name).
      returned: when Cloudflare returns it
      type: str
      sample: account123_my-bucket
    status:
      description:
        - Indicates the status of the catalog.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "r2_data_catalog",
    "fields": {"credential": {"hidden": True, "fields": {"token": {"secret": True, "needed": True}}}},
    "create": ["POST", "/accounts/{account_id}/basin-catalog/{bucket_name}/enable"],
    "read": ["GET", "/accounts/{account_id}/basin-catalog/{bucket_name}"],
    "delete": ["POST", "/accounts/{account_id}/basin-catalog/{bucket_name}/disable"],
    "immutable": ["credential"],
    "dead": {"status": ["inactive"]},
    "missing": [40401],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "bucket_name": dict(type="str", required=True),
    "credential": dict(
        type="dict",
        options={
            "token": dict(type="str", no_log=True),
        },
    ),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
