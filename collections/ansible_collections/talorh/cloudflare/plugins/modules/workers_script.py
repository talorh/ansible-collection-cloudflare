#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: workers_script
short_description: Manage Cloudflare Workers
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Uploads a Worker with its code, settings, bindings and static files, and sends all traffic to the new
    version.
  - To move traffic over in steps, use M(talorh.cloudflare.worker_version) and
    M(talorh.cloudflare.workers_deployment).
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
  script_name:
    description:
      - The name of the Worker. Use lowercase letters, numbers and hyphens.
    type: str
    required: true
  assets:
    description:
      - Static files to serve with the Worker.
    type: dict
    suboptions:
      config:
        description:
          - Configuration for assets within a Worker.
        type: dict
        suboptions:
          base_path:
            description:
              - The public URL path prefix under which assets are served. A null request value resets it to
                V(/); responses represent the root as V(/). All versions in a gradual deployment must use the
                same canonical value. To change it, first deploy the version containing the change at 100%.
            type: str
          headers:
            description:
              - The content of a V(_headers) file.
            type: str
          html_handling:
            description:
              - Determines the redirects and rewrites of requests for HTML content.
            type: str
            choices:
              - auto-trailing-slash
              - force-trailing-slash
              - drop-trailing-slash
              - none
          not_found_handling:
            description:
              - Determines the response when a request does not match a static asset, and there is no Worker
                script.
            type: str
            choices:
              - none
              - 404-page
              - single-page-application
          redirects:
            description:
              - The content of a V(_redirects) file.
            type: str
          run_worker_first:
            description:
              - When a boolean true, requests will always invoke the Worker script. Otherwise, attempt to
                serve an asset matching the request, falling back to the Worker script. When a list of
                strings, contains path rules to control routing to either the Worker or assets. Glob (*) and
                negative (!) rules are supported. Rules must start with either '/' or '!/'. At least one
                non-negative rule must be provided, and negative rules have higher precedence than
                non-negative rules.
            type: raw
          serve_directly:
            description:
              - When true and the incoming request matches an asset, that will be served instead of invoking
                the Worker script. When false, requests will always invoke the Worker script.
              - Deprecated by Cloudflare. This attribute is deprecated.
            type: bool
      directory:
        description:
          - The folder that holds the static files.
        type: path
  bindings:
    description:
      - Every binding, which gives the Worker access to other services, variables and secrets. A binding that
        isn't in the list is removed.
    type: list
    elements: dict
    suboptions:
      algorithm:
        description:
          - Algorithm-specific key parameters. L(Learn more,
            https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/importKey#algorithm).
        type: str
      allowed_destination_addresses:
        description:
          - List of allowed destination addresses.
        type: list
        elements: str
      allowed_sender_addresses:
        description:
          - List of allowed sender addresses.
        type: list
        elements: str
      app_id:
        description:
          - ID of the Flagship app to bind to for feature flag evaluation.
        type: str
      bucket_name:
        description:
          - R2 bucket to bind to.
        type: str
      certificate_id:
        description:
          - Identifier of the certificate to bind to.
          - You can use a name in place of an ID.
        type: str
      class_name:
        description:
          - The exported class name of the Durable Object.
        type: str
      database_id:
        description:
          - Identifier of the D1 database to bind to.
          - You can use a name in place of an ID.
        type: str
      dataset:
        description:
          - The name of the dataset to bind to.
        type: str
      destination_address:
        description:
          - Destination address for the email.
        type: str
      dispatch_namespace:
        description:
          - The dispatch namespace the Durable Object script belongs to.
        type: str
      entrypoint:
        description:
          - Entrypoint to invoke on the target Worker.
        type: str
      environment:
        description:
          - The environment of the script_name to bind to.
        type: str
      format:
        description:
          - Data format of the key. L(Learn more,
            https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/importKey#format).
        type: str
        choices:
          - raw
          - pkcs8
          - spki
          - jwk
      id:
        description:
          - Identifier of the D1 database to bind to.
        type: str
      index_name:
        description:
          - Name of the Vectorize index to bind to.
        type: str
      instance_name:
        description:
          - The user-chosen instance name. Must exist at deploy time. The worker can search, chat, update, and
            manage items/jobs on this instance.
        type: str
      json:
        description:
          - The value, when the type is O(bindings.json). This can be any kind of data.
        type: raw
      jurisdiction:
        description:
          - The L(jurisdiction,
            https://developers.cloudflare.com/r2/reference/data-location/#jurisdictional-restrictions) of the
            R2 bucket.
        type: str
        choices:
          - eu
          - fedramp
          - fedramp-high
          - us
      key_base64:
        description:
          - The key in Base64, when O(bindings.format) is V(raw), V(pkcs8) or V(spki).
        type: str
      key_jwk:
        description:
          - The key as a JSON Web Key, when O(bindings.format) is V(jwk).
        type: raw
      name:
        description:
          - The name of the binding in the code.
        type: str
        required: true
      namespace:
        description:
          - The namespace the instance belongs to. Defaults to "default" if omitted. Customers who don't use
            namespaces can simply omit this field.
        type: str
      namespace_id:
        description:
          - Namespace identifier tag.
          - You can use a name in place of an ID.
        type: str
      network_id:
        description:
          - Identifier of the network to bind to. Only "cf1:network" is currently supported. Mutually
            exclusive with tunnel_id.
        type: str
      old_name:
        description:
          - The old name of the inherited binding. If set, the binding will be renamed from
            O(bindings.old_name) to O(bindings.name) in the new version. If not set, the binding will keep the
            same name between versions.
        type: str
      outbound:
        description:
          - Outbound worker.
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
          - The name of the file containing the data content. Only accepted for V(service worker syntax)
            Workers.
        type: str
      pipeline:
        description:
          - Name of the Pipeline to bind to.
        type: str
      queue_name:
        description:
          - Name of the Queue to bind to.
        type: str
      retry:
        description:
          - Retry policy for calls made to the Durable Object through this binding. Omitted or null properties
            use the runtime defaults. These limits are upper bounds and do not enable retries for otherwise
            ineligible calls.
        type: dict
        suboptions:
          max_attempts:
            description:
              - Maximum number of retries after the initial request, not the total number of attempts.
                Defaults to 4. Zero disables retries.
              - Between 0 and 10.
            type: int
          timeout_ms:
            description:
              - Retry timeout in milliseconds, measured from the start of the call. No retry starts after it
                expires, and a retry still running when it expires is cancelled. This is not a request
                timeout; it does not limit the initial request, which is still subject to any timeouts set by
                your Worker. Defaults to 10000.
              - Between 500 and 60000.
            type: int
      script_name:
        description:
          - The script where the Durable Object is defined, if it is external to this Worker.
        type: str
      secret_name:
        description:
          - Name of the secret in the store.
        type: str
      service:
        description:
          - Name of Worker to bind to.
        type: str
      service_id:
        description:
          - Identifier of the VPC service to bind to.
          - You can use a name in place of an ID.
        type: str
      simple:
        description:
          - A simple rate limit.
        type: dict
        suboptions:
          limit:
            description:
              - The rate limit value.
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
              - The rate limit period in seconds.
            type: int
            required: true
      store_id:
        description:
          - ID of the store containing the secret.
          - You can use a name in place of an ID.
        type: str
      stream:
        description:
          - ID of a K2 stream owned by the account deploying the Worker.
        type: str
      text:
        description:
          - The value of a variable, when the type is V(plain_text). Use O(bindings.secret) for a secret.
        type: str
      tunnel_id:
        description:
          - UUID of the Cloudflare Tunnel to bind to. Mutually exclusive with network_id.
          - You can use a name in place of an ID.
        type: str
      type:
        description:
          - The kind of binding, which decides the other options you need.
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
          - tail_consumer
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
          - Allowed operations with the key. L(Learn more,
            https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/importKey#keyUsages).
        type: list
        elements: str
        choices:
          - encrypt
          - decrypt
          - sign
          - verify
          - deriveKey
          - deriveBits
          - wrapKey
          - unwrapKey
      version_id:
        description:
          - Identifier for the version to inherit the binding from. This can be a version ID, or the literal
            "latest" to inherit from the most recently uploaded version, which may not be the deployed
            version. Defaults to "latest". Only the Workers API version endpoints under
            V(/accounts/{account_id}/workers/workers/{worker_id}/versions) accept a version ID. Other
            endpoints, including script upload and script version upload, accept only "latest" and reject a
            version ID with error 10057.
        type: str
      workflow_name:
        description:
          - Name of the Workflow to bind to.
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
  code_update_strategy:
    description:
      - Choose whether to apply Durable Object code updates immediately or defer them. When omitted, the
        default strategy applies.
    type: dict
    suboptions:
      max_delay:
        description:
          - Set the maximum number of seconds to wait before forcing the update. When omitted, the default
            maximum delay applies.
          - Between 0 and 86400.
        type: float
      mode:
        description:
          - Apply Durable Object code updates immediately.
        type: str
        choices:
          - immediate
          - deferred
        required: true
  compatibility_date:
    description:
      - The date that decides which runtime changes the Worker gets, such as V(2026-12-01).
    type: str
  compatibility_flags:
    description:
      - Features of the runtime to turn on or off.
    type: list
    elements: str
  limits:
    description:
      - Limits to apply for this Worker.
    type: dict
    suboptions:
      cpu_ms:
        description:
          - The amount of CPU time this Worker can use in milliseconds.
        type: int
      subrequests:
        description:
          - The number of subrequests this Worker can make per request.
        type: int
  logpush:
    description:
      - Whether Logpush is turned on for the Worker.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  main_module:
    description:
      - The name of the file that runs first.
    type: str
  migrations:
    description:
      - Changes to Durable Object classes. The module skips them when V(migrations.new_tag) has already been
        applied.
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
  observability:
    description:
      - Observability settings for the Worker.
    type: dict
    suboptions:
      agents:
        description:
          - Agents observability settings for the Worker.
        type: dict
        suboptions:
          enabled:
            description:
              - Whether Agents observability is enabled for the Worker.
            type: bool
          head_sampling_rate:
            description:
              - The sampling rate for Agents observability. From 0 to 1 (1 = 100%, 0.1 = 10%). Defaults to the
                root head_sampling_rate.
            type: float
          persist:
            description:
              - Whether Agents observability data is persisted for the Worker.
              - Cloudflare uses V(true) if you never set it.
            type: bool
      enabled:
        description:
          - Whether observability is enabled for the Worker.
        type: bool
        required: true
      head_sampling_rate:
        description:
          - The sampling rate for incoming requests. From 0 to 1 (1 = 100%, 0.1 = 10%). Default is 1.
        type: float
      issues:
        description:
          - Real-time Issues settings for the Worker.
        type: dict
        suboptions:
          enabled:
            description:
              - Whether real-time Issues are enabled for the Worker.
            type: bool
      logs:
        description:
          - Log settings for the Worker.
        type: dict
        suboptions:
          destinations:
            description:
              - A list of destinations where logs will be exported to.
            type: list
            elements: str
          enabled:
            description:
              - Whether logs are enabled for the Worker.
            type: bool
            required: true
          head_sampling_rate:
            description:
              - The sampling rate for logs. From 0 to 1 (1 = 100%, 0.1 = 10%). Default is 1.
            type: float
          invocation_logs:
            description:
              - Whether L(invocation logs,
                https://developers.cloudflare.com/workers/observability/logs/workers-logs/#invocation-logs)
                are enabled for the Worker.
            type: bool
            required: true
          persist:
            description:
              - Whether log persistence is enabled for the Worker.
              - Cloudflare uses V(true) if you never set it.
            type: bool
      redact_query_string:
        description:
          - Whether query strings are removed from request URLs in logs and traces.
          - Cloudflare uses V(false) if you never set it.
        type: bool
      traces:
        description:
          - Trace settings for the Worker.
        type: dict
        suboptions:
          destinations:
            description:
              - A list of destinations where traces will be exported to.
            type: list
            elements: str
          enabled:
            description:
              - Whether traces are enabled for the Worker.
            type: bool
          head_sampling_rate:
            description:
              - The sampling rate for traces. From 0 to 1 (1 = 100%, 0.1 = 10%). Default is 1.
            type: float
          persist:
            description:
              - Whether trace persistence is enabled for the Worker.
              - Cloudflare uses V(true) if you never set it.
            type: bool
          propagation_policy:
            description:
              - Controls how inbound trace context (traceparent/tracestate) headers on incoming requests are
                handled. "authenticated" (default) honors inbound trace context only when accompanied by a
                valid trace auth token. "accept" unconditionally accepts inbound trace context. Requires the
                trace propagation feature to be enabled.
            type: str
  placement:
    description:
      - Configuration for L(Smart Placement,
        https://developers.cloudflare.com/workers/configuration/smart-placement). Specify mode='smart' for
        Smart Placement, or mode='targeted' with one target for targeted placement. The top-level region,
        hostname and host are not supported.
    type: dict
    suboptions:
      host:
        description:
          - 'Not supported: setting it fails validation. Use mode=''targeted'' and target = [{ host =
            "db.example.com:5432" }] instead.'
        type: str
      hostname:
        description:
          - 'Not supported: setting it fails validation. Use mode=''targeted'' and target = [{ hostname =
            "api.example.com" }] instead.'
        type: str
      mode:
        description:
          - Placement mode. "smart" enables L(Smart Placement,
            https://developers.cloudflare.com/workers/configuration/smart-placement). "targeted" runs the
            Worker near the one entry in target, which is required.
        type: str
        choices:
          - smart
          - targeted
      region:
        description:
          - 'Not supported: setting it fails validation. Use mode=''targeted'' and target = [{ region =
            "aws:us-east-1" }] instead.'
        type: str
      target:
        description:
          - Array of placement targets (currently limited to single target). Requires mode='targeted'.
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
  tail_consumers:
    description:
      - List of Workers that will consume logs from the attached Worker.
    type: list
    elements: dict
    suboptions:
      environment:
        description:
          - Optional environment if the Worker utilizes one.
        type: str
      namespace:
        description:
          - Optional dispatch namespace the script belongs to.
        type: str
      service:
        description:
          - Name of Worker that is to be the consumer.
        type: str
        required: true
  usage_model:
    description:
      - Usage model for the Worker invocations.
      - Cloudflare uses V(standard) if you never set it.
    type: str
    choices:
      - standard
      - bundled
      - unbound
  files:
    description:
      - The files of the Worker. The first one runs unless you set O(main_module).
      - Required when the object doesn't exist yet.
    type: list
    elements: dict
    suboptions:
      name:
        description:
          - The name of the file, as other files import it.
        type: str
        required: true
      content:
        description:
          - The code. Set this or V(files.src).
        type: str
      src:
        description:
          - The path of the file. Use this for WebAssembly and other files that aren't text.
        type: path
      content_type:
        description:
          - The type of the file. The module works it out from the name when you leave this out.
        type: str
  force:
    description:
      - Whether to delete the Worker even when other Workers depend on it. Only used with V(state=absent).
    type: bool
  message:
    description:
      - A note to save with the new version.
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
      - Whether the Worker should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - Options you leave out keep the value they have now, even though Cloudflare replaces every setting when it
    gets a new version.
  - Files are read on the host that runs the module. That is the control node or execution environment when
    you use C(connection=local).
  - Cloudflare never says which static files a Worker has. The module saves a fingerprint of them in the
    version tag, so a version deployed with another tool is replaced.
  - The API token needs the C(Workers Scripts Write) permission.
seealso:
  - name: Cloudflare documentation for Workers
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/workers/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Upload a Worker with a variable, a secret and a KV namespace
  talorh.cloudflare.workers_script:
    account_id: Example Bank
    script_name: orders-api
    files:
      - name: index.js
        src: '{{ playbook_dir }}/files/orders-api/index.js'
    compatibility_date: '2026-12-01'
    observability:
      enabled: true
      logs:
        enabled: true
        invocation_logs: true
    bindings:
      - type: plain_text
        name: ENVIRONMENT
        text: production
      - type: secret_text
        name: PAYMENT_KEY
        secret: '{{ vault_payment_key }}'
      - type: kv_namespace
        name: SETTINGS
        namespace_id: '{{ settings_namespace.id }}'
    message: Deployed by Ansible
    state: present
- name: Upload a static website
  talorh.cloudflare.workers_script:
    account_id: Example Bank
    script_name: docs-site
    files:
      - name: index.js
        content: |
          export default { fetch: (request, env) => env.ASSETS.fetch(request) };
    compatibility_date: '2026-12-01'
    bindings:
      - type: assets
        name: ASSETS
    assets:
      directory: '{{ playbook_dir }}/files/docs-site'
      config:
        not_found_handling: 404-page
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
        - Identifier.
      returned: when Cloudflare returns it
      type: str
    assets:
      description:
        - Static files to serve with the Worker.
      returned: when Cloudflare returns it
      type: dict
      contains:
        asset_manifest_sha256:
          description:
            - The SHA-256 hash of the asset manifest of files to upload.
          returned: when Cloudflare returns it
          type: str
        config:
          description:
            - Configuration for assets within a Worker.
          returned: when Cloudflare returns it
          type: dict
          contains:
            base_path:
              description:
                - The public URL path prefix under which assets are served. A null request value resets it to
                  V(/); responses represent the root as V(/). All versions in a gradual deployment must use
                  the same canonical value. To change it, first deploy the version containing the change at
                  100%.
              returned: when Cloudflare returns it
              type: str
            headers:
              description:
                - The content of a V(_headers) file.
              returned: when Cloudflare returns it
              type: str
            html_handling:
              description:
                - Determines the redirects and rewrites of requests for HTML content.
              returned: when Cloudflare returns it
              type: str
            not_found_handling:
              description:
                - Determines the response when a request does not match a static asset, and there is no Worker
                  script.
              returned: when Cloudflare returns it
              type: str
            redirects:
              description:
                - The content of a V(_redirects) file.
              returned: when Cloudflare returns it
              type: str
            run_worker_first:
              description:
                - When a boolean true, requests will always invoke the Worker script. Otherwise, attempt to
                  serve an asset matching the request, falling back to the Worker script. When a list of
                  strings, contains path rules to control routing to either the Worker or assets. Glob (*) and
                  negative (!) rules are supported. Rules must start with either '/' or '!/'. At least one
                  non-negative rule must be provided, and negative rules have higher precedence than
                  non-negative rules.
              returned: when Cloudflare returns it
              type: raw
            serve_directly:
              description:
                - When true and the incoming request matches an asset, that will be served instead of invoking
                  the Worker script. When false, requests will always invoke the Worker script.
              returned: when Cloudflare returns it
              type: bool
        directory:
          description:
            - The folder that holds the static files.
          returned: when Cloudflare returns it
          type: path
    bindings:
      description:
        - Every binding, which gives the Worker access to other services, variables and secrets. A binding
          that isn't in the list is removed.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        algorithm:
          description:
            - Algorithm-specific key parameters. L(Learn more,
              https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/importKey#algorithm).
          returned: when Cloudflare returns it
          type: str
        allowed_destination_addresses:
          description:
            - List of allowed destination addresses.
          returned: when Cloudflare returns it
          type: list
          elements: str
        allowed_sender_addresses:
          description:
            - List of allowed sender addresses.
          returned: when Cloudflare returns it
          type: list
          elements: str
        app_id:
          description:
            - ID of the Flagship app to bind to for feature flag evaluation.
          returned: when Cloudflare returns it
          type: str
        bucket_name:
          description:
            - R2 bucket to bind to.
          returned: when Cloudflare returns it
          type: str
        certificate_id:
          description:
            - Identifier of the certificate to bind to.
          returned: when Cloudflare returns it
          type: str
        class_name:
          description:
            - The exported class name of the Durable Object.
          returned: when Cloudflare returns it
          type: str
        database_id:
          description:
            - Identifier of the D1 database to bind to.
          returned: when Cloudflare returns it
          type: str
        dataset:
          description:
            - The name of the dataset to bind to.
          returned: when Cloudflare returns it
          type: str
        destination_address:
          description:
            - Destination address for the email.
          returned: when Cloudflare returns it
          type: str
        dispatch_namespace:
          description:
            - The dispatch namespace the Durable Object script belongs to.
          returned: when Cloudflare returns it
          type: str
        entrypoint:
          description:
            - Entrypoint to invoke on the target Worker.
          returned: when Cloudflare returns it
          type: str
        environment:
          description:
            - The environment of the script_name to bind to.
          returned: when Cloudflare returns it
          type: str
        format:
          description:
            - Data format of the key. L(Learn more,
              https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/importKey#format).
          returned: when Cloudflare returns it
          type: str
        id:
          description:
            - Identifier of the D1 database to bind to.
          returned: when Cloudflare returns it
          type: str
        index_name:
          description:
            - Name of the Vectorize index to bind to.
          returned: when Cloudflare returns it
          type: str
        instance_name:
          description:
            - The user-chosen instance name. Must exist at deploy time. The worker can search, chat, update,
              and manage items/jobs on this instance.
          returned: when Cloudflare returns it
          type: str
        json:
          description:
            - The value, when the type is V(json). This can be any kind of data.
          returned: when Cloudflare returns it
          type: raw
        jurisdiction:
          description:
            - The L(jurisdiction,
              https://developers.cloudflare.com/r2/reference/data-location/#jurisdictional-restrictions) of
              the R2 bucket.
          returned: when Cloudflare returns it
          type: str
        key_base64:
          description:
            - The key in Base64, when V(format) is V(raw), V(pkcs8) or V(spki).
          returned: when Cloudflare returns it
          type: str
        key_jwk:
          description:
            - The key as a JSON Web Key, when V(format) is V(jwk).
          returned: when Cloudflare returns it
          type: raw
        name:
          description:
            - The name of the binding in the code.
          returned: when Cloudflare returns it
          type: str
        namespace:
          description:
            - The namespace the instance belongs to. Defaults to "default" if omitted. Customers who don't use
              namespaces can simply omit this field.
          returned: when Cloudflare returns it
          type: str
        namespace_id:
          description:
            - Namespace identifier tag.
          returned: when Cloudflare returns it
          type: str
        network_id:
          description:
            - Identifier of the network to bind to. Only "cf1:network" is currently supported. Mutually
              exclusive with tunnel_id.
          returned: when Cloudflare returns it
          type: str
        old_name:
          description:
            - The old name of the inherited binding. If set, the binding will be renamed from V(old_name) to
              V(name) in the new version. If not set, the binding will keep the same name between versions.
          returned: when Cloudflare returns it
          type: str
        outbound:
          description:
            - Outbound worker.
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
            - The name of the file containing the data content. Only accepted for V(service worker syntax)
              Workers.
          returned: when Cloudflare returns it
          type: str
        pipeline:
          description:
            - Name of the Pipeline to bind to.
          returned: when Cloudflare returns it
          type: str
        queue_name:
          description:
            - Name of the Queue to bind to.
          returned: when Cloudflare returns it
          type: str
        retry:
          description:
            - Retry policy for calls made to the Durable Object through this binding. Omitted or null
              properties use the runtime defaults. These limits are upper bounds and do not enable retries for
              otherwise ineligible calls.
          returned: when Cloudflare returns it
          type: dict
          contains:
            max_attempts:
              description:
                - Maximum number of retries after the initial request, not the total number of attempts.
                  Defaults to 4. Zero disables retries.
              returned: when Cloudflare returns it
              type: int
            timeout_ms:
              description:
                - Retry timeout in milliseconds, measured from the start of the call. No retry starts after it
                  expires, and a retry still running when it expires is cancelled. This is not a request
                  timeout; it does not limit the initial request, which is still subject to any timeouts set
                  by your Worker. Defaults to 10000.
              returned: when Cloudflare returns it
              type: int
        script_name:
          description:
            - The script where the Durable Object is defined, if it is external to this Worker.
          returned: when Cloudflare returns it
          type: str
        secret_name:
          description:
            - Name of the secret in the store.
          returned: when Cloudflare returns it
          type: str
        service:
          description:
            - Name of Worker to bind to.
          returned: when Cloudflare returns it
          type: str
        service_id:
          description:
            - Identifier of the VPC service to bind to.
          returned: when Cloudflare returns it
          type: str
        simple:
          description:
            - A simple rate limit.
          returned: when Cloudflare returns it
          type: dict
          contains:
            limit:
              description:
                - The rate limit value.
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
                - The rate limit period in seconds.
              returned: when Cloudflare returns it
              type: int
        store_id:
          description:
            - ID of the store containing the secret.
          returned: when Cloudflare returns it
          type: str
        stream:
          description:
            - ID of a K2 stream owned by the account deploying the Worker.
          returned: when Cloudflare returns it
          type: str
        text:
          description:
            - The value of a variable, when the type is V(plain_text). Use V(secret) for a secret.
          returned: when Cloudflare returns it
          type: str
        tunnel_id:
          description:
            - UUID of the Cloudflare Tunnel to bind to. Mutually exclusive with network_id.
          returned: when Cloudflare returns it
          type: str
        type:
          description:
            - The kind of binding, which decides the other options you need.
          returned: when Cloudflare returns it
          type: str
        usages:
          description:
            - Allowed operations with the key. L(Learn more,
              https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/importKey#keyUsages).
          returned: when Cloudflare returns it
          type: list
          elements: str
        version_id:
          description:
            - Identifier for the version to inherit the binding from. This can be a version ID, or the literal
              "latest" to inherit from the most recently uploaded version, which may not be the deployed
              version. Defaults to "latest". Only the Workers API version endpoints under
              V(/accounts/{account_id}/workers/workers/{worker_id}/versions) accept a version ID. Other
              endpoints, including script upload and script version upload, accept only "latest" and reject a
              version ID with error 10057.
          returned: when Cloudflare returns it
          type: str
        workflow_name:
          description:
            - Name of the Workflow to bind to.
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
    code_update_strategy:
      description:
        - Choose whether to apply Durable Object code updates immediately or defer them. When omitted, the
          default strategy applies.
      returned: when Cloudflare returns it
      type: dict
      contains:
        max_delay:
          description:
            - Set the maximum number of seconds to wait before forcing the update. When omitted, the default
              maximum delay applies.
          returned: when Cloudflare returns it
          type: float
        mode:
          description:
            - Apply Durable Object code updates immediately.
          returned: when Cloudflare returns it
          type: str
    compatibility_date:
      description:
        - The date that decides which runtime changes the Worker gets, such as V(2026-12-01).
      returned: when Cloudflare returns it
      type: str
      sample: '2021-01-01'
    compatibility_flags:
      description:
        - Features of the runtime to turn on or off.
      returned: when Cloudflare returns it
      type: list
      elements: str
    created_on:
      description:
        - When the script was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2017-01-01T00:00:00Z'
    etag:
      description:
        - Hashed script content, can be used in a If-None-Match header when updating.
      returned: when Cloudflare returns it
      type: str
      sample: ea95132c15732412d22c1476fa83f27a
    force:
      description:
        - Whether to delete the Worker even when other Workers depend on it. Only used with V(state=absent).
      returned: when Cloudflare returns it
      type: bool
    handlers:
      description:
        - The names of handlers exported as part of the default export.
      returned: when Cloudflare returns it
      type: list
      elements: str
    has_assets:
      description:
        - Whether a Worker contains assets.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    has_modules:
      description:
        - Whether a Worker contains modules.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    last_deployed_from:
      description:
        - The client most recently used to deploy this Worker.
      returned: when Cloudflare returns it
      type: str
      sample: wrangler
    limits:
      description:
        - Limits to apply for this Worker.
      returned: when Cloudflare returns it
      type: dict
      contains:
        cpu_ms:
          description:
            - The amount of CPU time this Worker can use in milliseconds.
          returned: when Cloudflare returns it
          type: int
        subrequests:
          description:
            - The number of subrequests this Worker can make per request.
          returned: when Cloudflare returns it
          type: int
    logpush:
      description:
        - Whether Logpush is turned on for the Worker.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    main_module:
      description:
        - The name of the file that runs first.
      returned: when Cloudflare returns it
      type: str
    migration_tag:
      description:
        - The tag of the Durable Object migration that was most recently applied for this Worker.
      returned: when Cloudflare returns it
      type: str
      sample: v1
    migrations:
      description:
        - Changes to Durable Object classes. The module skips them when V(migrations.new_tag) has already been
          applied.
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
    modified_on:
      description:
        - When the script was last modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2017-01-01T00:00:00Z'
    named_handlers:
      description:
        - Named exports, such as Durable Object class implementations and named entrypoints.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        handlers:
          description:
            - The names of handlers exported as part of the named export.
          returned: when Cloudflare returns it
          type: list
          elements: str
        name:
          description:
            - The name of the export.
          returned: when Cloudflare returns it
          type: str
    observability:
      description:
        - Observability settings for the Worker.
      returned: when Cloudflare returns it
      type: dict
      contains:
        agents:
          description:
            - Agents observability settings for the Worker.
          returned: when Cloudflare returns it
          type: dict
          contains:
            enabled:
              description:
                - Whether Agents observability is enabled for the Worker.
              returned: when Cloudflare returns it
              type: bool
            head_sampling_rate:
              description:
                - The sampling rate for Agents observability. From 0 to 1 (1 = 100%, 0.1 = 10%). Defaults to
                  the root head_sampling_rate.
              returned: when Cloudflare returns it
              type: float
            persist:
              description:
                - Whether Agents observability data is persisted for the Worker.
              returned: when Cloudflare returns it
              type: bool
        enabled:
          description:
            - Whether observability is enabled for the Worker.
          returned: when Cloudflare returns it
          type: bool
        head_sampling_rate:
          description:
            - The sampling rate for incoming requests. From 0 to 1 (1 = 100%, 0.1 = 10%). Default is 1.
          returned: when Cloudflare returns it
          type: float
        issues:
          description:
            - Real-time Issues settings for the Worker.
          returned: when Cloudflare returns it
          type: dict
          contains:
            enabled:
              description:
                - Whether real-time Issues are enabled for the Worker.
              returned: when Cloudflare returns it
              type: bool
        logs:
          description:
            - Log settings for the Worker.
          returned: when Cloudflare returns it
          type: dict
          contains:
            destinations:
              description:
                - A list of destinations where logs will be exported to.
              returned: when Cloudflare returns it
              type: list
              elements: str
            enabled:
              description:
                - Whether logs are enabled for the Worker.
              returned: when Cloudflare returns it
              type: bool
            head_sampling_rate:
              description:
                - The sampling rate for logs. From 0 to 1 (1 = 100%, 0.1 = 10%). Default is 1.
              returned: when Cloudflare returns it
              type: float
            invocation_logs:
              description:
                - Whether L(invocation logs,
                  https://developers.cloudflare.com/workers/observability/logs/workers-logs/#invocation-logs)
                  are enabled for the Worker.
              returned: when Cloudflare returns it
              type: bool
            persist:
              description:
                - Whether log persistence is enabled for the Worker.
              returned: when Cloudflare returns it
              type: bool
        redact_query_string:
          description:
            - Whether query strings are removed from request URLs in logs and traces.
          returned: when Cloudflare returns it
          type: bool
        traces:
          description:
            - Trace settings for the Worker.
          returned: when Cloudflare returns it
          type: dict
          contains:
            destinations:
              description:
                - A list of destinations where traces will be exported to.
              returned: when Cloudflare returns it
              type: list
              elements: str
            enabled:
              description:
                - Whether traces are enabled for the Worker.
              returned: when Cloudflare returns it
              type: bool
            head_sampling_rate:
              description:
                - The sampling rate for traces. From 0 to 1 (1 = 100%, 0.1 = 10%). Default is 1.
              returned: when Cloudflare returns it
              type: float
            persist:
              description:
                - Whether trace persistence is enabled for the Worker.
              returned: when Cloudflare returns it
              type: bool
            propagation_policy:
              description:
                - Controls how inbound trace context (traceparent/tracestate) headers on incoming requests are
                  handled. "authenticated" (default) honors inbound trace context only when accompanied by a
                  valid trace auth token. "accept" unconditionally accepts inbound trace context. Requires the
                  trace propagation feature to be enabled.
              returned: when Cloudflare returns it
              type: str
    placement:
      description:
        - Configuration for L(Smart Placement,
          https://developers.cloudflare.com/workers/configuration/smart-placement). Specify mode='smart' for
          Smart Placement, or mode='targeted' with one target for targeted placement. The top-level region,
          hostname and host are not supported.
      returned: when Cloudflare returns it
      type: dict
      contains:
        host:
          description:
            - 'Not supported: setting it fails validation. Use mode=''targeted'' and target = [{ host =
              "db.example.com:5432" }] instead.'
          returned: when Cloudflare returns it
          type: str
        hostname:
          description:
            - 'Not supported: setting it fails validation. Use mode=''targeted'' and target = [{ hostname =
              "api.example.com" }] instead.'
          returned: when Cloudflare returns it
          type: str
        last_analyzed_at:
          description:
            - The last time the script was analyzed for L(Smart Placement,
              https://developers.cloudflare.com/workers/configuration/smart-placement).
          returned: when Cloudflare returns it
          type: str
        mode:
          description:
            - Placement mode. "smart" enables L(Smart Placement,
              https://developers.cloudflare.com/workers/configuration/smart-placement). "targeted" runs the
              Worker near the one entry in target, which is required.
          returned: when Cloudflare returns it
          type: str
        region:
          description:
            - 'Not supported: setting it fails validation. Use mode=''targeted'' and target = [{ region =
              "aws:us-east-1" }] instead.'
          returned: when Cloudflare returns it
          type: str
        status:
          description:
            - Status of L(Smart Placement,
              https://developers.cloudflare.com/workers/configuration/smart-placement).
          returned: when Cloudflare returns it
          type: str
        target:
          description:
            - Array of placement targets (currently limited to single target). Requires mode='targeted'.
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
    placement_mode:
      description:
        - The placement mode.
      returned: when Cloudflare returns it
      type: str
    placement_status:
      description:
        - The placement status.
      returned: when Cloudflare returns it
      type: str
    startup_time_ms:
      description:
        - The startup time ms.
      returned: when Cloudflare returns it
      type: int
      sample: 10
    tail_consumers:
      description:
        - List of Workers that will consume logs from the attached Worker.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        environment:
          description:
            - Optional environment if the Worker utilizes one.
          returned: when Cloudflare returns it
          type: str
        namespace:
          description:
            - Optional dispatch namespace the script belongs to.
          returned: when Cloudflare returns it
          type: str
        service:
          description:
            - Name of Worker that is to be the consumer.
          returned: when Cloudflare returns it
          type: str
    usage_model:
      description:
        - Usage model for the Worker invocations.
      returned: when Cloudflare returns it
      type: str
      sample: standard
    files:
      description:
        - The files of the Worker. The first one runs unless you set V(main_module).
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        name:
          description:
            - The name of the file, as other files import it.
          returned: when Cloudflare returns it
          type: str
        content:
          description:
            - The code. Set this or V(files.src).
          returned: when Cloudflare returns it
          type: str
        src:
          description:
            - The path of the file. Use this for WebAssembly and other files that aren't text.
          returned: when Cloudflare returns it
          type: path
        content_type:
          description:
            - The type of the file. The module works it out from the name when you leave this out.
          returned: when Cloudflare returns it
          type: str
    message:
      description:
        - A note to save with the new version.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.workers import WorkerScript
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "workers_script",
    "fields": {
        "assets": {
            "fields": {
                "config": {
                    "fields": {
                        "base_path": {},
                        "headers": {},
                        "html_handling": {"nocase": True},
                        "not_found_handling": {"nocase": True},
                        "redirects": {},
                        "run_worker_first": {},
                        "serve_directly": {},
                    }
                },
                "directory": {},
            }
        },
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
                "database_id": {"ref": "d1_database"},
                "dataset": {},
                "destination_address": {},
                "dispatch_namespace": {},
                "entrypoint": {},
                "environment": {},
                "format": {"nocase": True},
                "id": {},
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
                "retry": {"fields": {"max_attempts": {}, "timeout_ms": {}}},
                "script_name": {},
                "secret_name": {},
                "service": {},
                "service_id": {"ref": "vpc_service"},
                "simple": {"fields": {"limit": {}, "mitigation_timeout": {}, "period": {}}},
                "store_id": {"ref": "secrets_store"},
                "stream": {},
                "text": {"hidden": True},
                "tunnel_id": {"ref": "tunnel"},
                "type": {"nocase": True},
                "usages": {"unordered": True, "nocase": True},
                "version_id": {},
                "workflow_name": {},
            },
        },
        "cache_options": {"hidden": True, "fields": {"cross_version_cache": {}, "enabled": {}}},
        "code_update_strategy": {"hidden": True, "fields": {"max_delay": {}, "mode": {"nocase": True}}},
        "compatibility_date": {},
        "compatibility_flags": {"unordered": True},
        "limits": {"hidden": True, "fields": {"cpu_ms": {}, "subrequests": {}}},
        "logpush": {},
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
        "observability": {
            "fields": {
                "agents": {"fields": {"enabled": {}, "head_sampling_rate": {}, "persist": {}}},
                "enabled": {},
                "head_sampling_rate": {},
                "issues": {"fields": {"enabled": {}}},
                "logs": {
                    "fields": {
                        "destinations": {},
                        "enabled": {},
                        "head_sampling_rate": {},
                        "invocation_logs": {},
                        "persist": {},
                    }
                },
                "redact_query_string": {},
                "traces": {
                    "fields": {
                        "destinations": {},
                        "enabled": {},
                        "head_sampling_rate": {},
                        "persist": {},
                        "propagation_policy": {},
                    }
                },
            }
        },
        "placement": {
            "fields": {
                "host": {},
                "hostname": {},
                "mode": {"nocase": True},
                "region": {},
                "target": {"fields": {"host": {}, "hostname": {}, "region": {}}},
            }
        },
        "tail_consumers": {"unordered": True, "fields": {"environment": {}, "namespace": {}, "service": {}}},
        "usage_model": {"nocase": True},
        "files": {"unordered": True, "fields": {"name": {}, "content": {}}},
    },
    "create": ["PUT", "/accounts/{account_id}/workers/scripts/{script_name}"],
    "read": ["GET", "/accounts/{account_id}/workers/scripts/{script_name}/content/v2"],
    "update": ["PUT", "/accounts/{account_id}/workers/scripts/{script_name}"],
    "delete": ["DELETE", "/accounts/{account_id}/workers/scripts/{script_name}"],
    "id": "script_name",
    "required": ["files"],
    "defaults": {"logpush": False, "usage_model": "standard"},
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
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "script_name": dict(type="str", required=True),
    "assets": dict(
        type="dict",
        options={
            "config": dict(
                type="dict",
                options={
                    "base_path": dict(type="str"),
                    "headers": dict(type="str"),
                    "html_handling": dict(
                        type="str",
                        choices=["auto-trailing-slash", "force-trailing-slash", "drop-trailing-slash", "none"],
                    ),
                    "not_found_handling": dict(type="str", choices=["none", "404-page", "single-page-application"]),
                    "redirects": dict(type="str"),
                    "run_worker_first": dict(type="raw"),
                    "serve_directly": dict(type="bool"),
                },
            ),
            "directory": dict(type="path"),
        },
    ),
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
            "retry": dict(
                type="dict",
                options={
                    "max_attempts": dict(type="int"),
                    "timeout_ms": dict(type="int"),
                },
            ),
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
                    "tail_consumer",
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
            "usages": dict(
                type="list",
                elements="str",
                choices=["encrypt", "decrypt", "sign", "verify", "deriveKey", "deriveBits", "wrapKey", "unwrapKey"],
            ),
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
    "code_update_strategy": dict(
        type="dict",
        options={
            "max_delay": dict(type="float"),
            "mode": dict(type="str", choices=["immediate", "deferred"], required=True),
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
    "logpush": dict(type="bool"),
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
    "observability": dict(
        type="dict",
        options={
            "agents": dict(
                type="dict",
                options={
                    "enabled": dict(type="bool"),
                    "head_sampling_rate": dict(type="float"),
                    "persist": dict(type="bool"),
                },
            ),
            "enabled": dict(type="bool", required=True),
            "head_sampling_rate": dict(type="float"),
            "issues": dict(
                type="dict",
                options={
                    "enabled": dict(type="bool"),
                },
            ),
            "logs": dict(
                type="dict",
                options={
                    "destinations": dict(type="list", elements="str"),
                    "enabled": dict(type="bool", required=True),
                    "head_sampling_rate": dict(type="float"),
                    "invocation_logs": dict(type="bool", required=True),
                    "persist": dict(type="bool"),
                },
            ),
            "redact_query_string": dict(type="bool"),
            "traces": dict(
                type="dict",
                options={
                    "destinations": dict(type="list", elements="str"),
                    "enabled": dict(type="bool"),
                    "head_sampling_rate": dict(type="float"),
                    "persist": dict(type="bool"),
                    "propagation_policy": dict(type="str"),
                },
            ),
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
    "tail_consumers": dict(
        type="list",
        elements="dict",
        options={
            "environment": dict(type="str"),
            "namespace": dict(type="str"),
            "service": dict(type="str", required=True),
        },
    ),
    "usage_model": dict(type="str", choices=["standard", "bundled", "unbound"]),
    "files": dict(
        type="list",
        elements="dict",
        options={
            "name": dict(type="str", required=True),
            "content": dict(type="str"),
            "src": dict(type="path"),
            "content_type": dict(type="str"),
        },
    ),
    "force": dict(type="bool"),
    "message": dict(type="str"),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=WorkerScript)


if __name__ == "__main__":
    main()
