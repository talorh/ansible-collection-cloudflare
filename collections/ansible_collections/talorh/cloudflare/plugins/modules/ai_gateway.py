#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: ai_gateway
short_description: Manage Cloudflare AI gateways
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates gateways that log, cache, limit and protect requests to AI models.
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
  authentication:
    description:
      - Require authentication for gateway access. New gateways must have authentication enabled. Once
        enabled, authentication cannot be disabled.
    type: bool
  byok_only:
    description:
      - Requires customer-provided provider credentials and prevents fallback to Unified Billing.
    type: bool
  cache_invalidate_on_update:
    description:
      - Whether to empty the cache when you change the gateway.
    type: bool
  cache_ttl:
    description:
      - How long to cache replies, in seconds. Use V(0) to turn off the cache.
    type: int
  collect_logs:
    description:
      - Whether to keep a log of requests.
    type: bool
  dlp:
    description:
      - The DLP.
    type: dict
    suboptions:
      action:
        description:
          - The action.
        type: str
        choices:
          - BLOCK
          - FLAG
      enabled:
        description:
          - The enabled.
        type: bool
        required: true
      policies:
        description:
          - The policies.
        type: list
        elements: dict
        suboptions:
          action:
            description:
              - The action.
            type: str
            choices:
              - FLAG
              - BLOCK
            required: true
          check:
            description:
              - The check.
            type: list
            elements: str
            choices:
              - REQUEST
              - RESPONSE
            required: true
          enabled:
            description:
              - The enabled.
            type: bool
            required: true
          id:
            description:
              - The ID.
            type: str
            required: true
          profiles:
            description:
              - The profiles.
            type: list
            elements: str
            required: true
      profiles:
        description:
          - The profiles.
        type: list
        elements: str
  guardrails:
    description:
      - The guardrails.
    type: dict
    suboptions:
      prompt:
        description:
          - The prompt.
        type: dict
        required: true
        suboptions:
          p1:
            description:
              - The p1.
            type: str
            choices:
              - FLAG
              - BLOCK
          s1:
            description:
              - The s1.
            type: str
            choices:
              - FLAG
              - BLOCK
          s10:
            description:
              - The s10.
            type: str
            choices:
              - FLAG
              - BLOCK
          s11:
            description:
              - The s11.
            type: str
            choices:
              - FLAG
              - BLOCK
          s12:
            description:
              - The s12.
            type: str
            choices:
              - FLAG
              - BLOCK
          s13:
            description:
              - The s13.
            type: str
            choices:
              - FLAG
              - BLOCK
          s14:
            description:
              - The s14.
            type: str
            choices:
              - FLAG
              - BLOCK
          s2:
            description:
              - The s2.
            type: str
            choices:
              - FLAG
              - BLOCK
          s3:
            description:
              - The s3.
            type: str
            choices:
              - FLAG
              - BLOCK
          s4:
            description:
              - The s4.
            type: str
            choices:
              - FLAG
              - BLOCK
          s5:
            description:
              - The s5.
            type: str
            choices:
              - FLAG
              - BLOCK
          s6:
            description:
              - The s6.
            type: str
            choices:
              - FLAG
              - BLOCK
          s7:
            description:
              - The s7.
            type: str
            choices:
              - FLAG
              - BLOCK
          s8:
            description:
              - The s8.
            type: str
            choices:
              - FLAG
              - BLOCK
          s9:
            description:
              - The s9.
            type: str
            choices:
              - FLAG
              - BLOCK
      response:
        description:
          - The response.
        type: dict
        required: true
        suboptions:
          p1:
            description:
              - The p1.
            type: str
            choices:
              - FLAG
              - BLOCK
          s1:
            description:
              - The s1.
            type: str
            choices:
              - FLAG
              - BLOCK
          s10:
            description:
              - The s10.
            type: str
            choices:
              - FLAG
              - BLOCK
          s11:
            description:
              - The s11.
            type: str
            choices:
              - FLAG
              - BLOCK
          s12:
            description:
              - The s12.
            type: str
            choices:
              - FLAG
              - BLOCK
          s13:
            description:
              - The s13.
            type: str
            choices:
              - FLAG
              - BLOCK
          s14:
            description:
              - The s14.
            type: str
            choices:
              - FLAG
              - BLOCK
          s2:
            description:
              - The s2.
            type: str
            choices:
              - FLAG
              - BLOCK
          s3:
            description:
              - The s3.
            type: str
            choices:
              - FLAG
              - BLOCK
          s4:
            description:
              - The s4.
            type: str
            choices:
              - FLAG
              - BLOCK
          s5:
            description:
              - The s5.
            type: str
            choices:
              - FLAG
              - BLOCK
          s6:
            description:
              - The s6.
            type: str
            choices:
              - FLAG
              - BLOCK
          s7:
            description:
              - The s7.
            type: str
            choices:
              - FLAG
              - BLOCK
          s8:
            description:
              - The s8.
            type: str
            choices:
              - FLAG
              - BLOCK
          s9:
            description:
              - The s9.
            type: str
            choices:
              - FLAG
              - BLOCK
  id:
    description:
      - The name of the gateway, which is part of its address. Use lowercase letters, numbers and hyphens.
    type: str
    required: true
  log_classification:
    description:
      - The log classification.
    type: bool
  log_management:
    description:
      - The log management.
      - Between 10000 and 10000000.
    type: int
  log_management_strategy:
    description:
      - The log management strategy.
    type: str
    choices:
      - STOP_INSERTING
      - DELETE_OLDEST
  logpush:
    description:
      - The logpush.
    type: bool
  logpush_public_key:
    description:
      - The logpush public key.
    type: str
  multiprovider_enabled:
    description:
      - Lets requests to a model use every provider that serves it. When off, a model uses only the providers
        it launched with, so a provider added later receives none of its traffic. A request that names
        providers (the cf-aig-allowed-providers header or routing.allowedProviders) can still use any of them.
        Model aliases (custom/) are not restricted.
    type: bool
  otel:
    description:
      - The otel.
    type: list
    elements: dict
    suboptions:
      authorization:
        description:
          - The authorization.
        type: str
      content_type:
        description:
          - The content type.
          - Cloudflare uses V(json) if you never set it.
        type: str
        choices:
          - json
          - protobuf
      headers:
        description:
          - The headers.
        type: dict
        required: true
      url:
        description:
          - The URL.
        type: str
        required: true
  rate_limiting_interval:
    description:
      - The period that O(rate_limiting_limit) applies to, in seconds.
    type: int
  rate_limiting_limit:
    description:
      - The number of requests to allow in each period. Use V(0) for no limit.
    type: int
  rate_limiting_technique:
    description:
      - The rate limiting technique.
    type: str
    choices:
      - fixed
      - sliding
  retry_backoff:
    description:
      - Backoff strategy for retry delays.
    type: str
    choices:
      - constant
      - linear
      - exponential
  retry_delay:
    description:
      - Delay between retry attempts in milliseconds (0-60000).
    type: int
  retry_max_attempts:
    description:
      - Maximum number of retry attempts for failed requests (1-5).
    type: int
  spend_limits:
    description:
      - The spend limits.
    type: dict
    suboptions:
      enabled:
        description:
          - The enabled.
          - Cloudflare uses V(false) if you never set it.
        type: bool
      rules:
        description:
          - The rules.
        type: list
        elements: dict
        suboptions:
          enabled:
            description:
              - The enabled.
              - Cloudflare uses V(true) if you never set it.
            type: bool
          id:
            description:
              - The ID.
              - Cloudflare uses V(00000000) if you never set it.
            type: str
          limit:
            description:
              - The limit.
            type: float
            required: true
          limit_type:
            description:
              - The limit type.
            type: str
            choices:
              - cost
            required: true
          metadata:
            description:
              - The metadata.
              - Each key is a name you choose. Each value is a dictionary with these keys.
              - C(mode) - The mode.
              - C(values) - The values.
            type: dict
          model:
            description:
              - The model.
            type: dict
            suboptions:
              mode:
                description:
                  - The mode.
                type: str
                choices:
                  - filter
                required: true
              values:
                description:
                  - The values.
                type: list
                elements: str
                required: true
          technique:
            description:
              - The technique.
              - Cloudflare uses V(sliding) if you never set it.
            type: str
            choices:
              - fixed
              - sliding
          window:
            description:
              - The window.
            type: int
            required: true
          provider:
            description:
              - The provider.
            type: dict
            suboptions:
              mode:
                description:
                  - The mode.
                type: str
                choices:
                  - filter
                required: true
              values:
                description:
                  - The values.
                type: list
                elements: str
                required: true
  store_id:
    description:
      - Secrets Store used by this gateway. Omit on update to keep the current store. Cannot be cleared while
        stored keys or secret references depend on it.
      - You can use a name in place of an ID.
    type: str
  stripe:
    description:
      - The stripe.
    type: dict
    suboptions:
      authorization:
        description:
          - The authorization.
          - Needed to create or change this, because Cloudflare doesn't return it.
        type: str
      usage_events:
        description:
          - The usage events.
        type: list
        elements: dict
        required: true
        suboptions:
          payload:
            description:
              - The payload.
            type: str
            required: true
  workers_ai_billing_mode:
    description:
      - Controls how Workers AI inference calls routed through this gateway are billed. 'postpaid' bills the
        account directly through Workers AI; 'unified' deducts credits via AI Gateway using neuron-based
        pricing and delegates billing to AI Gateway.
    type: str
    choices:
      - postpaid
      - unified
  zdr:
    description:
      - The zdr.
    type: bool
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
      - Whether the AI gateway should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(AI Gateway Write) permission.
