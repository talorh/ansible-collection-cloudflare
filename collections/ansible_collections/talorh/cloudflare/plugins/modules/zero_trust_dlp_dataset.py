#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_dlp_dataset
short_description: Manage Cloudflare DLP datasets
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates datasets, which look for exact values such as your customer numbers.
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
      - The ID of an existing DLP dataset.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  case_sensitive:
    description:
      - Whether capital letters matter.
    type: bool
  description:
    description:
      - The description of the dataset.
    type: str
  encoding_version:
    description:
      - How the values are encoded, which is V(0) or V(1). A dataset with several columns needs V(1).
      - Can't be changed on an existing object. See O(recreate).
    type: int
  name:
    description:
      - The name of the dataset.
      - Required when the object doesn't exist yet.
    type: str
  secret:
    description:
      - Whether the values are hashed before they are uploaded, so Cloudflare never sees them. Use V(true) for
        exact data match and V(false) for a custom word list.
      - Can't be changed on an existing object. See O(recreate).
    type: bool
  match_on:
    description:
      - The options that identify an existing DLP dataset when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - encoding_version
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
      - Whether the DLP dataset should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - This module creates the dataset, and doesn't upload its values. Upload them with the dashboard or
    Cloudflare's command-line uploader.
  - The API token needs the C(Zero Trust Write) permission.
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for DLP datasets
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/data-loss-prevention/detection-entries/configure-detection-entries/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Create a dataset for customer numbers
  talorh.cloudflare.zero_trust_dlp_dataset:
    account_id: Example Bank
    name: Customer numbers
    secret: true
    description: Exported every night from the CRM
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
    case_sensitive:
      description:
        - Whether capital letters matter.
      returned: when Cloudflare returns it
      type: bool
    columns:
      description:
        - The columns.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        entry_id:
          description:
            - The entry ID.
          returned: when Cloudflare returns it
          type: str
        header_name:
          description:
            - The header name.
          returned: when Cloudflare returns it
          type: str
        num_cells:
          description:
            - The num cells.
          returned: when Cloudflare returns it
          type: int
        upload_status:
          description:
            - The upload status.
          returned: when Cloudflare returns it
          type: str
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
    dataset:
      description:
        - The dataset.
      returned: when Cloudflare returns it
      type: dict
      contains:
        case_sensitive:
          description:
            - The case sensitive.
          returned: when Cloudflare returns it
          type: bool
        columns:
          description:
            - The columns.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            entry_id:
              description:
                - The entry ID.
              returned: when Cloudflare returns it
              type: str
            header_name:
              description:
                - The header name.
              returned: when Cloudflare returns it
              type: str
            num_cells:
              description:
                - The num cells.
              returned: when Cloudflare returns it
              type: int
            upload_status:
              description:
                - The upload status.
              returned: when Cloudflare returns it
              type: str
        created_at:
          description:
            - The created at.
          returned: when Cloudflare returns it
          type: str
        description:
          description:
            - The description of the dataset.
          returned: when Cloudflare returns it
          type: str
        encoding_version:
          description:
            - The encoding version.
          returned: when Cloudflare returns it
          type: int
        id:
          description:
            - The ID.
          returned: when Cloudflare returns it
          type: str
        name:
          description:
            - The name.
          returned: when Cloudflare returns it
          type: str
        num_cells:
          description:
            - The num cells.
          returned: when Cloudflare returns it
          type: int
        secret:
          description:
            - The secret.
          returned: when Cloudflare returns it
          type: bool
        status:
          description:
            - The status.
          returned: when Cloudflare returns it
          type: str
        updated_at:
          description:
            - Stores when the dataset was last updated.
            - This includes name or description changes as well as uploads.
          returned: when Cloudflare returns it
          type: str
        uploads:
          description:
            - The uploads.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            num_cells:
              description:
                - The num cells.
              returned: when Cloudflare returns it
              type: int
            status:
              description:
                - The status.
              returned: when Cloudflare returns it
              type: str
            version:
              description:
                - The version.
              returned: when Cloudflare returns it
              type: int
    description:
      description:
        - The description of the dataset.
      returned: when Cloudflare returns it
      type: str
    encoding_version:
      description:
        - How the values are encoded, which is V(0) or V(1). A dataset with several columns needs V(1).
      returned: when Cloudflare returns it
      type: int
    id:
      description:
        - The ID.
      returned: when Cloudflare returns it
      type: str
    max_cells:
      description:
        - The max cells.
      returned: when Cloudflare returns it
      type: int
    name:
      description:
        - The name of the dataset.
      returned: when Cloudflare returns it
      type: str
    num_cells:
      description:
        - The num cells.
      returned: when Cloudflare returns it
      type: int
    secret:
      description:
        - Whether the values are hashed before they are uploaded, so Cloudflare never sees them. Use V(true)
          for exact data match and V(false) for a custom word list.
      returned: when Cloudflare returns it
      type: bool
    status:
      description:
        - The status.
      returned: when Cloudflare returns it
      type: str
    updated_at:
      description:
        - Stores when the dataset was last updated.
        - This includes name or description changes as well as uploads.
      returned: when Cloudflare returns it
      type: str
    uploads:
      description:
        - The uploads.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        num_cells:
          description:
            - The num cells.
          returned: when Cloudflare returns it
          type: int
        status:
          description:
            - The status.
          returned: when Cloudflare returns it
          type: str
        version:
          description:
            - The version.
          returned: when Cloudflare returns it
          type: int
    version:
      description:
        - The version to use when uploading the dataset.
      returned: when Cloudflare returns it
      type: int
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_dlp_dataset",
    "fields": {"case_sensitive": {}, "description": {}, "encoding_version": {}, "name": {}, "secret": {}},
    "create": ["POST", "/accounts/{account_id}/dlp/datasets"],
    "read": ["GET", "/accounts/{account_id}/dlp/datasets/{id}"],
    "update": ["PUT", "/accounts/{account_id}/dlp/datasets/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/dlp/datasets/{id}"],
    "list": "/accounts/{account_id}/dlp/datasets",
    "match": ["name"],
    "required": ["name"],
    "immutable": ["encoding_version", "secret"],
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "case_sensitive": dict(type="bool"),
    "description": dict(type="str"),
    "encoding_version": dict(type="int"),
    "name": dict(type="str"),
    "secret": dict(type="bool"),
    "match_on": dict(type="list", elements="str", choices=["encoding_version", "name"], default=["name"]),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
