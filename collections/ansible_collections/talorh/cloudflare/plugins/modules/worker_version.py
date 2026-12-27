#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: worker_version
short_description: Configure Cloudflare Workers versions
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Uploads a new version of a Worker without sending it any traffic.
  - Nothing happens when the newest version already matches.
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
      - The ID of an existing Worker version.
      - Without it the module creates a new one on every run.
    type: str
  worker_id:
    description:
      - The ID or name of the Worker.
    type: str
    required: true
  bindings:
    description:
      - Every binding, which gives the Worker access to other services, variables and secrets.
      - Can't be changed once it is set.
    type: list
    elements: dict
    suboptions:
      algorithm:
        description:
          - 'For V(type: secret_key): Algorithm-specific key parameters. L(Learn more,
            https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/importKey#algorithm).'
        type: str
      allowed_destination_addresses:
        description:
          - 'For V(type: send_email): List of allowed destination addresses.'
        type: list
        elements: str
      allowed_sender_addresses:
        description:
          - 'For V(type: send_email): List of allowed sender addresses.'
        type: list
        elements: str
      app_id:
        description:
          - 'For V(type: flagship): ID of the Flagship app to bind to for feature flag evaluation.'
        type: str
      bucket_name:
        description:
          - 'For V(type: r2_bucket): R2 bucket to bind to.'
        type: str
      certificate_id:
        description:
          - 'For V(type: mtls_certificate): Identifier of the certificate to bind to.'
          - You can use a name in place of an ID.
        type: str
      class_name:
        description:
          - 'For V(type: durable_object_namespace): The exported class name of the Durable Object.'
          - 'For V(type: workflow): Class name of the Workflow. Should only be provided if the Workflow
            belongs to this script.'
        type: str
      database_id:
        description:
          - 'For V(type: d1): Identifier of the D1 database to bind to.'
          - You can use a name in place of an ID.
        type: str
      dataset:
        description:
          - 'For V(type: analytics_engine): The name of the dataset to bind to.'
        type: str
      destination_address:
        description:
          - 'For V(type: send_email): Destination address for the email.'
        type: str
      dispatch_namespace:
        description:
          - 'For V(type: durable_object_namespace): The dispatch namespace the Durable Object script belongs
            to.'
        type: str
      entrypoint:
        description:
          - 'For V(type: service): Entrypoint to invoke on the target Worker.'
        type: str
      environment:
        description:
          - 'For V(type: durable_object_namespace): The environment of the script_name to bind to.'
          - 'For V(type: service): Optional environment if the Worker utilizes one.'
        type: str
      format:
        description:
          - 'For V(type: secret_key): Data format of the key. L(Learn more,
            https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/importKey#format).'
        type: str
        choices:
          - raw
          - pkcs8
          - spki
          - jwk
      id:
        description:
          - 'For V(type: d1): Identifier of the D1 database to bind to.'
          - 'For V(type: hyperdrive): Identifier of the Hyperdrive connection to bind to.'
        type: str
      identity:
        description:
          - 'For V(type: vpc_network): Enables Gateway identity for the binding. Requires network_id to be
            "cf1:network" and cannot be combined with tunnel_id or an explicit "cf1:vnet:" network_id.'
        type: str
        choices:
          - runtime-email-alpha
      index_name:
        description:
          - 'For V(type: vectorize): Name of the Vectorize index to bind to.'
        type: str
      instance_name:
        description:
          - 'For V(type: ai_search): The user-chosen instance name. Must exist at deploy time. The worker can
            search, chat, update, and manage items/jobs on this instance.'
        type: str
      json:
        description:
          - The value, when the type is O(bindings.json). This can be any kind of data.
        type: raw
      jurisdiction:
        description:
          - 'For V(type: r2_bucket): The L(jurisdiction,
            https://developers.cloudflare.com/r2/reference/data-location/#jurisdictional-restrictions) of the
            R2 bucket.'
        type: str
        choices:
          - eu
          - fedramp
          - fedramp-high
          - us
      key_base64:
        description:
          - 'For V(type: secret_key): Base64-encoded key data. Required if O(bindings.format) is "raw",
            "pkcs8", or "spki".'
        type: str
      key_jwk:
        description:
          - The key as a JSON Web Key, when O(bindings.format) is V(jwk).
        type: raw
      name:
        description:
          - 'For V(type: ai) or V(type: ai_search) or V(type: ai_search_namespace) or V(type: messaging) or
            V(type: analytics_engine) or V(type: artifacts) or V(type: assets) or V(type: browser) or V(type:
            d1) or V(type: data_blob) or V(type: dispatch_namespace) or V(type: durable_object_namespace) or
            V(type: hyperdrive) or V(type: images) or V(type: json) or V(type: kv_namespace) or V(type: media)
            or V(type: mtls_certificate) or V(type: plain_text) or V(type: pipelines) or V(type: k2) or
            V(type: queue) or V(type: ratelimit) or V(type: r2_bucket) or V(type: secret_text) or V(type:
            send_email) or V(type: service) or V(type: text_blob) or V(type: vectorize) or V(type:
            version_metadata) or V(type: secrets_store_secret) or V(type: flagship) or V(type: secret_key) or
            V(type: workflow) or V(type: wasm_module) or V(type: vpc_service) or V(type: vpc_network) or
            V(type: worker_loader): A JavaScript variable name for the binding.'
          - 'For V(type: inherit): The name of the inherited binding.'
        type: str
        required: true
      namespace:
        description:
          - 'For V(type: ai_search): The namespace the instance belongs to. Defaults to "default" if omitted.
            Customers who don''t use namespaces can simply omit this field.'
          - 'For V(type: ai_search_namespace): The user-chosen namespace name. Must exist before deploy --
            Wrangler handles auto-creation on deploy failure (R2 bucket pattern). The "default" namespace is
            auto-created by config-api for new accounts. Grants full access (CRUD + search + chat) to all
            instances within the namespace.'
          - 'For V(type: messaging): The Messaging namespace to bind to.'
          - 'For V(type: artifacts): The Artifacts namespace exposed to the Worker in the Worker''s account.
            Must be 2-63 characters, start with an ASCII alphanumeric character, contain only ASCII
            alphanumeric characters, dots, underscores, and hyphens, and must not end with a hyphen. The
            namespace does not need to be created before binding it.'
          - 'For V(type: dispatch_namespace): The name of the dispatch namespace.'
        type: str
      namespace_id:
        description:
          - 'For V(type: durable_object_namespace) or V(type: kv_namespace): Namespace identifier tag.'
          - 'For V(type: ratelimit): Identifier of the rate limit namespace to bind to.'
          - You can use a name in place of an ID.
        type: str
      network_id:
        description:
          - 'For V(type: vpc_network): Identifier of the network to bind to. Use "cf1:network" to select the
            account''s default virtual network at runtime, or "cf1:vnet:" to select an explicit virtual
            network in the Worker''s account. Mutually exclusive with tunnel_id.'
        type: str
      old_name:
        description:
          - 'For V(type: inherit): The old name of the inherited binding. If set, the binding will be renamed
            from O(bindings.old_name) to O(bindings.name) in the new version. If not set, the binding will
            keep the same name between versions.'
        type: str
      outbound:
        description:
          - 'For V(type: dispatch_namespace): Outbound worker.'
        type: dict
        suboptions:
          params:
            description:
              - Pass information from the Dispatch Worker to the Outbound Worker through the parameters.
            type: list
            elements: dict
            suboptions:
              name:
                description:
                  - Name of the parameter.
                type: str
                required: true
          worker:
            description:
              - Outbound worker.
            type: dict
            suboptions:
              entrypoint:
                description:
                  - Entrypoint to invoke on the outbound worker.
                type: str
              environment:
                description:
                  - Environment of the outbound worker.
                type: str
              service:
                description:
                  - Name of the outbound worker.
                type: str
      part:
        description:
          - 'For V(type: data_blob): The name of the file containing the data content. Only accepted for
            V(service worker syntax) Workers.'
          - 'For V(type: text_blob): The name of the file containing the text content. Only accepted for
            V(service worker syntax) Workers.'
          - 'For V(type: wasm_module): The name of the file containing the WebAssembly module content. Only
            accepted for V(service worker syntax) Workers.'
        type: str
      pipeline:
        description:
          - 'For V(type: pipelines): Name of the Pipeline to bind to.'
        type: str
      queue_name:
        description:
          - 'For V(type: queue): Name of the Queue to bind to.'
        type: str
      script_name:
        description:
          - 'For V(type: durable_object_namespace): The script where the Durable Object is defined, if it is
            external to this Worker.'
          - 'For V(type: workflow): Script name that contains the Workflow. If not provided, defaults to this
            script name.'
        type: str
      secret_name:
        description:
          - 'For V(type: secrets_store_secret): Name of the secret in the store.'
        type: str
      service:
        description:
          - 'For V(type: service): Name of Worker to bind to.'
        type: str
      service_id:
        description:
          - 'For V(type: vpc_service): Identifier of the VPC service to bind to.'
          - You can use a name in place of an ID.
        type: str
      simple:
        description:
          - 'For V(type: ratelimit): The rate limit configuration.'
        type: dict
        suboptions:
          limit:
            description:
              - The limit (requests per period).
            type: float
            required: true
          mitigation_timeout:
            description:
              - Duration in seconds to apply the mitigation action after the rate limit is exceeded. Valid
                values are 0 (disabled), 10, or multiples of 60 up to 86400. Must be greater than or equal to
                the period when non-zero.
            type: int
          period:
            description:
              - The period in seconds.
            type: int
            required: true
      store_id:
        description:
          - 'For V(type: secrets_store_secret): ID of the store containing the secret.'
          - You can use a name in place of an ID.
        type: str
      stream:
        description:
          - 'For V(type: k2): ID of a K2 stream owned by the account deploying the Worker.'
        type: str
      text:
        description:
          - The value of a variable, when the type is V(plain_text). Use O(bindings.secret) for a secret.
        type: str
      tunnel_id:
        description:
          - 'For V(type: vpc_network): UUID of the Cloudflare Tunnel to bind to. Mutually exclusive with
            network_id.'
          - You can use a name in place of an ID.
        type: str
      type:
        description:
          - The kind of resource that the binding provides.
        type: str
        choices:
          - ai
          - ai_search
          - ai_search_namespace
          - messaging
          - analytics_engine
          - artifacts
          - assets
          - browser
          - d1
          - data_blob
          - dispatch_namespace
          - durable_object_namespace
          - hyperdrive
          - inherit
          - images
          - json
          - kv_namespace
          - media
          - mtls_certificate
          - plain_text
          - pipelines
          - k2
          - queue
          - ratelimit
          - r2_bucket
          - secret_text
          - send_email
          - service
          - text_blob
          - vectorize
          - version_metadata
          - secrets_store_secret
          - flagship
          - secret_key
          - workflow
          - wasm_module
          - vpc_service
          - vpc_network
          - worker_loader
        required: true
      usages:
        description:
          - 'For V(type: secret_key): Allowed operations with the key. L(Learn more,
            https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/importKey#keyUsages).'
        type: list
        elements: str
      version_id:
        description:
          - 'For V(type: inherit): Identifier for the version to inherit the binding from. This can be a
            version ID, or the literal "latest" to inherit from the most recently uploaded version, which may
            not be the deployed version. Defaults to "latest". Only the Workers API version endpoints under
            V(/accounts/{account_id}/workers/workers/{worker_id}/versions) accept a version ID. Other
            endpoints, including script upload and script version upload, accept only "latest" and reject a
            version ID with error 10057.'
        type: str
      workflow_name:
        description:
          - 'For V(type: workflow): Name of the Workflow to bind to.'
        type: str
      secret:
        description:
          - The value, when the type is V(secret_text). Cloudflare never returns it. Leave it out to keep the
            value the secret has now.
        type: str
  cache_options:
    description:
      - 'Global CacheW configuration for the Worker. When caching is on, the platform provisions a
        V(cloudflare.app) zone for the Worker. A V(type: worker) entry in the V(exports) map can override this
        value for a single entrypoint.'
      - Can't be changed once it is set.
    type: dict
    suboptions:
      cross_version_cache:
        description:
          - Whether cached responses are shared across Worker version uploads. This is independent of
            O(cache_options.enabled). It can stay true while caching is off, so the preference survives
            turning caching off and back on.
          - Cloudflare uses V(false) if you never set it.
        type: bool
      enabled:
        description:
          - Whether caching is enabled for this Worker.
          - Cloudflare uses V(false) if you never set it.
        type: bool
  compatibility_date:
    description:
      - Date indicating targeted support in the Workers runtime. Backwards incompatible fixes to the runtime
        following this date will not affect this Worker.
      - Can't be changed once it is set.
    type: str
  compatibility_flags:
    description:
      - Enables or disables specific Workers runtime features, such as upcoming features or changes outside
        the O(compatibility_date).
      - Responses list only the flags this version sets explicitly and exclude behavior that
        O(compatibility_date) enables. Responses omit the field when the list is empty, so a missing field
        means the version sets zero flags.
      - Can't be changed once it is set.
    type: list
    elements: str
  limits:
    description:
      - Resource limits enforced at runtime.
      - Can't be changed once it is set.
    type: dict
    suboptions:
      cpu_ms:
        description:
          - CPU time limit in milliseconds.
        type: int
      subrequests:
        description:
          - Subrequest limit per request.
        type: int
  main_module:
    description:
      - The name of the file that runs first. The default is the first file.
      - Can't be changed once it is set.
    type: str
  migrations:
    description:
      - Migrations for Durable Objects associated with the version. Migrations are applied when the version is
        deployed.
      - Can't be changed once it is set.
    type: dict
    suboptions:
      deleted_classes:
        description:
          - A list of classes to delete Durable Object namespaces from.
        type: list
        elements: str
      new_classes:
        description:
          - A list of classes to create Durable Object namespaces from.
        type: list
        elements: str
      new_sqlite_classes:
        description:
          - A list of classes to create Durable Object namespaces with SQLite from.
        type: list
        elements: str
      new_tag:
        description:
          - Tag to set as the latest migration tag.
        type: str
      old_tag:
        description:
          - Tag used to verify against the latest migration tag for this Worker. If they don't match, the
            upload is rejected.
        type: str
      renamed_classes:
        description:
          - A list of classes with Durable Object namespaces that were renamed.
        type: list
        elements: dict
        suboptions:
          from:
            description:
              - The from.
            type: str
          to:
            description:
              - The to.
            type: str
      steps:
        description:
          - Migrations to apply in order.
        type: list
        elements: dict
        suboptions:
          deleted_classes:
            description:
              - A list of classes to delete Durable Object namespaces from.
            type: list
            elements: str
          new_classes:
            description:
              - A list of classes to create Durable Object namespaces from.
            type: list
            elements: str
          new_sqlite_classes:
            description:
              - A list of classes to create Durable Object namespaces with SQLite from.
            type: list
            elements: str
          renamed_classes:
            description:
              - A list of classes with Durable Object namespaces that were renamed.
            type: list
            elements: dict
            suboptions:
              from:
                description:
                  - The from.
                type: str
              to:
                description:
                  - The to.
                type: str
          transferred_classes:
            description:
              - A list of transfers for Durable Object namespaces from a different Worker and class to a class
                defined in this Worker.
            type: list
            elements: dict
            suboptions:
              from:
                description:
                  - The from.
                type: str
              from_script:
                description:
                  - The from script.
                type: str
              to:
                description:
                  - The to.
                type: str
      transferred_classes:
        description:
          - A list of transfers for Durable Object namespaces from a different Worker and class to a class
            defined in this Worker.
        type: list
        elements: dict
        suboptions:
          from:
            description:
              - The from.
            type: str
          from_script:
            description:
              - The from script.
            type: str
          to:
            description:
              - The to.
            type: str
  modules:
    description:
      - The files of the Worker.
      - Required.
    type: list
    elements: dict
    suboptions:
      content_type:
        description:
          - The type of the file. The module works it out from the name when you leave this out.
        type: str
      name:
        description:
          - The name of the file.
        type: str
        required: true
      content:
        description:
          - The code. Set this or V(modules.src).
        type: str
      src:
        description:
          - The path of the file.
        type: path
  placement:
    description:
      - Configuration for L(Smart Placement,
        https://developers.cloudflare.com/workers/configuration/smart-placement). Specify mode='smart' for
        Smart Placement, or one of region/hostname/host.
      - Can't be changed once it is set.
    type: dict
    suboptions:
      host:
        description:
          - TCP host and port for targeted placement.
        type: str
      hostname:
        description:
          - HTTP hostname for targeted placement.
        type: str
      mode:
        description:
          - Enables L(Smart Placement,
            https://developers.cloudflare.com/workers/configuration/smart-placement).
          - Targeted placement mode.
        type: str
        choices:
          - smart
          - targeted
      region:
        description:
          - Cloud region for targeted placement in format 'provider:region'.
        type: str
      target:
        description:
          - Array of placement targets (currently limited to single target).
        type: list
        elements: dict
        suboptions:
          host:
            description:
              - TCP host:port for targeted placement.
            type: str
          hostname:
            description:
              - HTTP hostname for targeted placement.
            type: str
          region:
            description:
              - Cloud region in format 'provider:region'.
            type: str
  usage_model:
    description:
      - Usage model for the version.
      - Deprecated by Cloudflare. This attribute is deprecated.
      - Cloudflare uses V(standard) if you never set it.
      - Can't be changed once it is set.
    type: str
    choices:
      - standard
      - bundled
      - unbound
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
notes:
  - Versions can't be changed or deleted, so this module has no O(state).
  - The API token needs the C(Workers Scripts Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
  - Cloudflare can't list these objects, so keep the returned ID and pass it as O(id) next time.
seealso:
  - name: Cloudflare documentation for Workers versions
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/workers/versions-and-deployments/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Upload a new version
  talorh.cloudflare.worker_version:
    account_id: Example Bank
    worker_id: '{{ orders_worker.id }}'
    modules:
      - name: index.js
        src: '{{ playbook_dir }}/files/orders-api/index.js'
    compatibility_date: '2026-12-01'
  register: orders_version
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - The settings after the module ran.
  returned: success
  type: dict
  contains:
    account_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
    author_email:
      description:
        - Email of the user who created the version.
      returned: when Cloudflare returns it
      type: str
      sample: user@example.com
    author_id:
      description:
        - Identifier of the user who created the version.
      returned: when Cloudflare returns it
      type: str
      sample: 408cbcdfd4dda4617efef40b04d168a1
    bindings:
      description:
        - Every binding, which gives the Worker access to other services, variables and secrets.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        algorithm:
          description:
            - 'For V(type: secret_key): Algorithm-specific key parameters. L(Learn more,
              https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/importKey#algorithm).'
          returned: when Cloudflare returns it
          type: str
        allowed_destination_addresses:
          description:
            - 'For V(type: send_email): List of allowed destination addresses.'
          returned: when Cloudflare returns it
          type: list
          elements: str
        allowed_sender_addresses:
          description:
            - 'For V(type: send_email): List of allowed sender addresses.'
          returned: when Cloudflare returns it
          type: list
          elements: str
        app_id:
          description:
            - 'For V(type: flagship): ID of the Flagship app to bind to for feature flag evaluation.'
          returned: when Cloudflare returns it
          type: str
        bucket_name:
          description:
            - 'For V(type: r2_bucket): R2 bucket to bind to.'
          returned: when Cloudflare returns it
          type: str
        certificate_id:
          description:
            - 'For V(type: mtls_certificate): Identifier of the certificate to bind to.'
          returned: when Cloudflare returns it
          type: str
        class_name:
          description:
            - 'For V(type: durable_object_namespace): The exported class name of the Durable Object.'
            - 'For V(type: workflow): Class name of the Workflow. Should only be provided if the Workflow
              belongs to this script.'
          returned: when Cloudflare returns it
          type: str
        database_id:
          description:
            - 'For V(type: d1): Identifier of the D1 database to bind to.'
          returned: when Cloudflare returns it
          type: str
        dataset:
          description:
            - 'For V(type: analytics_engine): The name of the dataset to bind to.'
          returned: when Cloudflare returns it
          type: str
        destination_address:
          description:
            - 'For V(type: send_email): Destination address for the email.'
          returned: when Cloudflare returns it
          type: str
        dispatch_namespace:
          description:
            - 'For V(type: durable_object_namespace): The dispatch namespace the Durable Object script belongs
              to.'
          returned: when Cloudflare returns it
          type: str
        entrypoint:
          description:
            - 'For V(type: service): Entrypoint to invoke on the target Worker.'
          returned: when Cloudflare returns it
          type: str
        environment:
          description:
            - 'For V(type: durable_object_namespace): The environment of the script_name to bind to.'
            - 'For V(type: service): Optional environment if the Worker utilizes one.'
          returned: when Cloudflare returns it
          type: str
        format:
          description:
            - 'For V(type: secret_key): Data format of the key. L(Learn more,
              https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/importKey#format).'
          returned: when Cloudflare returns it
          type: str
        id:
          description:
            - 'For V(type: d1): Identifier of the D1 database to bind to.'
            - 'For V(type: hyperdrive): Identifier of the Hyperdrive connection to bind to.'
          returned: when Cloudflare returns it
          type: str
        identity:
          description:
            - 'For V(type: vpc_network): Enables Gateway identity for the binding. Requires network_id to be
              "cf1:network" and cannot be combined with tunnel_id or an explicit "cf1:vnet:" network_id.'
          returned: when Cloudflare returns it
          type: str
        index_name:
          description:
            - 'For V(type: vectorize): Name of the Vectorize index to bind to.'
          returned: when Cloudflare returns it
          type: str
        instance_name:
          description:
            - 'For V(type: ai_search): The user-chosen instance name. Must exist at deploy time. The worker
              can search, chat, update, and manage items/jobs on this instance.'
          returned: when Cloudflare returns it
          type: str
        json:
          description:
            - The value, when the type is V(json). This can be any kind of data.
          returned: when Cloudflare returns it
          type: raw
        jurisdiction:
          description:
            - 'For V(type: r2_bucket): The L(jurisdiction,
              https://developers.cloudflare.com/r2/reference/data-location/#jurisdictional-restrictions) of
              the R2 bucket.'
          returned: when Cloudflare returns it
          type: str
        key_base64:
          description:
            - 'For V(type: secret_key): Base64-encoded key data. Required if V(format) is "raw", "pkcs8", or
              "spki".'
          returned: when Cloudflare returns it
          type: str
        key_jwk:
          description:
            - The key as a JSON Web Key, when V(format) is V(jwk).
          returned: when Cloudflare returns it
          type: raw
        name:
          description:
            - 'For V(type: ai) or V(type: ai_search) or V(type: ai_search_namespace) or V(type: messaging) or
              V(type: analytics_engine) or V(type: artifacts) or V(type: assets) or V(type: browser) or
              V(type: d1) or V(type: data_blob) or V(type: dispatch_namespace) or V(type:
              durable_object_namespace) or V(type: hyperdrive) or V(type: images) or V(type: json) or V(type:
              kv_namespace) or V(type: media) or V(type: mtls_certificate) or V(type: plain_text) or V(type:
              pipelines) or V(type: k2) or V(type: queue) or V(type: ratelimit) or V(type: r2_bucket) or
              V(type: secret_text) or V(type: send_email) or V(type: service) or V(type: text_blob) or V(type:
              vectorize) or V(type: version_metadata) or V(type: secrets_store_secret) or V(type: flagship) or
              V(type: secret_key) or V(type: workflow) or V(type: wasm_module) or V(type: vpc_service) or
              V(type: vpc_network) or V(type: worker_loader): A JavaScript variable name for the binding.'
            - 'For V(type: inherit): The name of the inherited binding.'
          returned: when Cloudflare returns it
          type: str
        namespace:
          description:
            - 'For V(type: ai_search): The namespace the instance belongs to. Defaults to "default" if
              omitted. Customers who don''t use namespaces can simply omit this field.'
            - 'For V(type: ai_search_namespace): The user-chosen namespace name. Must exist before deploy --
              Wrangler handles auto-creation on deploy failure (R2 bucket pattern). The "default" namespace is
              auto-created by config-api for new accounts. Grants full access (CRUD + search + chat) to all
              instances within the namespace.'
          returned: when Cloudflare returns it
          type: str
        namespace_id:
          description:
            - 'For V(type: durable_object_namespace) or V(type: kv_namespace): Namespace identifier tag.'
            - 'For V(type: ratelimit): Identifier of the rate limit namespace to bind to.'
          returned: when Cloudflare returns it
          type: str
        network_id:
          description:
            - 'For V(type: vpc_network): Identifier of the network to bind to. Use "cf1:network" to select the
              account''s default virtual network at runtime, or "cf1:vnet:" to select an explicit virtual
              network in the Worker''s account. Mutually exclusive with tunnel_id.'
          returned: when Cloudflare returns it
          type: str
        old_name:
          description:
            - 'For V(type: inherit): The old name of the inherited binding. If set, the binding will be
              renamed from V(old_name) to V(name) in the new version. If not set, the binding will keep the
              same name between versions.'
          returned: when Cloudflare returns it
          type: str
        outbound:
          description:
            - 'For V(type: dispatch_namespace): Outbound worker.'
          returned: when Cloudflare returns it
          type: dict
          contains:
            params:
              description:
                - Pass information from the Dispatch Worker to the Outbound Worker through the parameters.
              returned: when Cloudflare returns it
              type: list
              elements: dict
              contains:
                name:
                  description:
                    - Name of the parameter.
                  returned: when Cloudflare returns it
                  type: str
            worker:
              description:
                - Outbound worker.
              returned: when Cloudflare returns it
              type: dict
              contains:
                entrypoint:
                  description:
                    - Entrypoint to invoke on the outbound worker.
                  returned: when Cloudflare returns it
                  type: str
                environment:
                  description:
                    - Environment of the outbound worker.
                  returned: when Cloudflare returns it
                  type: str
                service:
                  description:
                    - Name of the outbound worker.
                  returned: when Cloudflare returns it
                  type: str
        part:
          description:
            - 'For V(type: data_blob): The name of the file containing the data content. Only accepted for
              V(service worker syntax) Workers.'
            - 'For V(type: text_blob): The name of the file containing the text content. Only accepted for
              V(service worker syntax) Workers.'
          returned: when Cloudflare returns it
          type: str
        pipeline:
          description:
            - 'For V(type: pipelines): Name of the Pipeline to bind to.'
          returned: when Cloudflare returns it
          type: str
        queue_name:
          description:
            - 'For V(type: queue): Name of the Queue to bind to.'
          returned: when Cloudflare returns it
          type: str
        script_name:
          description:
            - 'For V(type: durable_object_namespace): The script where the Durable Object is defined, if it is
              external to this Worker.'
            - 'For V(type: workflow): Script name that contains the Workflow. If not provided, defaults to
              this script name.'
          returned: when Cloudflare returns it
          type: str
        secret_name:
          description:
            - 'For V(type: secrets_store_secret): Name of the secret in the store.'
          returned: when Cloudflare returns it
          type: str
        service:
          description:
            - 'For V(type: service): Name of Worker to bind to.'
          returned: when Cloudflare returns it
          type: str
        service_id:
          description:
            - 'For V(type: vpc_service): Identifier of the VPC service to bind to.'
          returned: when Cloudflare returns it
          type: str
        simple:
          description:
            - 'For V(type: ratelimit): The rate limit configuration.'
          returned: when Cloudflare returns it
          type: dict
          contains:
            limit:
              description:
                - The limit (requests per period).
              returned: when Cloudflare returns it
              type: float
            mitigation_timeout:
              description:
                - Duration in seconds to apply the mitigation action after the rate limit is exceeded. Valid
                  values are 0 (disabled), 10, or multiples of 60 up to 86400. Must be greater than or equal
                  to the period when non-zero.
              returned: when Cloudflare returns it
              type: int
            period:
              description:
                - The period in seconds.
              returned: when Cloudflare returns it
              type: int
        store_id:
          description:
            - 'For V(type: secrets_store_secret): ID of the store containing the secret.'
          returned: when Cloudflare returns it
          type: str
        stream:
          description:
            - 'For V(type: k2): ID of a K2 stream owned by the account deploying the Worker.'
          returned: when Cloudflare returns it
          type: str
        text:
          description:
            - The value of a variable, when the type is V(plain_text). Use V(secret) for a secret.
          returned: when Cloudflare returns it
          type: str
        tunnel_id:
          description:
            - 'For V(type: vpc_network): UUID of the Cloudflare Tunnel to bind to. Mutually exclusive with
              network_id.'
          returned: when Cloudflare returns it
          type: str
        type:
          description:
            - The kind of resource that the binding provides.
          returned: when Cloudflare returns it
          type: str
        usages:
          description:
            - 'For V(type: secret_key): Allowed operations with the key. L(Learn more,
              https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/importKey#keyUsages).'
          returned: when Cloudflare returns it
          type: list
          elements: str
        version_id:
          description:
            - 'For V(type: inherit): Identifier for the version to inherit the binding from. This can be a
              version ID, or the literal "latest" to inherit from the most recently uploaded version, which
              may not be the deployed version. Defaults to "latest". Only the Workers API version endpoints
              under V(/accounts/{account_id}/workers/workers/{worker_id}/versions) accept a version ID. Other
              endpoints, including script upload and script version upload, accept only "latest" and reject a
              version ID with error 10057.'
          returned: when Cloudflare returns it
          type: str
        workflow_name:
          description:
            - 'For V(type: workflow): Name of the Workflow to bind to.'
          returned: when Cloudflare returns it
          type: str
        secret:
          description:
            - The value, when the type is V(secret_text). Cloudflare never returns it. Leave it out to keep
              the value the secret has now.
          returned: when Cloudflare returns it
          type: str
    cache_options:
      description:
        - 'Global CacheW configuration for the Worker. When caching is on, the platform provisions a
          V(cloudflare.app) zone for the Worker. A V(type: worker) entry in the V(exports) map can override
          this value for a single entrypoint.'
      returned: when Cloudflare returns it
      type: dict
      contains:
        cross_version_cache:
          description:
            - Whether cached responses are shared across Worker version uploads. This is independent of
              V(enabled). It can stay true while caching is off, so the preference survives turning caching
              off and back on.
          returned: when Cloudflare returns it
          type: bool
        enabled:
          description:
            - Whether caching is enabled for this Worker.
          returned: when Cloudflare returns it
          type: bool
    compatibility_date:
      description:
        - Date indicating targeted support in the Workers runtime. Backwards incompatible fixes to the runtime
          following this date will not affect this Worker.
      returned: when Cloudflare returns it
      type: str
      sample: '2021-01-01'
    compatibility_flags:
      description:
        - Enables or disables specific Workers runtime features, such as upcoming features or changes outside
          the V(compatibility_date).
        - Responses list only the flags this version sets explicitly and exclude behavior that
          V(compatibility_date) enables. Responses omit the field when the list is empty, so a missing field
          means the version sets zero flags.
      returned: when Cloudflare returns it
      type: list
      elements: str
    created_on:
      description:
        - When the version was created.
      returned: when Cloudflare returns it
      type: str
    exports_reconciliation:
      description:
        - 'Summary of the declarative exports reconciliation that ran on this upload. Populated only when the
          uploaded metadata included an V(exports) block. Durable Object entries drive reconciliation; V(type:
          worker) entries do not contribute to this summary.'
      returned: when Cloudflare returns it
      type: dict
      contains:
        created:
          description:
            - Class names for which a new namespace was provisioned.
          returned: when Cloudflare returns it
          type: list
          elements: str
        deleted:
          description:
            - Class names whose namespace was deleted by a V(deleted) tombstone.
          returned: when Cloudflare returns it
          type: list
          elements: str
        info:
          description:
            - Non-blocking info entries (stale tombstones, tombstone applied with class still in code). See
              V(exports_reconciliation_info).
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            class:
              description:
                - The class name the info entry is about.
              returned: when Cloudflare returns it
              type: str
            message:
              description:
                - Human-readable explanation.
              returned: when Cloudflare returns it
              type: str
            namespace_id:
              description:
                - The provisioned namespace the entry relates to, when applicable.
              returned: when Cloudflare returns it
              type: str
            referencing_scripts:
              description:
                - 'Other Workers in the account that still bind to the affected class. Advisory: while
                  non-empty the tombstone is not yet safe to remove — redeploy these Workers with bindings
                  re-pointed first.'
              returned: when Cloudflare returns it
              type: list
              elements: str
            scenario:
              description:
                - Stable, machine-readable tag identifying which reconciliation scenario produced an error,
                  warning, or info entry. Clients may branch on this value instead of parsing V(message).
              returned: when Cloudflare returns it
              type: str
        removable_entries:
          description:
            - Source class names whose tombstone entry is now stale and safe to delete from V(exports) (no
              remaining referencing scripts).
          returned: when Cloudflare returns it
          type: list
          elements: str
        renamed:
          description:
            - Applied V(renamed) tombstones.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            from:
              description:
                - The original (source) class name.
              returned: when Cloudflare returns it
              type: str
            to:
              description:
                - The new class name (V(renamed_to)).
              returned: when Cloudflare returns it
              type: str
        transfer_pending:
          description:
            - Phase-1 transfer hints recorded on the target side.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            class:
              description:
                - The target-side class name awaiting transfer.
              returned: when Cloudflare returns it
              type: str
            from:
              description:
                - The source script the namespace will be transferred from.
              returned: when Cloudflare returns it
              type: str
        transferred:
          description:
            - Committed V(transferred) tombstones (phase-2).
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            class:
              description:
                - The source class name that was transferred.
              returned: when Cloudflare returns it
              type: str
            phase:
              description:
                - The transfer phase. Currently always V(committed).
              returned: when Cloudflare returns it
              type: str
            to:
              description:
                - The destination script that now owns the namespace.
              returned: when Cloudflare returns it
              type: str
        updated:
          description:
            - Class names whose provisioned namespace was mutated in place.
          returned: when Cloudflare returns it
          type: list
          elements: str
        warnings:
          description:
            - Non-blocking warnings. See V(exports_reconciliation_warning).
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            class:
              description:
                - The class name the warning is about.
              returned: when Cloudflare returns it
              type: str
            message:
              description:
                - Human-readable explanation of the warning.
              returned: when Cloudflare returns it
              type: str
            namespace_id:
              description:
                - The provisioned namespace the warning relates to, when applicable.
              returned: when Cloudflare returns it
              type: str
            scenario:
              description:
                - Stable, machine-readable tag identifying which reconciliation scenario produced an error,
                  warning, or info entry. Clients may branch on this value instead of parsing V(message).
              returned: when Cloudflare returns it
              type: str
    id:
      description:
        - Version identifier.
      returned: when Cloudflare returns it
      type: str
    limits:
      description:
        - Resource limits enforced at runtime.
      returned: when Cloudflare returns it
      type: dict
      contains:
        cpu_ms:
          description:
            - CPU time limit in milliseconds.
          returned: when Cloudflare returns it
          type: int
        subrequests:
          description:
            - Subrequest limit per request.
          returned: when Cloudflare returns it
          type: int
    main_module:
      description:
        - The name of the file that runs first. The default is the first file.
      returned: when Cloudflare returns it
      type: str
      sample: index.js
    main_script_base64:
      description:
        - The base64-encoded main script content. This is only returned for service worker syntax workers (not
          ES modules). Used when importing existing workers that use the older service worker syntax.
      returned: when Cloudflare returns it
      type: str
    migration_tag:
      description:
        - Durable Object migration tag. Set when the version is deployed. Omitted if the version has not been
          deployed or the Worker does not use Durable Objects.
      returned: when Cloudflare returns it
      type: str
      sample: v1
    migrations:
      description:
        - Migrations for Durable Objects associated with the version. Migrations are applied when the version
          is deployed.
      returned: when Cloudflare returns it
      type: dict
      contains:
        deleted_classes:
          description:
            - A list of classes to delete Durable Object namespaces from.
          returned: when Cloudflare returns it
          type: list
          elements: str
        new_classes:
          description:
            - A list of classes to create Durable Object namespaces from.
          returned: when Cloudflare returns it
          type: list
          elements: str
        new_sqlite_classes:
          description:
            - A list of classes to create Durable Object namespaces with SQLite from.
          returned: when Cloudflare returns it
          type: list
          elements: str
        new_tag:
          description:
            - Tag to set as the latest migration tag.
          returned: when Cloudflare returns it
          type: str
        old_tag:
          description:
            - Tag used to verify against the latest migration tag for this Worker. If they don't match, the
              upload is rejected.
          returned: when Cloudflare returns it
          type: str
        renamed_classes:
          description:
            - A list of classes with Durable Object namespaces that were renamed.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            from:
              description:
                - The from.
              returned: when Cloudflare returns it
              type: str
            to:
              description:
                - The to.
              returned: when Cloudflare returns it
              type: str
        steps:
          description:
            - Migrations to apply in order.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            deleted_classes:
              description:
                - A list of classes to delete Durable Object namespaces from.
              returned: when Cloudflare returns it
              type: list
              elements: str
            new_classes:
              description:
                - A list of classes to create Durable Object namespaces from.
              returned: when Cloudflare returns it
              type: list
              elements: str
            new_sqlite_classes:
              description:
                - A list of classes to create Durable Object namespaces with SQLite from.
              returned: when Cloudflare returns it
              type: list
              elements: str
            renamed_classes:
              description:
                - A list of classes with Durable Object namespaces that were renamed.
              returned: when Cloudflare returns it
              type: list
              elements: dict
              contains:
                from:
                  description:
                    - The from.
                  returned: when Cloudflare returns it
                  type: str
                to:
                  description:
                    - The to.
                  returned: when Cloudflare returns it
                  type: str
            transferred_classes:
              description:
                - A list of transfers for Durable Object namespaces from a different Worker and class to a
                  class defined in this Worker.
              returned: when Cloudflare returns it
              type: list
              elements: dict
              contains:
                from:
                  description:
                    - The from.
                  returned: when Cloudflare returns it
                  type: str
                from_script:
                  description:
                    - The from script.
                  returned: when Cloudflare returns it
                  type: str
                to:
                  description:
                    - The to.
                  returned: when Cloudflare returns it
                  type: str
        transferred_classes:
          description:
            - A list of transfers for Durable Object namespaces from a different Worker and class to a class
              defined in this Worker.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            from:
              description:
                - The from.
              returned: when Cloudflare returns it
              type: str
            from_script:
              description:
                - The from script.
              returned: when Cloudflare returns it
              type: str
            to:
              description:
                - The to.
              returned: when Cloudflare returns it
              type: str
    modules:
      description:
        - The files of the Worker.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        content_sha256:
          description:
            - The SHA-256 hash of the module content.
          returned: when Cloudflare returns it
          type: str
        content_type:
          description:
            - The type of the file. The module works it out from the name when you leave this out.
          returned: when Cloudflare returns it
          type: str
        name:
          description:
            - The name of the file.
          returned: when Cloudflare returns it
          type: str
        content:
          description:
            - The code. Set this or V(modules.src).
          returned: when Cloudflare returns it
          type: str
        src:
          description:
            - The path of the file.
          returned: when Cloudflare returns it
          type: path
    number:
      description:
        - The integer version number, starting from one.
      returned: when Cloudflare returns it
      type: int
    placement:
      description:
        - Configuration for L(Smart Placement,
          https://developers.cloudflare.com/workers/configuration/smart-placement). Specify mode='smart' for
          Smart Placement, or one of region/hostname/host.
      returned: when Cloudflare returns it
      type: dict
      contains:
        host:
          description:
            - TCP host and port for targeted placement.
          returned: when Cloudflare returns it
          type: str
        hostname:
          description:
            - HTTP hostname for targeted placement.
          returned: when Cloudflare returns it
          type: str
        mode:
          description:
            - Enables L(Smart Placement,
              https://developers.cloudflare.com/workers/configuration/smart-placement).
            - Targeted placement mode.
          returned: when Cloudflare returns it
          type: str
        region:
          description:
            - Cloud region for targeted placement in format 'provider:region'.
          returned: when Cloudflare returns it
          type: str
        target:
          description:
            - Array of placement targets (currently limited to single target).
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            host:
              description:
                - TCP host:port for targeted placement.
              returned: when Cloudflare returns it
              type: str
            hostname:
              description:
                - HTTP hostname for targeted placement.
              returned: when Cloudflare returns it
              type: str
            region:
              description:
                - Cloud region in format 'provider:region'.
              returned: when Cloudflare returns it
              type: str
    source:
      description:
        - The client used to create the version.
      returned: when Cloudflare returns it
      type: str
      sample: wrangler
    startup_time_ms:
      description:
        - Time in milliseconds spent on L(Worker startup,
          https://developers.cloudflare.com/workers/platform/limits/#worker-startup-time).
      returned: when Cloudflare returns it
      type: int
      sample: 10
    urls:
      description:
        - All routable URLs that always point to this version. Does not include alias URLs, since aliases can
          be updated to point to a different version.
      returned: when Cloudflare returns it
      type: list
      elements: str
    usage_model:
      description:
        - Usage model for the version.
      returned: when Cloudflare returns it
      type: str
      sample: standard
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.workers import WorkerVersion
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "worker_version",
    "fields": {
        "bindings": {
            "unordered": True,
            "fields": {
                "algorithm": {},
                "allowed_destination_addresses": {},
                "allowed_sender_addresses": {},
                "app_id": {},
                "bucket_name": {},
                "certificate_id": {"ref": "mtls_certificate"},
                "class_name": {"kept": True},
                "database_id": {"ref": "d1_database", "kept": True},
                "dataset": {},
                "destination_address": {},
                "dispatch_namespace": {},
                "entrypoint": {},
                "environment": {"kept": True},
                "format": {"nocase": True},
                "id": {},
                "identity": {"nocase": True},
                "index_name": {},
                "instance_name": {},
                "json": {},
                "jurisdiction": {"nocase": True},
                "key_base64": {"secret": True},
                "key_jwk": {"secret": True},
                "name": {},
                "namespace": {},
                "namespace_id": {"ref": "kv_namespace", "kept": True},
                "network_id": {},
                "old_name": {},
                "outbound": {
                    "fields": {
                        "params": {"fields": {"name": {}}},
                        "worker": {"fields": {"entrypoint": {}, "environment": {}, "service": {}}},
                    }
                },
                "part": {},
                "pipeline": {},
                "queue_name": {},
                "script_name": {"kept": True},
                "secret_name": {},
                "service": {},
                "service_id": {"ref": "vpc_service"},
                "simple": {"fields": {"limit": {}, "mitigation_timeout": {}, "period": {}}},
                "store_id": {"ref": "secrets_store"},
                "stream": {},
                "text": {"hidden": True},
                "tunnel_id": {"ref": "tunnel"},
                "type": {"nocase": True},
                "usages": {"unordered": True},
                "version_id": {},
                "workflow_name": {},
            },
        },
        "cache_options": {"fields": {"cross_version_cache": {}, "enabled": {}}},
        "compatibility_date": {},
        "compatibility_flags": {"unordered": True},
        "limits": {"fields": {"cpu_ms": {}, "subrequests": {}}},
        "main_module": {},
        "migrations": {
            "fields": {
                "deleted_classes": {},
                "new_classes": {},
                "new_sqlite_classes": {},
                "new_tag": {},
                "old_tag": {},
                "renamed_classes": {"fields": {"from": {}, "to": {}}},
                "steps": {
                    "fields": {
                        "deleted_classes": {},
                        "new_classes": {},
                        "new_sqlite_classes": {},
                        "renamed_classes": {"fields": {"from": {}, "to": {}}},
                        "transferred_classes": {"fields": {"from": {}, "from_script": {}, "to": {}}},
                    }
                },
                "transferred_classes": {"fields": {"from": {}, "from_script": {}, "to": {}}},
            }
        },
        "modules": {"unordered": True, "fields": {"content_type": {}, "name": {}}},
        "placement": {
            "fields": {
                "host": {},
                "hostname": {},
                "mode": {"nocase": True},
                "region": {},
                "target": {"fields": {"host": {}, "hostname": {}, "region": {}}},
            }
        },
        "usage_model": {"nocase": True},
    },
    "create": ["POST", "/accounts/{account_id}/workers/workers/{worker_id}/versions"],
    "read": ["GET", "/accounts/{account_id}/workers/workers/{worker_id}/versions/{id}"],
    "list": "/accounts/{account_id}/workers/workers/{worker_id}/versions",
    "required": ["modules"],
    "immutable": [
        "bindings",
        "cache_options",
        "compatibility_date",
        "compatibility_flags",
        "limits",
        "main_module",
        "migrations",
        "placement",
        "usage_model",
    ],
    "defaults": {"usage_model": "standard"},
    "path_refs": {"worker_id": "worker"},
    "targets": {
        "d1_database": {
            "label": "D1 database",
            "list": "/accounts/{account_id}/d1/database",
            "name": "name",
            "id": "uuid",
        },
        "kv_namespace": {
            "label": "KV namespace",
            "list": "/accounts/{account_id}/storage/kv/namespaces",
            "name": "title",
            "id": "id",
        },
        "mtls_certificate": {
            "label": "mTLS certificate",
            "list": "/accounts/{account_id}/mtls_certificates",
            "name": "name",
            "id": "id",
        },
        "secrets_store": {
            "label": "secrets store",
            "list": "/accounts/{account_id}/secrets_store/stores",
            "name": "name",
            "id": "id",
        },
        "tunnel": {
            "label": "tunnel",
            "list": "/accounts/{account_id}/tunnels",
            "name": "name",
            "id": "id",
            "list_query": {"is_deleted": False},
            "dead": {"deleted_at": ["*"]},
        },
        "vpc_service": {
            "label": "Workers VPC service",
            "list": "/accounts/{account_id}/connectivity/directory/services",
            "name": "name",
            "id": "service_id",
        },
        "worker": {"label": "Worker", "list": "/accounts/{account_id}/workers/workers", "name": "name", "id": "id"},
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "worker_id": dict(type="str", required=True),
    "bindings": dict(
        type="list",
        elements="dict",
        options={
            "algorithm": dict(type="str"),
            "allowed_destination_addresses": dict(type="list", elements="str"),
            "allowed_sender_addresses": dict(type="list", elements="str"),
            "app_id": dict(type="str"),
            "bucket_name": dict(type="str"),
            "certificate_id": dict(type="str"),
            "class_name": dict(type="str"),
            "database_id": dict(type="str"),
            "dataset": dict(type="str"),
            "destination_address": dict(type="str"),
            "dispatch_namespace": dict(type="str"),
            "entrypoint": dict(type="str"),
            "environment": dict(type="str"),
            "format": dict(type="str", choices=["raw", "pkcs8", "spki", "jwk"]),
            "id": dict(type="str"),
            "identity": dict(type="str", choices=["runtime-email-alpha"]),
            "index_name": dict(type="str"),
            "instance_name": dict(type="str"),
            "json": dict(type="raw"),
            "jurisdiction": dict(type="str", choices=["eu", "fedramp", "fedramp-high", "us"]),
            "key_base64": dict(type="str", no_log=True),
            "key_jwk": dict(type="raw", no_log=True),
            "name": dict(type="str", required=True),
            "namespace": dict(type="str"),
            "namespace_id": dict(type="str"),
            "network_id": dict(type="str"),
            "old_name": dict(type="str"),
            "outbound": dict(
                type="dict",
                options={
                    "params": dict(
                        type="list",
                        elements="dict",
                        options={
                            "name": dict(type="str", required=True),
                        },
                    ),
                    "worker": dict(
                        type="dict",
                        options={
                            "entrypoint": dict(type="str"),
                            "environment": dict(type="str"),
                            "service": dict(type="str"),
                        },
                    ),
                },
            ),
            "part": dict(type="str"),
            "pipeline": dict(type="str"),
            "queue_name": dict(type="str"),
            "script_name": dict(type="str"),
            "secret_name": dict(type="str", no_log=False),
            "service": dict(type="str"),
            "service_id": dict(type="str"),
            "simple": dict(
                type="dict",
                options={
                    "limit": dict(type="float", required=True),
                    "mitigation_timeout": dict(type="int"),
                    "period": dict(type="int", required=True),
                },
            ),
            "store_id": dict(type="str"),
            "stream": dict(type="str"),
            "text": dict(type="str"),
            "tunnel_id": dict(type="str"),
            "type": dict(
                type="str",
                choices=[
                    "ai",
                    "ai_search",
                    "ai_search_namespace",
                    "messaging",
                    "analytics_engine",
                    "artifacts",
                    "assets",
                    "browser",
                    "d1",
                    "data_blob",
                    "dispatch_namespace",
                    "durable_object_namespace",
                    "hyperdrive",
                    "inherit",
                    "images",
                    "json",
                    "kv_namespace",
                    "media",
                    "mtls_certificate",
                    "plain_text",
                    "pipelines",
                    "k2",
                    "queue",
                    "ratelimit",
                    "r2_bucket",
                    "secret_text",
                    "send_email",
                    "service",
                    "text_blob",
                    "vectorize",
                    "version_metadata",
                    "secrets_store_secret",
                    "flagship",
                    "secret_key",
                    "workflow",
                    "wasm_module",
                    "vpc_service",
                    "vpc_network",
                    "worker_loader",
                ],
                required=True,
            ),
            "usages": dict(type="list", elements="str"),
            "version_id": dict(type="str"),
            "workflow_name": dict(type="str"),
            "secret": dict(type="str", no_log=True),
        },
    ),
    "cache_options": dict(
        type="dict",
        options={
            "cross_version_cache": dict(type="bool"),
            "enabled": dict(type="bool"),
        },
    ),
    "compatibility_date": dict(type="str"),
    "compatibility_flags": dict(type="list", elements="str"),
    "limits": dict(
        type="dict",
        options={
            "cpu_ms": dict(type="int"),
            "subrequests": dict(type="int"),
        },
    ),
    "main_module": dict(type="str"),
    "migrations": dict(
        type="dict",
        options={
            "deleted_classes": dict(type="list", elements="str"),
            "new_classes": dict(type="list", elements="str"),
            "new_sqlite_classes": dict(type="list", elements="str"),
            "new_tag": dict(type="str"),
            "old_tag": dict(type="str"),
            "renamed_classes": dict(
                type="list",
                elements="dict",
                options={
                    "from": dict(type="str"),
                    "to": dict(type="str"),
                },
            ),
            "steps": dict(
                type="list",
                elements="dict",
                options={
                    "deleted_classes": dict(type="list", elements="str"),
                    "new_classes": dict(type="list", elements="str"),
                    "new_sqlite_classes": dict(type="list", elements="str"),
                    "renamed_classes": dict(
                        type="list",
                        elements="dict",
                        options={
                            "from": dict(type="str"),
                            "to": dict(type="str"),
                        },
                    ),
                    "transferred_classes": dict(
                        type="list",
                        elements="dict",
                        options={
                            "from": dict(type="str"),
                            "from_script": dict(type="str"),
                            "to": dict(type="str"),
                        },
                    ),
                },
            ),
            "transferred_classes": dict(
                type="list",
                elements="dict",
                options={
                    "from": dict(type="str"),
                    "from_script": dict(type="str"),
                    "to": dict(type="str"),
                },
            ),
        },
    ),
    "modules": dict(
        type="list",
        elements="dict",
        options={
            "content_type": dict(type="str"),
            "name": dict(type="str", required=True),
            "content": dict(type="str"),
            "src": dict(type="path"),
        },
    ),
    "placement": dict(
        type="dict",
        options={
            "host": dict(type="str"),
            "hostname": dict(type="str"),
            "mode": dict(type="str", choices=["smart", "targeted"]),
            "region": dict(type="str"),
            "target": dict(
                type="list",
                elements="dict",
                options={
                    "host": dict(type="str"),
                    "hostname": dict(type="str"),
                    "region": dict(type="str"),
                },
            ),
        },
    ),
    "usage_model": dict(type="str", choices=["standard", "bundled", "unbound"]),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=WorkerVersion)


if __name__ == "__main__":
    main()
