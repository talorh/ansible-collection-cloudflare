#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: r2_bucket_sippy
short_description: Manage Cloudflare R2 incremental migration (Sippy)
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Copies objects from another storage service to R2 when somebody asks for them, so you can move without
    downtime.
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
      - The name of the R2 bucket.
    type: str
    required: true
  destination:
    description:
      - The R2 credentials to copy with.
      - Required when the object doesn't exist yet.
    type: dict
    suboptions:
      access_key_id:
        description:
          - ID of a Cloudflare API token. This is the value labelled "Access Key ID" when creating an API.
            token from the L(R2 dashboard, https://dash.cloudflare.com/?to=/:account/r2/api-tokens).
          - Sippy will use this token when writing objects to R2, so it is best to scope this token to the
            bucket you're enabling Sippy for.
        type: str
      cloud_provider:
        description:
          - The cloud provider.
        type: str
        choices:
          - r2
      secret_access_key:
        description:
          - Value of a Cloudflare API token. This is the value labelled "Secret Access Key" when creating an
            API. token from the L(R2 dashboard, https://dash.cloudflare.com/?to=/:account/r2/api-tokens).
          - Sippy will use this token when writing objects to R2, so it is best to scope this token to the
            bucket you're enabling Sippy for.
        type: str
  source:
    description:
      - Where to copy from.
      - Required when the object doesn't exist yet.
    type: dict
    suboptions:
      access_key_id:
        description:
          - 'For V(r2_bucket_sippy_provider: aws) or V(r2_bucket_sippy_provider: s3): Access Key ID of an IAM
            credential (ideally scoped to a single S3 bucket).'
        type: str
      account_key:
        description:
          - 'For V(r2_bucket_sippy_provider: azure): Access key for the Azure Storage account. Mutually
            exclusive with sasToken.'
        type: str
      account_name:
        description:
          - 'For V(r2_bucket_sippy_provider: azure): Name of the Azure Storage account.'
        type: str
      bucket:
        description:
          - 'For V(r2_bucket_sippy_provider: aws): Name of the AWS S3 bucket.'
          - 'For V(r2_bucket_sippy_provider: gcs): Name of the GCS bucket.'
        type: str
      bucket_url:
        description:
          - 'For V(r2_bucket_sippy_provider: s3): URL to the S3-compatible API of the bucket.'
        type: str
      client_email:
        description:
          - 'For V(r2_bucket_sippy_provider: gcs): Client email of an IAM credential (ideally scoped to a
            single GCS bucket).'
        type: str
      cloud_provider:
        description:
          - The cloud provider.
        type: str
        choices:
          - aws
          - gcs
          - s3
          - azure
      container:
        description:
          - 'For V(r2_bucket_sippy_provider: azure): Name of the Azure Blob Storage container.'
        type: str
      private_key:
        description:
          - 'For V(r2_bucket_sippy_provider: gcs): Private Key of an IAM credential (ideally scoped to a
            single GCS bucket).'
        type: str
      region:
        description:
          - 'For V(r2_bucket_sippy_provider: aws): AWS region containing the source S3 bucket.'
        type: str
      sas_token:
        description:
          - 'For V(r2_bucket_sippy_provider: azure): Shared Access Signature token for the Azure Storage
            account. Mutually exclusive with accountKey.'
        type: str
      secret_access_key:
        description:
          - 'For V(r2_bucket_sippy_provider: aws) or V(r2_bucket_sippy_provider: s3): Secret Access Key of an
            IAM credential (ideally scoped to a single S3 bucket).'
        type: str
  jurisdiction:
    description:
      - The jurisdiction the bucket is in.
    type: str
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
      - Whether the Sippy configuration should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Workers R2 Storage Write) permission.
