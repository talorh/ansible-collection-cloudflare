#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: worker
short_description: Manage Cloudflare Workers without code
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates a Worker and its settings, without code.
  - Add code with M(talorh.cloudflare.worker_version) and send it traffic with
    M(talorh.cloudflare.workers_deployment).
  - Most people should use M(talorh.cloudflare.workers_script), which does all three.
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
      - The ID of an existing Worker.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  logpush:
    description:
      - Whether logpush is enabled for the Worker.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  name:
    description:
      - The name of the Worker.
      - Required when the object doesn't exist yet.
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
              - Cloudflare uses V(false) if you never set it.
            type: bool
          head_sampling_rate:
            description:
              - The sampling rate for Agents observability. From 0 to 1 (1 = 100%, 0.1 = 10%).
            type: float
          persist:
            description:
              - Whether Agents observability data is persisted for the Worker.
              - Cloudflare uses V(true) if you never set it.
            type: bool
      enabled:
        description:
          - Whether observability is enabled for the Worker.
          - Cloudflare uses V(false) if you never set it.
        type: bool
      head_sampling_rate:
        description:
          - The sampling rate for observability. From 0 to 1 (1 = 100%, 0.1 = 10%).
        type: float
      issues:
        description:
          - Real-time Issues settings for the Worker.
        type: dict
        suboptions:
          enabled:
            description:
              - Whether real-time Issues are enabled for the Worker.
              - Cloudflare uses V(false) if you never set it.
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
              - Cloudflare uses V(false) if you never set it.
            type: bool
          head_sampling_rate:
            description:
              - The sampling rate for logs. From 0 to 1 (1 = 100%, 0.1 = 10%).
            type: float
          invocation_logs:
            description:
              - Whether L(invocation logs,
                https://developers.cloudflare.com/workers/observability/logs/workers-logs/#invocation-logs)
                are enabled for the Worker.
              - Cloudflare uses V(true) if you never set it.
            type: bool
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
              - Cloudflare uses V(false) if you never set it.
            type: bool
          head_sampling_rate:
            description:
              - The sampling rate for traces. From 0 to 1 (1 = 100%, 0.1 = 10%).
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
            choices:
              - authenticated
              - accept
  previews_base_config:
    description:
      - Template configuration used when creating new Previews for this Worker.
    type: dict
    suboptions:
      cache_options:
        description:
          - Cache options used when creating new Previews.
        type: dict
        suboptions:
          cross_version_cache:
            description:
              - Whether cached responses are shared across Worker version uploads. This is independent of
                O(previews_base_config.cache_options.enabled). It can stay true while caching is off, so the
                preference survives turning caching off and back on.
              - Cloudflare uses V(false) if you never set it.
            type: bool
          enabled:
            description:
              - Whether caching is enabled for this Worker.
              - Cloudflare uses V(false) if you never set it.
            type: bool
      env:
        description:
          - Bindings used when creating new Previews, keyed by binding name.
          - Each key is a name you choose. Each value is a dictionary with these keys.
          - C(type) - The kind of resource that the binding provides.
        type: dict
      limits:
        description:
          - Resource limits enforced at runtime for newly created Previews.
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
          - Whether logpush is enabled when creating new Previews.
        type: bool
      observability:
        description:
          - Observability settings used when creating new Previews.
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
                  - Cloudflare uses V(false) if you never set it.
                type: bool
              head_sampling_rate:
                description:
                  - The sampling rate for Agents observability. From 0 to 1 (1 = 100%, 0.1 = 10%).
                type: float
              persist:
                description:
                  - Whether Agents observability data is persisted for the Worker.
                  - Cloudflare uses V(true) if you never set it.
                type: bool
          enabled:
            description:
              - Whether observability is enabled for the Worker.
              - Cloudflare uses V(false) if you never set it.
            type: bool
          head_sampling_rate:
            description:
              - The sampling rate for observability. From 0 to 1 (1 = 100%, 0.1 = 10%).
            type: float
          issues:
            description:
              - Real-time Issues settings for the Worker.
            type: dict
            suboptions:
              enabled:
                description:
                  - Whether real-time Issues are enabled for the Worker.
                  - Cloudflare uses V(false) if you never set it.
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
                  - Cloudflare uses V(false) if you never set it.
                type: bool
              head_sampling_rate:
                description:
                  - The sampling rate for logs. From 0 to 1 (1 = 100%, 0.1 = 10%).
                type: float
              invocation_logs:
                description:
                  - Whether L(invocation logs,
                    https://developers.cloudflare.com/workers/observability/logs/workers-logs/#invocation-logs)
                    are enabled for the Worker.
                  - Cloudflare uses V(true) if you never set it.
                type: bool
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
                  - Cloudflare uses V(false) if you never set it.
                type: bool
              head_sampling_rate:
                description:
                  - The sampling rate for traces. From 0 to 1 (1 = 100%, 0.1 = 10%).
                type: float
              persist:
                description:
                  - Whether trace persistence is enabled for the Worker.
                  - Cloudflare uses V(true) if you never set it.
                type: bool
              propagation_policy:
                description:
                  - Controls how inbound trace context (traceparent/tracestate) headers on incoming requests
                    are handled. "authenticated" honors inbound trace context only when accompanied by a valid
                    trace auth token. "accept" unconditionally accepts inbound trace context. Requires the
                    trace propagation feature to be enabled. Returns null when the trace propagation feature
                    is not enabled for the account.
                type: str
                choices:
                  - authenticated
                  - accept
      placement:
        description:
          - Placement configuration used when creating new Previews.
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
      tail_consumers:
        description:
          - Other Workers that should consume logs from newly created Previews.
        type: list
        elements: dict
        suboptions:
          name:
            description:
              - Name of the consumer Worker.
            type: str
            required: true
  subdomain:
    description:
      - Subdomain settings for the Worker.
    type: dict
    suboptions:
      enabled:
        description:
          - Whether the *.workers.dev subdomain is enabled for the Worker.
          - Cloudflare uses V(false) if you never set it.
        type: bool
      previews_enabled:
        description:
          - Whether L(preview URLs, https://developers.cloudflare.com/workers/configuration/previews/) are
            enabled for the Worker.
        type: bool
  tags:
    description:
      - Tags associated with the Worker.
    type: list
    elements: str
  tail_consumers:
    description:
      - Other Workers that should consume logs from the Worker.
    type: list
    elements: dict
    suboptions:
      name:
        description:
          - Name of the consumer Worker.
        type: str
        required: true
  match_on:
    description:
      - The options that identify an existing Worker when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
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
      - Whether the Worker should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Workers Scripts Write) permission.
seealso:
  - name: Cloudflare documentation for Workers without code
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/workers/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Create the Worker
  talorh.cloudflare.worker:
    account_id: Example Bank
    name: orders-api
    observability:
      enabled: true
    tags:
      - orders
    state: present
  register: orders_worker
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
    created_on:
      description:
        - When the Worker was created.
      returned: when Cloudflare returns it
      type: str
    deployed_on:
      description:
        - When the Worker's most recent deployment was created. V(null) if the Worker has never been deployed.
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - Immutable ID of the Worker.
      returned: when Cloudflare returns it
      type: str
      sample: e8f70fdbc8b1fb0b8ddb1af166186758
    logpush:
      description:
        - Whether logpush is enabled for the Worker.
      returned: when Cloudflare returns it
      type: bool
    name:
      description:
        - The name of the Worker.
      returned: when Cloudflare returns it
      type: str
      sample: my-worker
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
                - The sampling rate for Agents observability. From 0 to 1 (1 = 100%, 0.1 = 10%).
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
            - The sampling rate for observability. From 0 to 1 (1 = 100%, 0.1 = 10%).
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
                - The sampling rate for logs. From 0 to 1 (1 = 100%, 0.1 = 10%).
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
                - The sampling rate for traces. From 0 to 1 (1 = 100%, 0.1 = 10%).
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
    previews_base_config:
      description:
        - Template configuration used when creating new Previews for this Worker.
      returned: when Cloudflare returns it
      type: dict
      contains:
        cache_options:
          description:
            - Cache options used when creating new Previews.
          returned: when Cloudflare returns it
          type: dict
          contains:
            cross_version_cache:
              description:
                - Whether cached responses are shared across Worker version uploads. This is independent of
                  V(enabled). It can stay true while caching is off, so the preference survives turning
                  caching off and back on.
              returned: when Cloudflare returns it
              type: bool
            enabled:
              description:
                - Whether caching is enabled for this Worker.
              returned: when Cloudflare returns it
              type: bool
        env:
          description:
            - Bindings used when creating new Previews, keyed by binding name.
          returned: when Cloudflare returns it
          type: dict
        limits:
          description:
            - Resource limits enforced at runtime for newly created Previews.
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
            - Whether logpush is enabled when creating new Previews.
          returned: when Cloudflare returns it
          type: bool
        observability:
          description:
            - Observability settings used when creating new Previews.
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
                    - The sampling rate for Agents observability. From 0 to 1 (1 = 100%, 0.1 = 10%).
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
                - The sampling rate for observability. From 0 to 1 (1 = 100%, 0.1 = 10%).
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
                    - The sampling rate for logs. From 0 to 1 (1 = 100%, 0.1 = 10%).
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
                    - The sampling rate for traces. From 0 to 1 (1 = 100%, 0.1 = 10%).
                  returned: when Cloudflare returns it
                  type: float
                persist:
                  description:
                    - Whether trace persistence is enabled for the Worker.
                  returned: when Cloudflare returns it
                  type: bool
                propagation_policy:
                  description:
                    - Controls how inbound trace context (traceparent/tracestate) headers on incoming requests
                      are handled. "authenticated" honors inbound trace context only when accompanied by a
                      valid trace auth token. "accept" unconditionally accepts inbound trace context. Requires
                      the trace propagation feature to be enabled. Returns null when the trace propagation
                      feature is not enabled for the account.
                  returned: when Cloudflare returns it
                  type: str
        placement:
          description:
            - Placement configuration used when creating new Previews.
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
        tail_consumers:
          description:
            - Other Workers that should consume logs from newly created Previews.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            name:
              description:
                - Name of the consumer Worker.
              returned: when Cloudflare returns it
              type: str
    references:
      description:
        - Other resources that reference the Worker and depend on it existing.
      returned: when Cloudflare returns it
      type: dict
      contains:
        dispatch_namespace_outbounds:
          description:
            - Other Workers that reference the Worker as an outbound for a dispatch namespace.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            namespace_id:
              description:
                - ID of the dispatch namespace.
              returned: when Cloudflare returns it
              type: str
            namespace_name:
              description:
                - Name of the dispatch namespace.
              returned: when Cloudflare returns it
              type: str
            worker_id:
              description:
                - ID of the Worker using the dispatch namespace.
              returned: when Cloudflare returns it
              type: str
            worker_name:
              description:
                - Name of the Worker using the dispatch namespace.
              returned: when Cloudflare returns it
              type: str
        domains:
          description:
            - Custom domains connected to the Worker.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            certificate_id:
              description:
                - ID of the TLS certificate issued for the custom domain.
              returned: when Cloudflare returns it
              type: str
            hostname:
              description:
                - Full hostname of the custom domain, including the zone name.
              returned: when Cloudflare returns it
              type: str
            id:
              description:
                - ID of the custom domain.
              returned: when Cloudflare returns it
              type: str
            zone_id:
              description:
                - ID of the zone.
              returned: when Cloudflare returns it
              type: str
            zone_name:
              description:
                - Name of the zone.
              returned: when Cloudflare returns it
              type: str
        durable_objects:
          description:
            - Other Workers that reference Durable Object classes implemented by the Worker.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            namespace_id:
              description:
                - ID of the Durable Object namespace being used.
              returned: when Cloudflare returns it
              type: str
            namespace_name:
              description:
                - Name of the Durable Object namespace being used.
              returned: when Cloudflare returns it
              type: str
            worker_id:
              description:
                - ID of the Worker using the Durable Object implementation.
              returned: when Cloudflare returns it
              type: str
            worker_name:
              description:
                - Name of the Worker using the Durable Object implementation.
              returned: when Cloudflare returns it
              type: str
        queues:
          description:
            - Queues that send messages to the Worker.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            queue_consumer_id:
              description:
                - ID of the queue consumer configuration.
              returned: when Cloudflare returns it
              type: str
            queue_id:
              description:
                - ID of the queue.
              returned: when Cloudflare returns it
              type: str
            queue_name:
              description:
                - Name of the queue.
              returned: when Cloudflare returns it
              type: str
        workers:
          description:
            - Other Workers that reference the Worker using L(service bindings,
              https://developers.cloudflare.com/workers/runtime-apis/bindings/service-bindings/).
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            id:
              description:
                - ID of the referencing Worker.
              returned: when Cloudflare returns it
              type: str
            name:
              description:
                - Name of the referencing Worker.
              returned: when Cloudflare returns it
              type: str
    subdomain:
      description:
        - Subdomain settings for the Worker.
      returned: when Cloudflare returns it
      type: dict
      contains:
        enabled:
          description:
            - Whether the *.workers.dev subdomain is enabled for the Worker.
          returned: when Cloudflare returns it
          type: bool
        preview_url_suffix:
          description:
            - Prepend a version or preview prefix to this host suffix to form the *.workers.dev L(preview URL,
              https://developers.cloudflare.com/workers/configuration/previews/) the Worker would serve on
              once previews are enabled, e.g. V(https://-my-worker.my-subdomain.workers.dev). Present whenever
              the account owns a workers.dev subdomain, regardless of whether V(previews_enabled) is true, so
              presence does not imply preview URLs are currently live. Absent only when the account owns no
              workers.dev subdomain.
          returned: when Cloudflare returns it
          type: str
        previews_enabled:
          description:
            - Whether L(preview URLs, https://developers.cloudflare.com/workers/configuration/previews/) are
              enabled for the Worker.
          returned: when Cloudflare returns it
          type: bool
        url:
          description:
            - The address the Worker would serve on once its *.workers.dev subdomain is enabled. Present
              whenever the account owns a workers.dev subdomain, regardless of whether V(enabled) is true, so
              presence does not imply the Worker is currently live at this URL. Absent only when the account
              owns no workers.dev subdomain.
          returned: when Cloudflare returns it
          type: str
    tags:
      description:
        - Tags associated with the Worker.
      returned: when Cloudflare returns it
      type: list
      elements: str
    tail_consumers:
      description:
        - Other Workers that should consume logs from the Worker.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        name:
          description:
            - Name of the consumer Worker.
          returned: when Cloudflare returns it
          type: str
    updated_on:
      description:
        - When the Worker was most recently updated.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "worker",
    "fields": {
        "logpush": {},
        "name": {},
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
                        "propagation_policy": {"hidden": True, "nocase": True},
                    }
                },
            }
        },
        "previews_base_config": {
            "hidden": True,
            "fields": {
                "cache_options": {"fields": {"cross_version_cache": {}, "enabled": {}}},
                "env": {"map": True, "fields": {"type": {}}},
                "limits": {"fields": {"cpu_ms": {}, "subrequests": {}}},
                "logpush": {},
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
                                "propagation_policy": {"nocase": True},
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
                "tail_consumers": {"unordered": True, "fields": {"name": {}}},
            },
        },
        "subdomain": {"fields": {"enabled": {}, "previews_enabled": {}}},
        "tags": {"unordered": True},
        "tail_consumers": {"unordered": True, "fields": {"name": {}}},
    },
    "create": ["POST", "/accounts/{account_id}/workers/workers"],
    "read": ["GET", "/accounts/{account_id}/workers/workers/{id}"],
    "update": ["PUT", "/accounts/{account_id}/workers/workers/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/workers/workers/{id}"],
    "list": "/accounts/{account_id}/workers/workers",
    "match": ["name"],
    "required": ["name"],
    "defaults": {"logpush": False},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "logpush": dict(type="bool"),
    "name": dict(type="str"),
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
            "enabled": dict(type="bool"),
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
                    "enabled": dict(type="bool"),
                    "head_sampling_rate": dict(type="float"),
                    "invocation_logs": dict(type="bool"),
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
                    "propagation_policy": dict(type="str", choices=["authenticated", "accept"]),
                },
            ),
        },
    ),
    "previews_base_config": dict(
        type="dict",
        options={
            "cache_options": dict(
                type="dict",
                options={
                    "cross_version_cache": dict(type="bool"),
                    "enabled": dict(type="bool"),
                },
            ),
            "env": dict(type="dict"),
            "limits": dict(
                type="dict",
                options={
                    "cpu_ms": dict(type="int"),
                    "subrequests": dict(type="int"),
                },
            ),
            "logpush": dict(type="bool"),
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
                    "enabled": dict(type="bool"),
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
                            "enabled": dict(type="bool"),
                            "head_sampling_rate": dict(type="float"),
                            "invocation_logs": dict(type="bool"),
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
                            "propagation_policy": dict(type="str", choices=["authenticated", "accept"]),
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
                    "name": dict(type="str", required=True),
                },
            ),
        },
    ),
    "subdomain": dict(
        type="dict",
        options={
            "enabled": dict(type="bool"),
            "previews_enabled": dict(type="bool"),
        },
    ),
    "tags": dict(type="list", elements="str"),
    "tail_consumers": dict(
        type="list",
        elements="dict",
        options={
            "name": dict(type="str", required=True),
        },
    ),
    "match_on": dict(type="list", elements="str", choices=["name"], default=["name"]),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