seealso:
  - name: Cloudflare documentation for AI gateways
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/ai-gateway/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Create a gateway that caches replies and limits requests
  talorh.cloudflare.ai_gateway:
    account_id: Example Bank
    id: customer-service
    cache_ttl: 300
    rate_limiting_interval: 60
    rate_limiting_limit: 500
    rate_limiting_technique: sliding
    authentication: true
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
    authentication:
      description:
        - Require authentication for gateway access. New gateways must have authentication enabled. Once
          enabled, authentication cannot be disabled.
      returned: when Cloudflare returns it
      type: bool
    byok_only:
      description:
        - Requires customer-provided provider credentials and prevents fallback to Unified Billing.
      returned: when Cloudflare returns it
      type: bool
    cache_invalidate_on_update:
      description:
        - Whether to empty the cache when you change the gateway.
      returned: when Cloudflare returns it
      type: bool
    cache_ttl:
      description:
        - How long to cache replies, in seconds. Use V(0) to turn off the cache.
      returned: when Cloudflare returns it
      type: int
    collect_logs:
      description:
        - Whether to keep a log of requests.
      returned: when Cloudflare returns it
      type: bool
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
    dlp:
      description:
        - The DLP.
      returned: when Cloudflare returns it
      type: dict
      contains:
        action:
          description:
            - The action.
          returned: when Cloudflare returns it
          type: str
        enabled:
          description:
            - The enabled.
          returned: when Cloudflare returns it
          type: bool
        policies:
          description:
            - The policies.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            action:
              description:
                - The action.
              returned: when Cloudflare returns it
              type: str
            check:
              description:
                - The check.
              returned: when Cloudflare returns it
              type: list
              elements: str
            enabled:
              description:
                - The enabled.
              returned: when Cloudflare returns it
              type: bool
            id:
              description:
                - The ID.
              returned: when Cloudflare returns it
              type: str
            profiles:
              description:
                - The profiles.
              returned: when Cloudflare returns it
              type: list
              elements: str
        profiles:
          description:
            - The profiles.
          returned: when Cloudflare returns it
          type: list
          elements: str
    fedramp_level:
      description:
        - 'FedRAMP compliance level: fedramp-medium or fedramp-high.'
      returned: when Cloudflare returns it
      type: str
    fedramp_mode:
      description:
        - FedRAMP enforcement mode. "prefer" prioritizes compliant connectors but allows fallback. "require"
          strictly filters.
      returned: when Cloudflare returns it
      type: str
    guardrails:
      description:
        - The guardrails.
      returned: when Cloudflare returns it
      type: dict
      contains:
        prompt:
          description:
            - The prompt.
          returned: when Cloudflare returns it
          type: dict
          contains:
            p1:
              description:
                - The p1.
              returned: when Cloudflare returns it
              type: str
            s1:
              description:
                - The s1.
              returned: when Cloudflare returns it
              type: str
            s10:
              description:
                - The s10.
              returned: when Cloudflare returns it
              type: str
            s11:
              description:
                - The s11.
              returned: when Cloudflare returns it
              type: str
            s12:
              description:
                - The s12.
              returned: when Cloudflare returns it
              type: str
            s13:
              description:
                - The s13.
              returned: when Cloudflare returns it
              type: str
            s14:
              description:
                - The s14.
              returned: when Cloudflare returns it
              type: str
            s2:
              description:
                - The s2.
              returned: when Cloudflare returns it
              type: str
            s3:
              description:
                - The s3.
              returned: when Cloudflare returns it
              type: str
            s4:
              description:
                - The s4.
              returned: when Cloudflare returns it
              type: str
            s5:
              description:
                - The s5.
              returned: when Cloudflare returns it
              type: str
            s6:
              description:
                - The s6.
              returned: when Cloudflare returns it
              type: str
            s7:
              description:
                - The s7.
              returned: when Cloudflare returns it
              type: str
            s8:
              description:
                - The s8.
              returned: when Cloudflare returns it
              type: str
            s9:
              description:
                - The s9.
              returned: when Cloudflare returns it
              type: str
        response:
          description:
            - The response.
          returned: when Cloudflare returns it
          type: dict
          contains:
            p1:
              description:
                - The p1.
              returned: when Cloudflare returns it
              type: str
            s1:
              description:
                - The s1.
              returned: when Cloudflare returns it
              type: str
            s10:
              description:
                - The s10.
              returned: when Cloudflare returns it
              type: str
            s11:
              description:
                - The s11.
              returned: when Cloudflare returns it
              type: str
            s12:
              description:
                - The s12.
              returned: when Cloudflare returns it
              type: str
            s13:
              description:
                - The s13.
              returned: when Cloudflare returns it
              type: str
            s14:
              description:
                - The s14.
              returned: when Cloudflare returns it
              type: str
            s2:
              description:
                - The s2.
              returned: when Cloudflare returns it
              type: str
            s3:
              description:
                - The s3.
              returned: when Cloudflare returns it
              type: str
            s4:
              description:
                - The s4.
              returned: when Cloudflare returns it
              type: str
            s5:
              description:
                - The s5.
              returned: when Cloudflare returns it
              type: str
            s6:
              description:
                - The s6.
              returned: when Cloudflare returns it
              type: str
            s7:
              description:
                - The s7.
              returned: when Cloudflare returns it
              type: str
            s8:
              description:
                - The s8.
              returned: when Cloudflare returns it
              type: str
            s9:
              description:
                - The s9.
              returned: when Cloudflare returns it
              type: str
    id:
      description:
        - The name of the gateway, which is part of its address. Use lowercase letters, numbers and hyphens.
      returned: when Cloudflare returns it
      type: str
      sample: my-gateway
    internal_id:
      description:
        - Identifier of the AI Gateway that never changes and is never reused, even after the gateway is
          deleted. Accepted in place of the gateway ID in any gateway path.
      returned: when Cloudflare returns it
      type: str
    is_default:
      description:
        - The is default.
      returned: when Cloudflare returns it
      type: bool
    log_classification:
      description:
        - The log classification.
      returned: when Cloudflare returns it
      type: bool
    log_management:
      description:
        - The log management.
      returned: when Cloudflare returns it
      type: int
    log_management_strategy:
      description:
        - The log management strategy.
      returned: when Cloudflare returns it
      type: str
    logpush:
      description:
        - The logpush.
      returned: when Cloudflare returns it
      type: bool
    logpush_public_key:
      description:
        - The logpush public key.
      returned: when Cloudflare returns it
      type: str
    modified_at:
      description:
        - The modified at.
      returned: when Cloudflare returns it
      type: str
    multiprovider_enabled:
      description:
        - Lets requests to a model use every provider that serves it. When off, a model uses only the
          providers it launched with, so a provider added later receives none of its traffic. A request that
          names providers (the cf-aig-allowed-providers header or routing.allowedProviders) can still use any
          of them. Model aliases (custom/) are not restricted.
      returned: when Cloudflare returns it
      type: bool
    otel:
      description:
        - The otel.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        authorization:
          description:
            - The authorization.
          returned: when Cloudflare returns it
          type: str
        content_type:
          description:
            - The content type.
          returned: when Cloudflare returns it
          type: str
        headers:
          description:
            - The headers.
          returned: when Cloudflare returns it
          type: dict
        url:
          description:
            - The URL.
          returned: when Cloudflare returns it
          type: str
    rate_limiting_interval:
      description:
        - The period that V(rate_limiting_limit) applies to, in seconds.
      returned: when Cloudflare returns it
      type: int
    rate_limiting_limit:
      description:
        - The number of requests to allow in each period. Use V(0) for no limit.
      returned: when Cloudflare returns it
      type: int
    rate_limiting_technique:
      description:
        - The rate limiting technique.
      returned: when Cloudflare returns it
      type: str
    retry_backoff:
      description:
        - Backoff strategy for retry delays.
      returned: when Cloudflare returns it
      type: str
    retry_delay:
      description:
        - Delay between retry attempts in milliseconds (0-60000).
      returned: when Cloudflare returns it
      type: int
    retry_max_attempts:
      description:
        - Maximum number of retry attempts for failed requests (1-5).
      returned: when Cloudflare returns it
      type: int
    spend_limits:
      description:
        - The spend limits.
      returned: when Cloudflare returns it
      type: dict
      contains:
        enabled:
          description:
            - The enabled.
          returned: when Cloudflare returns it
          type: bool
        rules:
          description:
            - The rules.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            enabled:
              description:
                - The enabled.
              returned: when Cloudflare returns it
              type: bool
            id:
              description:
                - The ID.
              returned: when Cloudflare returns it
              type: str
            limit:
              description:
                - The limit.
              returned: when Cloudflare returns it
              type: float
            limit_type:
              description:
                - The limit type.
              returned: when Cloudflare returns it
              type: str
            metadata:
              description:
                - The metadata.
              returned: when Cloudflare returns it
              type: dict
            model:
              description:
                - The model.
              returned: when Cloudflare returns it
              type: dict
              contains:
                mode:
                  description:
                    - The mode.
                  returned: when Cloudflare returns it
                  type: str
                values:
                  description:
                    - The values.
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
            technique:
              description:
                - The technique.
              returned: when Cloudflare returns it
              type: str
            window:
              description:
                - The window.
              returned: when Cloudflare returns it
              type: int
            provider:
              description:
                - The provider.
              returned: when Cloudflare returns it
              type: dict
              contains:
                mode:
                  description:
                    - The mode.
                  returned: when Cloudflare returns it
                  type: str
                values:
                  description:
                    - The values.
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
    store_id:
      description:
        - Secrets Store used by this gateway. Omit on update to keep the current store. Cannot be cleared
          while stored keys or secret references depend on it.
      returned: when Cloudflare returns it
      type: str
    stripe:
      description:
        - The stripe.
      returned: when Cloudflare returns it
      type: dict
      contains:
        authorization:
          description:
            - The authorization.
          returned: when Cloudflare returns it
          type: str
        usage_events:
          description:
            - The usage events.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            payload:
              description:
                - The payload.
              returned: when Cloudflare returns it
              type: str
    workers_ai_billing_mode:
      description:
        - Controls how Workers AI inference calls routed through this gateway are billed. 'postpaid' bills the
          account directly through Workers AI; 'unified' deducts credits via AI Gateway using neuron-based
          pricing and delegates billing to AI Gateway.
      returned: when Cloudflare returns it
      type: str
    zdr:
      description:
        - The zdr.
      returned: when Cloudflare returns it
      type: bool
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "ai_gateway",
    "fields": {
        "authentication": {},
        "byok_only": {},
        "cache_invalidate_on_update": {},
        "cache_ttl": {},
        "collect_logs": {},
        "dlp": {
            "fields": {
                "action": {"nocase": True},
                "enabled": {},
                "policies": {
                    "fields": {
                        "action": {"nocase": True},
                        "check": {"nocase": True},
                        "enabled": {},
                        "id": {},
                        "profiles": {},
                    }
                },
                "profiles": {},
            }
        },
        "guardrails": {
            "fields": {
                "prompt": {
                    "fields": {
                        "p1": {"wire": "P1", "nocase": True},
                        "s1": {"wire": "S1", "nocase": True},
                        "s10": {"wire": "S10", "nocase": True},
                        "s11": {"wire": "S11", "nocase": True},
                        "s12": {"wire": "S12", "nocase": True},
                        "s13": {"wire": "S13", "nocase": True},
                        "s14": {"wire": "S14", "nocase": True},
                        "s2": {"wire": "S2", "nocase": True},
                        "s3": {"wire": "S3", "nocase": True},
                        "s4": {"wire": "S4", "nocase": True},
                        "s5": {"wire": "S5", "nocase": True},
                        "s6": {"wire": "S6", "nocase": True},
                        "s7": {"wire": "S7", "nocase": True},
                        "s8": {"wire": "S8", "nocase": True},
                        "s9": {"wire": "S9", "nocase": True},
                    }
                },
                "response": {
                    "fields": {
                        "p1": {"wire": "P1", "nocase": True},
                        "s1": {"wire": "S1", "nocase": True},
                        "s10": {"wire": "S10", "nocase": True},
                        "s11": {"wire": "S11", "nocase": True},
                        "s12": {"wire": "S12", "nocase": True},
                        "s13": {"wire": "S13", "nocase": True},
                        "s14": {"wire": "S14", "nocase": True},
                        "s2": {"wire": "S2", "nocase": True},
                        "s3": {"wire": "S3", "nocase": True},
                        "s4": {"wire": "S4", "nocase": True},
                        "s5": {"wire": "S5", "nocase": True},
                        "s6": {"wire": "S6", "nocase": True},
                        "s7": {"wire": "S7", "nocase": True},
                        "s8": {"wire": "S8", "nocase": True},
                        "s9": {"wire": "S9", "nocase": True},
                    }
                },
            }
        },
        "id": {},
        "log_classification": {},
        "log_management": {},
        "log_management_strategy": {"nocase": True},
        "logpush": {},
        "logpush_public_key": {},
        "multiprovider_enabled": {},
        "otel": {
            "fields": {
                "authorization": {"secret": True},
                "content_type": {"nocase": True, "default": "json"},
                "headers": {"map": True},
                "url": {},
            }
        },
        "rate_limiting_interval": {},
        "rate_limiting_limit": {},
        "rate_limiting_technique": {"nocase": True},
        "retry_backoff": {"nocase": True},
        "retry_delay": {},
        "retry_max_attempts": {},
        "spend_limits": {
            "fields": {
                "enabled": {},
                "rules": {
                    "fields": {
                        "enabled": {"default": True},
                        "id": {"default": "00000000"},
                        "limit": {},
                        "limit_type": {"wire": "limitType", "nocase": True},
                        "metadata": {"map": True, "fields": {"mode": {"nocase": True}, "values": {}}},
                        "model": {"fields": {"mode": {"nocase": True}, "values": {}}},
                        "technique": {"nocase": True, "default": "sliding"},
                        "window": {},
                        "provider": {"fields": {"mode": {"nocase": True}, "values": {}}},
                    }
                },
            }
        },
        "store_id": {"ref": "secrets_store"},
        "stripe": {
            "fields": {"authorization": {"secret": True, "needed": True}, "usage_events": {"fields": {"payload": {}}}}
        },
        "workers_ai_billing_mode": {"nocase": True},
        "zdr": {},
    },
    "create": ["POST", "/accounts/{account_id}/ai-gateway/gateways"],
    "read": ["GET", "/accounts/{account_id}/ai-gateway/gateways/{id}"],
    "update": ["PUT", "/accounts/{account_id}/ai-gateway/gateways/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/ai-gateway/gateways/{id}"],
    "list": "/accounts/{account_id}/ai-gateway/gateways",
    "defaults": {
        "cache_invalidate_on_update": False,
        "cache_ttl": 0,
        "collect_logs": True,
        "rate_limiting_interval": 0,
        "rate_limiting_limit": 0,
    },
    "targets": {
        "secrets_store": {
            "label": "secrets store",
            "list": "/accounts/{account_id}/secrets_store/stores",
            "name": "name",
            "id": "id",
        }
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "authentication": dict(type="bool"),
    "byok_only": dict(type="bool"),
    "cache_invalidate_on_update": dict(type="bool"),
    "cache_ttl": dict(type="int"),
    "collect_logs": dict(type="bool"),
    "dlp": dict(
        type="dict",
        options={
            "action": dict(type="str", choices=["BLOCK", "FLAG"]),
            "enabled": dict(type="bool", required=True),
            "policies": dict(
                type="list",
                elements="dict",
                options={
                    "action": dict(type="str", choices=["FLAG", "BLOCK"], required=True),
                    "check": dict(type="list", elements="str", choices=["REQUEST", "RESPONSE"], required=True),
                    "enabled": dict(type="bool", required=True),
                    "id": dict(type="str", required=True),
                    "profiles": dict(type="list", elements="str", required=True),
                },
            ),
            "profiles": dict(type="list", elements="str"),
        },
    ),
    "guardrails": dict(
        type="dict",
        options={
            "prompt": dict(
                type="dict",
                required=True,
                options={
                    "p1": dict(type="str", choices=["FLAG", "BLOCK"]),
                    "s1": dict(type="str", choices=["FLAG", "BLOCK"]),
                    "s10": dict(type="str", choices=["FLAG", "BLOCK"]),
                    "s11": dict(type="str", choices=["FLAG", "BLOCK"]),
                    "s12": dict(type="str", choices=["FLAG", "BLOCK"]),
                    "s13": dict(type="str", choices=["FLAG", "BLOCK"]),
                    "s14": dict(type="str", choices=["FLAG", "BLOCK"]),
                    "s2": dict(type="str", choices=["FLAG", "BLOCK"]),
                    "s3": dict(type="str", choices=["FLAG", "BLOCK"]),
                    "s4": dict(type="str", choices=["FLAG", "BLOCK"]),
                    "s5": dict(type="str", choices=["FLAG", "BLOCK"]),
                    "s6": dict(type="str", choices=["FLAG", "BLOCK"]),
                    "s7": dict(type="str", choices=["FLAG", "BLOCK"]),
                    "s8": dict(type="str", choices=["FLAG", "BLOCK"]),
                    "s9": dict(type="str", choices=["FLAG", "BLOCK"]),
                },
            ),
            "response": dict(
                type="dict",
                required=True,
                options={
                    "p1": dict(type="str", choices=["FLAG", "BLOCK"]),
                    "s1": dict(type="str", choices=["FLAG", "BLOCK"]),
                    "s10": dict(type="str", choices=["FLAG", "BLOCK"]),
                    "s11": dict(type="str", choices=["FLAG", "BLOCK"]),
                    "s12": dict(type="str", choices=["FLAG", "BLOCK"]),
                    "s13": dict(type="str", choices=["FLAG", "BLOCK"]),
                    "s14": dict(type="str", choices=["FLAG", "BLOCK"]),
                    "s2": dict(type="str", choices=["FLAG", "BLOCK"]),
                    "s3": dict(type="str", choices=["FLAG", "BLOCK"]),
                    "s4": dict(type="str", choices=["FLAG", "BLOCK"]),
                    "s5": dict(type="str", choices=["FLAG", "BLOCK"]),
                    "s6": dict(type="str", choices=["FLAG", "BLOCK"]),
                    "s7": dict(type="str", choices=["FLAG", "BLOCK"]),
                    "s8": dict(type="str", choices=["FLAG", "BLOCK"]),
                    "s9": dict(type="str", choices=["FLAG", "BLOCK"]),
                },
            ),
        },
    ),
    "id": dict(type="str", required=True),
    "log_classification": dict(type="bool"),
    "log_management": dict(type="int"),
    "log_management_strategy": dict(type="str", choices=["STOP_INSERTING", "DELETE_OLDEST"]),
    "logpush": dict(type="bool"),
    "logpush_public_key": dict(type="str", no_log=False),
    "multiprovider_enabled": dict(type="bool"),
    "otel": dict(
        type="list",
        elements="dict",
        options={
            "authorization": dict(type="str", no_log=True),
            "content_type": dict(type="str", choices=["json", "protobuf"]),
            "headers": dict(type="dict", required=True),
            "url": dict(type="str", required=True),
        },
    ),
    "rate_limiting_interval": dict(type="int"),
    "rate_limiting_limit": dict(type="int"),
    "rate_limiting_technique": dict(type="str", choices=["fixed", "sliding"]),
    "retry_backoff": dict(type="str", choices=["constant", "linear", "exponential"]),
    "retry_delay": dict(type="int"),
    "retry_max_attempts": dict(type="int"),
    "spend_limits": dict(
        type="dict",
        options={
            "enabled": dict(type="bool"),
            "rules": dict(
                type="list",
                elements="dict",
                options={
                    "enabled": dict(type="bool"),
                    "id": dict(type="str"),
                    "limit": dict(type="float", required=True),
                    "limit_type": dict(type="str", choices=["cost"], required=True),
                    "metadata": dict(type="dict"),
                    "model": dict(
                        type="dict",
                        options={
                            "mode": dict(type="str", choices=["filter"], required=True),
                            "values": dict(type="list", elements="str", required=True),
                        },
                    ),
                    "technique": dict(type="str", choices=["fixed", "sliding"]),
                    "window": dict(type="int", required=True),
                    "provider": dict(
                        type="dict",
                        options={
                            "mode": dict(type="str", choices=["filter"], required=True),
                            "values": dict(type="list", elements="str", required=True),
                        },
                    ),
                },
            ),
        },
    ),
    "store_id": dict(type="str"),
    "stripe": dict(
        type="dict",
        options={
            "authorization": dict(type="str", no_log=True),
            "usage_events": dict(
                type="list",
                elements="dict",
                required=True,
                options={
                    "payload": dict(type="str", required=True),
                },
            ),
        },
    ),
    "workers_ai_billing_mode": dict(type="str", choices=["postpaid", "unified"]),
    "zdr": dict(type="bool"),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