seealso:
  - name: Cloudflare documentation for R2 incremental migration (Sippy)
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/r2/data-migration/sippy/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Copy from S3 as objects are requested
  talorh.cloudflare.r2_bucket_sippy:
    account_id: Example Bank
    bucket_name: example-images
    source:
      cloud_provider: aws
      bucket: example-images-old
      region: ap-southeast-2
      access_key_id: '{{ vault_aws_access_key_id }}'
      secret_access_key: '{{ vault_aws_secret_access_key }}'
    destination:
      cloud_provider: r2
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
        - Cloudflare account ID that owns the R2 resource.
      returned: when Cloudflare returns it
      type: str
    destination:
      description:
        - The R2 credentials to copy with.
      returned: when Cloudflare returns it
      type: dict
      contains:
        access_key_id:
          description:
            - ID of a Cloudflare API token. This is the value labelled "Access Key ID" when creating an API.
              token from the L(R2 dashboard, https://dash.cloudflare.com/?to=/:account/r2/api-tokens).
            - Sippy will use this token when writing objects to R2, so it is best to scope this token to the
              bucket you're enabling Sippy for.
          returned: when Cloudflare returns it
          type: str
        cloud_provider:
          description:
            - The cloud provider.
          returned: when Cloudflare returns it
          type: str
        secret_access_key:
          description:
            - Value of a Cloudflare API token. This is the value labelled "Secret Access Key" when creating an
              API. token from the L(R2 dashboard, https://dash.cloudflare.com/?to=/:account/r2/api-tokens).
            - Sippy will use this token when writing objects to R2, so it is best to scope this token to the
              bucket you're enabling Sippy for.
          returned: when Cloudflare returns it
          type: str
    enabled:
      description:
        - State of Sippy for this bucket.
      returned: when Cloudflare returns it
      type: bool
    source:
      description:
        - Where to copy from.
      returned: when Cloudflare returns it
      type: dict
      contains:
        access_key_id:
          description:
            - 'For V(r2_bucket_sippy_provider: aws) or V(r2_bucket_sippy_provider: s3): Access Key ID of an
              IAM credential (ideally scoped to a single S3 bucket).'
          returned: when Cloudflare returns it
          type: str
        account_key:
          description:
            - 'For V(r2_bucket_sippy_provider: azure): Access key for the Azure Storage account. Mutually
              exclusive with sasToken.'
          returned: when Cloudflare returns it
          type: str
        account_name:
          description:
            - 'For V(r2_bucket_sippy_provider: azure): Name of the Azure Storage account.'
          returned: when Cloudflare returns it
          type: str
        bucket:
          description:
            - 'For V(r2_bucket_sippy_provider: aws): Name of the AWS S3 bucket.'
            - 'For V(r2_bucket_sippy_provider: gcs): Name of the GCS bucket.'
          returned: when Cloudflare returns it
          type: str
        bucket_url:
          description:
            - 'For V(r2_bucket_sippy_provider: s3): URL to the S3-compatible API of the bucket.'
          returned: when Cloudflare returns it
          type: str
        client_email:
          description:
            - 'For V(r2_bucket_sippy_provider: gcs): Client email of an IAM credential (ideally scoped to a
              single GCS bucket).'
          returned: when Cloudflare returns it
          type: str
        cloud_provider:
          description:
            - The cloud provider.
          returned: when Cloudflare returns it
          type: str
        container:
          description:
            - 'For V(r2_bucket_sippy_provider: azure): Name of the Azure Blob Storage container.'
          returned: when Cloudflare returns it
          type: str
        private_key:
          description:
            - 'For V(r2_bucket_sippy_provider: gcs): Private Key of an IAM credential (ideally scoped to a
              single GCS bucket).'
          returned: when Cloudflare returns it
          type: str
        region:
          description:
            - 'For V(r2_bucket_sippy_provider: aws): AWS region containing the source S3 bucket.'
          returned: when Cloudflare returns it
          type: str
        sas_token:
          description:
            - 'For V(r2_bucket_sippy_provider: azure): Shared Access Signature token for the Azure Storage
              account. Mutually exclusive with accountKey.'
          returned: when Cloudflare returns it
          type: str
        secret_access_key:
          description:
            - 'For V(r2_bucket_sippy_provider: aws) or V(r2_bucket_sippy_provider: s3): Secret Access Key of
              an IAM credential (ideally scoped to a single S3 bucket).'
          returned: when Cloudflare returns it
          type: str
    jurisdiction:
      description:
        - The jurisdiction the bucket is in.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "r2_bucket_sippy",
    "fields": {
        "destination": {
            "fields": {
                "access_key_id": {"wire": "accessKeyId", "hidden": True},
                "cloud_provider": {"wire": "provider", "nocase": True},
                "secret_access_key": {"wire": "secretAccessKey", "secret": True},
            }
        },
        "source": {
            "fields": {
                "access_key_id": {"wire": "accessKeyId", "hidden": True},
                "account_key": {"wire": "accountKey", "secret": True},
                "account_name": {"wire": "accountName", "hidden": True},
                "bucket": {},
                "bucket_url": {"wire": "bucketUrl"},
                "client_email": {"wire": "clientEmail", "hidden": True},
                "cloud_provider": {"wire": "provider", "nocase": True},
                "container": {},
                "private_key": {"wire": "privateKey", "secret": True},
                "region": {},
                "sas_token": {"wire": "sasToken", "secret": True},
                "secret_access_key": {"wire": "secretAccessKey", "secret": True},
            }
        },
        "jurisdiction": {},
    },
    "create": ["PUT", "/accounts/{account_id}/r2/buckets/{bucket_name}/sippy"],
    "read": ["GET", "/accounts/{account_id}/r2/buckets/{bucket_name}/sippy"],
    "update": ["PUT", "/accounts/{account_id}/r2/buckets/{bucket_name}/sippy"],
    "delete": ["DELETE", "/accounts/{account_id}/r2/buckets/{bucket_name}/sippy"],
    "required": ["source", "destination"],
    "option_headers": {"jurisdiction": "cf-r2-jurisdiction"},
    "gone": {"enabled": [False]},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "bucket_name": dict(type="str", required=True),
    "destination": dict(
        type="dict",
        options={
            "access_key_id": dict(type="str", no_log=False),
            "cloud_provider": dict(type="str", choices=["r2"]),
            "secret_access_key": dict(type="str", no_log=True),
        },
    ),
    "source": dict(
        type="dict",
        options={
            "access_key_id": dict(type="str", no_log=False),
            "account_key": dict(type="str", no_log=True),
            "account_name": dict(type="str"),
            "bucket": dict(type="str"),
            "bucket_url": dict(type="str"),
            "client_email": dict(type="str"),
            "cloud_provider": dict(type="str", choices=["aws", "gcs", "s3", "azure"]),
            "container": dict(type="str"),
            "private_key": dict(type="str", no_log=True),
            "region": dict(type="str"),
            "sas_token": dict(type="str", no_log=True),
            "secret_access_key": dict(type="str", no_log=True),
        },
    ),
    "jurisdiction": dict(type="str"),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
