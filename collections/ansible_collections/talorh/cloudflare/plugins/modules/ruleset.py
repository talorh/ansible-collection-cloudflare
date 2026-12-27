#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: ruleset
short_description: Manage Cloudflare rulesets
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Manages every kind of rule that runs on the Ruleset Engine.
  - This includes WAF custom rules, rate limiting, managed rules, DDoS overrides, redirects, transforms, cache
    rules, origin rules and configuration rules.
  - O(phase) chooses the kind of rule.
  - Each zone and account has one main ruleset for each phase, and the module finds it by phase alone.
extends_documentation_fragment:
  - talorh.cloudflare.auth
  - talorh.cloudflare.attributes
options:
  account_id:
    description:
      - The ID or name of the account.
      - Set this for an account, or O(zone_id) instead. Exactly one is required.
    type: str
  zone_id:
    description:
      - The ID or name of the zone.
      - Set this for a zone, or O(account_id) instead. Exactly one is required.
    type: str
  id:
    description:
      - The ID of an existing ruleset.
      - You only need it when two custom rulesets have the same name.
    type: str
  description:
    description:
      - What the ruleset is for.
    type: str
  kind:
    description:
      - V(zone) is the main ruleset of a zone and V(root) is the main ruleset of an account. These are the
        defaults. V(custom) is a ruleset that a rule in the V(root) ruleset has to run.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - managed
      - custom
      - root
      - zone
  name:
    description:
      - The name of the ruleset. Only needed for a custom ruleset, because Cloudflare names the others.
      - Can't be changed on an existing object. See O(recreate).
    type: str
  phase:
    description:
      - When the rules run, which also decides what they can do. For example V(http_request_firewall_custom)
        holds WAF custom rules, and V(http_ratelimit) holds rate limiting rules.
      - Required when the object doesn't exist yet.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - ddos_l4
      - ddos_l7
      - http_config_settings
      - http_custom_errors
      - http_log_custom_fields
      - http_ratelimit
      - http_request_cache_settings
      - http_request_dynamic_redirect
      - http_request_firewall_custom
      - http_request_firewall_managed
      - http_request_late_transform
      - http_request_origin
      - http_request_redirect
      - http_request_sanitize
      - http_request_sbfm
      - http_request_transform
      - http_response_cache_settings
      - http_response_compression
      - http_response_firewall_managed
      - http_response_headers_transform
      - magic_transit
      - magic_transit_ids_managed
      - magic_transit_managed
      - magic_transit_ratelimit
  rules:
    description:
      - Every rule in the ruleset, in the order they run.
    type: list
    elements: dict
    suboptions:
      action:
        description:
          - What to do when the expression matches. The phase limits the actions you can use.
        type: str
        choices:
          - block
          - challenge
          - compress_response
          - ddos_dynamic
          - execute
          - force_connection_close
          - js_challenge
          - log
          - log_custom_field
          - managed_challenge
          - redirect
          - rewrite
          - route
          - score
          - serve_error
          - set_cache_control
          - set_cache_settings
          - set_cache_tags
          - set_config
          - skip
        required: true
      action_parameters:
        description:
          - The parameters configuring the rule's action.
        type: dict
        suboptions:
          additional_cacheable_ports:
            description:
              - A list of additional ports that caching should be enabled on.
            type: list
            elements: int
          algorithms:
            description:
              - Custom order for compression algorithms.
            type: list
            elements: dict
            suboptions:
              name:
                description:
                  - Name of the compression algorithm to enable.
                type: str
                choices:
                  - none
                  - auto
                  - default
                  - gzip
                  - brotli
                  - zstd
          asset_name:
            description:
              - The name of a custom asset to serve as the response.
            type: str
          automatic_https_rewrites:
            description:
              - Whether to enable Automatic HTTPS Rewrites.
            type: bool
          autominify:
            description:
              - Which file extensions to minify automatically.
            type: dict
            suboptions:
              css:
                description:
                  - Whether to minify CSS files.
                  - Cloudflare uses V(false) if you never set it.
                type: bool
              html:
                description:
                  - Whether to minify HTML files.
                  - Cloudflare uses V(false) if you never set it.
                type: bool
              js:
                description:
                  - Whether to minify JavaScript files.
                  - Cloudflare uses V(false) if you never set it.
                type: bool
          bic:
            description:
              - Whether to enable Browser Integrity Check (BIC).
            type: bool
          browser_ttl:
            description:
              - How long client browsers should cache the response. Cloudflare cache purge will not purge
                content cached on client browsers, so high browser TTLs may lead to stale content.
            type: dict
            suboptions:
              default:
                description:
                  - The browser TTL (in seconds) if you choose the "override_origin" mode.
                type: int
              mode:
                description:
                  - The browser TTL mode.
                type: str
                choices:
                  - respect_origin
                  - bypass_by_default
                  - override_origin
                  - bypass
                required: true
          cache:
            description:
              - Whether the request's response from the origin is eligible for caching. Caching itself will
                still depend on the cache control header and your other caching configurations.
            type: bool
          cache_key:
            description:
              - Which components of the request are included in or excluded from the cache key Cloudflare uses
                to store the response in cache.
            type: dict
            suboptions:
              cache_by_device_type:
                description:
                  - Whether to separate cached content based on the visitor's device type.
                type: bool
              cache_deception_armor:
                description:
                  - Whether to protect from web cache deception attacks, while allowing static assets to be
                    cached.
                type: bool
              custom_key:
                description:
                  - Which components of the request are included or excluded from the cache key.
                type: dict
                suboptions:
                  cookie:
                    description:
                      - Which cookies to include in the cache key.
                    type: dict
                    suboptions:
                      check_presence:
                        description:
                          - A list of cookies to check for the presence of. The presence of these cookies is
                            included in the cache key.
                        type: list
                        elements: str
                      include:
                        description:
                          - A list of cookies to include in the cache key.
                        type: list
                        elements: str
                  header:
                    description:
                      - Which headers to include in the cache key.
                    type: dict
                    suboptions:
                      check_presence:
                        description:
                          - A list of headers to check for the presence of. The presence of these headers is
                            included in the cache key.
                        type: list
                        elements: str
                      contains:
                        description:
                          - A mapping of header names to a list of values. If a header is present in the
                            request and contains any of the values provided, its value is included in the
                            cache key.
                        type: dict
                      exclude_origin:
                        description:
                          - Whether to exclude the origin header in the cache key.
                        type: bool
                      include:
                        description:
                          - A list of headers to include in the cache key.
                        type: list
                        elements: str
                  host:
                    description:
                      - How to use the host in the cache key.
                    type: dict
                    suboptions:
                      resolved:
                        description:
                          - Whether to use the resolved host in the cache key.
                        type: bool
                  query_string:
                    description:
                      - Which query string parameters to include in or exclude from the cache key.
                    type: dict
                    suboptions:
                      exclude:
                        description:
                          - Which query string parameters to exclude from the cache key.
                        type: dict
                        suboptions:
                          all:
                            description:
                              - Whether to exclude all query string parameters from the cache key.
                            type: bool
                          list:
                            description:
                              - A list of query string parameters to exclude from the cache key.
                            type: list
                            elements: str
                      include:
                        description:
                          - Which query string parameters to include in the cache key.
                        type: dict
                        suboptions:
                          all:
                            description:
                              - Whether to include all query string parameters in the cache key.
                            type: bool
                          list:
                            description:
                              - A list of query string parameters to include in the cache key.
                            type: list
                            elements: str
                  user:
                    description:
                      - How to use characteristics of the request user agent in the cache key.
                    type: dict
                    suboptions:
                      device_type:
                        description:
                          - Whether to use the user agent's device type in the cache key.
                        type: bool
                      geo:
                        description:
                          - Whether to use the user agents's country in the cache key.
                        type: bool
                      lang:
                        description:
                          - Whether to use the user agent's language in the cache key.
                        type: bool
              ignore_query_strings_order:
                description:
                  - Whether to treat requests with the same query parameters the same, regardless of the order
                    those query parameters are in.
                type: bool
          cache_reserve:
            description:
              - Settings to determine whether the request's response from origin is eligible for Cache Reserve
                (requires a Cache Reserve add-on plan).
            type: dict
            suboptions:
              eligible:
                description:
                  - Whether Cache Reserve is enabled. If this is true and a request meets eligibility
                    criteria, Cloudflare will write the resource to Cache Reserve.
                type: bool
                required: true
              minimum_file_size:
                description:
                  - The minimum file size eligible for storage in Cache Reserve.
                type: int
          content:
            description:
              - The response content.
            type: str
          content_converter:
            description:
              - Whether to enable content conversion (e.g., HTML to Markdown).
            type: bool
          content_type:
            description:
              - The content type header to set with the error response.
            type: str
            choices:
              - application/json
              - text/html
              - text/plain
              - text/xml
          cookie_fields:
            description:
              - The cookie fields to log.
            type: list
            elements: dict
            suboptions:
              name:
                description:
                  - The name of the cookie.
                type: str
                required: true
          disable_apps:
            description:
              - Whether to disable Cloudflare Apps.
            type: bool
          disable_rum:
            description:
              - Whether to disable Real User Monitoring (RUM).
            type: bool
          disable_zaraz:
            description:
              - Whether to disable Zaraz.
            type: bool
          edge_ttl:
            description:
              - How long the Cloudflare edge network should cache the response.
            type: dict
            suboptions:
              default:
                description:
                  - The edge TTL (in seconds) if you choose the "override_origin" mode.
                type: int
              mode:
                description:
                  - The edge TTL mode.
                type: str
                choices:
                  - respect_origin
                  - bypass_by_default
                  - override_origin
                required: true
              status_code_ttl:
                description:
                  - A list of TTLs to apply to specific status codes or status code ranges.
                type: list
                elements: dict
                suboptions:
                  status_code:
                    description:
                      - A single status code to apply the TTL to.
                      - Between 100 and 999.
                    type: int
                  status_code_range:
                    description:
                      - A range of status codes to apply the TTL to.
                    type: dict
                    suboptions:
                      from:
                        description:
                          - The lower bound of the range.
                          - Between 100 and 999.
                        type: int
                      to:
                        description:
                          - The upper bound of the range.
                          - Between 100 and 999.
                        type: int
                  value:
                    description:
                      - The time to cache the response for (in seconds). A value of 0 is equivalent to setting
                        the cache control header with the value "no-cache". A value of -1 is equivalent to
                        setting the cache control header with the value of "no-store".
                    type: int
                    required: true
          email_obfuscation:
            description:
              - Whether to enable Email Obfuscation.
            type: bool
          expression:
            description:
              - An expression to generate cache tags for set_cache_tags action.
            type: str
          fonts:
            description:
              - Whether to enable Cloudflare Fonts.
            type: bool
          from_list:
            description:
              - A redirect based on a bulk list lookup.
            type: dict
            suboptions:
              key:
                description:
                  - An expression that evaluates to the list lookup key.
                type: str
                required: true
              name:
                description:
                  - The name of the list to match against.
                type: str
                required: true
          from_value:
            description:
              - A redirect based on the request properties.
            type: dict
            suboptions:
              preserve_query_string:
                description:
                  - Whether to keep the query string of the original request.
                  - Cloudflare uses V(false) if you never set it.
                type: bool
              status_code:
                description:
                  - The status code to use for the redirect.
                type: int
                choices:
                  - 301
                  - 302
                  - 303
                  - 307
                  - 308
              target_url:
                description:
                  - A URL to redirect the request to.
                type: dict
                required: true
                suboptions:
                  expression:
                    description:
                      - An expression that evaluates to a URL to redirect the request to.
                    type: str
                  value:
                    description:
                      - A URL to redirect the request to.
                    type: str
          headers:
            description:
              - A map of headers to rewrite.
              - Each key is a name you choose. Each value is a dictionary with these keys.
              - C(expression) - An expression that evaluates to a value for the header.
              - C(operation) - The operation to perform on the header.
              - C(value) - A static value for the header.
            type: dict
          host_header:
            description:
              - A value to rewrite the HTTP host header to.
            type: str
          hotlink_protection:
            description:
              - Whether to enable Hotlink Protection.
            type: bool
          id:
            description:
              - The ID or name of the ruleset to execute.
            type: str
          immutable:
            description:
              - Set the immutable cache control directive.
            type: dict
            suboptions:
              cloudflare_only:
                description:
                  - Whether to apply the directive only to Cloudflare's cache.
                  - Cloudflare uses V(false) if you never set it.
                type: bool
              operation:
                description:
                  - The operation to perform.
                type: str
                choices:
                  - set
                  - remove
                required: true
          increment:
            description:
              - A delta to change the score by, which can be either positive or negative.
            type: int
          matched_data:
            description:
              - The configuration to use for matched data logging.
            type: dict
            suboptions:
              public_key:
                description:
                  - The public key to encrypt matched data logs with.
                type: str
                required: true
          max_age:
            description:
              - Set the max-age cache control directive.
            type: dict
            suboptions:
              cloudflare_only:
                description:
                  - Whether to apply the directive only to Cloudflare's cache.
                  - Cloudflare uses V(false) if you never set it.
                type: bool
              operation:
                description:
                  - The operation to perform.
                type: str
                choices:
                  - set
                  - remove
                required: true
              value:
                description:
                  - The value for the directive in seconds.
                type: int
          mirage:
            description:
              - Whether to enable Mirage.
            type: bool
          must_revalidate:
            description:
              - Set the must-revalidate cache control directive.
            type: dict
            suboptions:
              cloudflare_only:
                description:
                  - Whether to apply the directive only to Cloudflare's cache.
                  - Cloudflare uses V(false) if you never set it.
                type: bool
              operation:
                description:
                  - The operation to perform.
                type: str
                choices:
                  - set
                  - remove
                required: true
          must_understand:
            description:
              - Set the must-understand cache control directive.
            type: dict
            suboptions:
              cloudflare_only:
                description:
                  - Whether to apply the directive only to Cloudflare's cache.
                  - Cloudflare uses V(false) if you never set it.
                type: bool
              operation:
                description:
                  - The operation to perform.
                type: str
                choices:
                  - set
                  - remove
                required: true
          no_cache:
            description:
              - Set the no-cache cache control directive.
            type: dict
            suboptions:
              cloudflare_only:
                description:
                  - Whether to apply the directive only to Cloudflare's cache.
                  - Cloudflare uses V(false) if you never set it.
                type: bool
              operation:
                description:
                  - The operation to perform.
                type: str
                choices:
                  - set
                  - remove
                required: true
              qualifiers:
                description:
                  - The qualifiers for the directive.
                type: list
                elements: str
          no_store:
            description:
              - Set the no-store cache control directive.
            type: dict
            suboptions:
              cloudflare_only:
                description:
                  - Whether to apply the directive only to Cloudflare's cache.
                  - Cloudflare uses V(false) if you never set it.
                type: bool
              operation:
                description:
                  - The operation to perform.
                type: str
                choices:
                  - set
                  - remove
                required: true
          no_transform:
            description:
              - Set the no-transform cache control directive.
            type: dict
            suboptions:
              cloudflare_only:
                description:
                  - Whether to apply the directive only to Cloudflare's cache.
                  - Cloudflare uses V(false) if you never set it.
                type: bool
              operation:
                description:
                  - The operation to perform.
                type: str
                choices:
                  - set
                  - remove
                required: true
          operation:
            description:
              - The operation to perform for set_cache_tags action.
            type: str
            choices:
              - set
              - add
              - remove
          opportunistic_encryption:
            description:
              - Whether to enable Opportunistic Encryption.
            type: bool
          origin:
            description:
              - An origin to route to.
            type: dict
            suboptions:
              host:
                description:
                  - A resolved host to route to.
                type: str
              port:
                description:
                  - A destination port to route to.
                  - Between 1 and 65535.
                type: int
          origin_cache_control:
            description:
              - Whether Cloudflare will aim to strictly adhere to RFC 7234.
            type: bool
          origin_error_page_passthru:
            description:
              - Whether to generate Cloudflare error pages for issues from the origin server.
            type: bool
          origin_range_requests:
            description:
              - Controls whether Cloudflare fetches a large asset from the origin as a series of range
                requests instead of one whole-body request.
            type: dict
            suboptions:
              mode:
                description:
                  - Whether to use range requests. V(default) is the behaviour the zone gets without this
                    rule.
                type: str
                choices:
                  - "on"
                  - "off"
                  - default
                required: true
          overrides:
            description:
              - A set of overrides to apply to the target ruleset.
            type: dict
            suboptions:
              action:
                description:
                  - An action to override all rules with. This option has lower precedence than rule and
                    category overrides.
                type: str
              categories:
                description:
                  - A list of category-level overrides. This option has the second-highest precedence after
                    rule-level overrides.
                type: list
                elements: dict
                suboptions:
                  action:
                    description:
                      - The action to override rules in the category with.
                    type: str
                  category:
                    description:
                      - The name of the category to override.
                    type: str
                    required: true
                  enabled:
                    description:
                      - Whether to enable execution of rules in the category.
                    type: bool
                  sensitivity_level:
                    description:
                      - The sensitivity level to use for rules in the category. This option is only applicable
                        for DDoS phases.
                    type: str
                    choices:
                      - default
                      - medium
                      - low
                      - eoff
              enabled:
                description:
                  - Whether to enable execution of all rules. This option has lower precedence than rule and
                    category overrides.
                type: bool
              rules:
                description:
                  - A list of rule-level overrides. This option has the highest precedence.
                type: list
                elements: dict
                suboptions:
                  action:
                    description:
                      - The action to override the rule with.
                    type: str
                  enabled:
                    description:
                      - Whether to enable execution of the rule.
                    type: bool
                  id:
                    description:
                      - The ID of the rule to override.
                    type: str
                    required: true
                  score_threshold:
                    description:
                      - The score threshold to use for the rule.
                    type: int
                  sensitivity_level:
                    description:
                      - The sensitivity level to use for the rule. This option is only applicable for DDoS
                        phases.
                    type: str
                    choices:
                      - default
                      - medium
                      - low
                      - eoff
              sensitivity_level:
                description:
                  - A sensitivity level to set for all rules. This option has lower precedence than rule and
                    category overrides and is only applicable for DDoS phases.
                type: str
                choices:
                  - default
                  - medium
                  - low
                  - eoff
          phases:
            description:
              - A list of phases to skip the execution of. This option is incompatible with the rulesets
                option.
            type: list
            elements: str
            choices:
              - ddos_l4
              - ddos_l7
              - http_config_settings
              - http_custom_errors
              - http_log_custom_fields
              - http_ratelimit
              - http_request_cache_settings
              - http_request_dynamic_redirect
              - http_request_firewall_custom
              - http_request_firewall_managed
              - http_request_late_transform
              - http_request_origin
              - http_request_redirect
              - http_request_sanitize
              - http_request_sbfm
              - http_request_transform
              - http_response_cache_settings
              - http_response_compression
              - http_response_firewall_managed
              - http_response_headers_transform
              - magic_transit
              - magic_transit_ids_managed
              - magic_transit_managed
              - magic_transit_ratelimit
          polish:
            description:
              - The Polish level to configure.
            type: str
            choices:
              - "off"
              - lossless
              - lossy
              - webp
          private:
            description:
              - Set the private cache control directive.
            type: dict
            suboptions:
              cloudflare_only:
                description:
                  - Whether to apply the directive only to Cloudflare's cache.
                  - Cloudflare uses V(false) if you never set it.
                type: bool
              operation:
                description:
                  - The operation to perform.
                type: str
                choices:
                  - set
                  - remove
                required: true
              qualifiers:
                description:
                  - The qualifiers for the directive.
                type: list
                elements: str
          products:
            description:
              - A list of legacy security products to skip the execution of.
            type: list
            elements: str
            choices:
              - bic
              - hot
              - rateLimit
              - securityLevel
              - uaBlock
              - waf
              - zoneLockdown
          proxy_revalidate:
            description:
              - Set the proxy-revalidate cache control directive.
            type: dict
            suboptions:
              cloudflare_only:
                description:
                  - Whether to apply the directive only to Cloudflare's cache.
                  - Cloudflare uses V(false) if you never set it.
                type: bool
              operation:
                description:
                  - The operation to perform.
                type: str
                choices:
                  - set
                  - remove
                required: true
          public:
            description:
              - Set the public cache control directive.
            type: dict
            suboptions:
              cloudflare_only:
                description:
                  - Whether to apply the directive only to Cloudflare's cache.
                  - Cloudflare uses V(false) if you never set it.
                type: bool
              operation:
                description:
                  - The operation to perform.
                type: str
                choices:
                  - set
                  - remove
                required: true
          raw_response_fields:
            description:
              - The raw response fields to log.
            type: list
            elements: dict
            suboptions:
              name:
                description:
                  - The name of the response header.
                type: str
                required: true
              preserve_duplicates:
                description:
                  - Whether to log duplicate values of the same header.
                  - Cloudflare uses V(false) if you never set it.
                type: bool
          read_timeout:
            description:
              - A timeout value between two successive read operations to use for your origin server.
                Historically, the timeout value between two read options from Cloudflare to an origin server
                is 100 seconds. If you are attempting to reduce HTTP 524 errors because of timeouts from an
                origin server, try increasing this timeout value.
              - Between 100 and 6000.
            type: int
          redirects_for_ai_training:
            description:
              - Whether to redirect verified AI training crawlers to canonical URLs.
            type: bool
          request_body_buffering:
            description:
              - The request body buffering mode to configure.
            type: str
            choices:
              - none
              - standard
              - full
          request_fields:
            description:
              - The raw request fields to log.
            type: list
            elements: dict
            suboptions:
              name:
                description:
                  - The name of the header.
                type: str
                required: true
          respect_strong_etags:
            description:
              - Whether Cloudflare should respect strong ETag (entity tag) headers. If false, Cloudflare
                converts strong ETag headers to weak ETag headers.
            type: bool
          response:
            description:
              - The response to show when the block is applied.
            type: dict
            suboptions:
              content:
                description:
                  - The content to return.
                type: str
                required: true
              content_type:
                description:
                  - The type of the content to return.
                type: str
                required: true
              status_code:
                description:
                  - The status code to return.
                  - Between 400 and 499.
                type: int
                required: true
          response_body_buffering:
            description:
              - The response body buffering mode to configure.
            type: str
            choices:
              - none
              - standard
          response_fields:
            description:
              - The transformed response fields to log.
            type: list
            elements: dict
            suboptions:
              name:
                description:
                  - The name of the response header.
                type: str
                required: true
              preserve_duplicates:
                description:
                  - Whether to log duplicate values of the same header.
                  - Cloudflare uses V(false) if you never set it.
                type: bool
          rocket_loader:
            description:
              - Whether to enable Rocket Loader.
            type: bool
          rules:
            description:
              - A mapping of ruleset IDs to a list of rule IDs in that ruleset to skip the execution of. This
                option is incompatible with the ruleset option.
            type: dict
          ruleset:
            description:
              - A ruleset to skip the execution of. This option is incompatible with the rulesets option.
            type: str
            choices:
              - current
          rulesets:
            description:
              - A list of ruleset IDs to skip the execution of. This option is incompatible with the ruleset
                and phases options.
            type: list
            elements: str
          s_maxage:
            description:
              - Set the s-maxage cache control directive.
            type: dict
            suboptions:
              cloudflare_only:
                description:
                  - Whether to apply the directive only to Cloudflare's cache.
                  - Cloudflare uses V(false) if you never set it.
                type: bool
              operation:
                description:
                  - The operation to perform.
                type: str
                choices:
                  - set
                  - remove
                required: true
              value:
                description:
                  - The value for the directive in seconds.
                type: int
          security_level:
            description:
              - The Security Level to configure.
            type: str
            choices:
              - "off"
              - essentially_off
              - low
              - medium
              - high
              - under_attack
          serve_stale:
            description:
              - When to serve stale content from cache.
            type: dict
            suboptions:
              disable_stale_while_updating:
                description:
                  - Whether Cloudflare should disable serving stale content while getting the latest content
                    from the origin.
                type: bool
          server_side_excludes:
            description:
              - Whether to enable Server-Side Excludes.
            type: bool
          sni:
            description:
              - A Server Name Indication (SNI) override.
            type: dict
            suboptions:
              value:
                description:
                  - A value to override the SNI to.
                type: str
                required: true
          ssl:
            description:
              - The SSL level to configure.
            type: str
            choices:
              - "off"
              - flexible
              - full
              - strict
              - origin_pull
          stale_if_error:
            description:
              - Set the stale-if-error cache control directive.
            type: dict
            suboptions:
              cloudflare_only:
                description:
                  - Whether to apply the directive only to Cloudflare's cache.
                  - Cloudflare uses V(false) if you never set it.
                type: bool
              operation:
                description:
                  - The operation to perform.
                type: str
                choices:
                  - set
                  - remove
                required: true
              value:
                description:
                  - The value for the directive in seconds.
                type: int
          stale_while_revalidate:
            description:
              - Set the stale-while-revalidate cache control directive.
            type: dict
            suboptions:
              cloudflare_only:
                description:
                  - Whether to apply the directive only to Cloudflare's cache.
                  - Cloudflare uses V(false) if you never set it.
                type: bool
              operation:
                description:
                  - The operation to perform.
                type: str
                choices:
                  - set
                  - remove
                required: true
              value:
                description:
                  - The value for the directive in seconds.
                type: int
          status_code:
            description:
              - The status code to use for the error.
              - Between 400 and 999.
            type: int
          strip_etags:
            description:
              - Whether to strip the ETag header from the response.
            type: bool
          strip_last_modified:
            description:
              - Whether to strip the Last-Modified header from the response.
            type: bool
          strip_set_cookie:
            description:
              - Whether to strip the Set-Cookie header from the response.
            type: bool
          sxg:
            description:
              - Whether to enable Signed Exchanges (SXG).
            type: bool
          transformed_request_fields:
            description:
              - The transformed request fields to log.
            type: list
            elements: dict
            suboptions:
              name:
                description:
                  - The name of the header.
                type: str
                required: true
          uri:
            description:
              - A URI rewrite.
            type: dict
            suboptions:
              path:
                description:
                  - A URI path rewrite.
                type: dict
                suboptions:
                  expression:
                    description:
                      - An expression that evaluates to a value to rewrite the URI path to.
                    type: str
                  value:
                    description:
                      - A value to rewrite the URI path to.
                    type: str
              query:
                description:
                  - A URI query rewrite.
                type: dict
                suboptions:
                  expression:
                    description:
                      - An expression that evaluates to a value to rewrite the URI query to.
                    type: str
                  value:
                    description:
                      - A value to rewrite the URI query to.
                    type: str
          values:
            description:
              - The cache tag values for set_cache_tags action.
            type: list
            elements: str
          vary:
            description:
              - Controls how cached responses vary based on request headers. V(default) is required and
                applies to any Vary response header that does not have a per-header override.
            type: dict
            suboptions:
              default:
                description:
                  - Controls how response Vary headers without a per-header override contribute to the cache
                    key.
                type: dict
                required: true
                suboptions:
                  action:
                    description:
                      - How the header value is treated when building the cache key.
                    type: str
                    choices:
                      - bypass
                      - passthrough
                      - normalize
                    required: true
              headers:
                description:
                  - A mapping of lowercase request header names to their vary configuration.
                  - At most 50 characters.
                  - Each key is a name you choose. Each value is a dictionary with these keys.
                  - C(action) - How the header value is treated when building the cache key.
                  - C(languages) - The set of languages to normalize against. Only valid for the
                    V(accept-language) header.
                  - C(media_types) - The set of media types to normalize against. Only valid for the V(accept)
                    header.
                type: dict
          webmcp_enabled:
            description:
              - Whether to serve the WebMCP bridge script, which exposes the page's tools to browser AI
                agents.
            type: bool
          webmcp_packs:
            description:
              - Bundled WebMCP tool packs to activate for matching requests. An empty list disables all packs.
                Omitting this parameter leaves the pack selection unchanged. Does not enable the WebMCP bridge
                itself.
              - At most 100 items.
            type: list
            elements: str
      description:
        description:
          - An informative description of the rule.
        type: str
      enabled:
        description:
          - Whether the rule runs.
          - Cloudflare uses V(true) if you never set it.
        type: bool
      exposed_credential_check:
        description:
          - Configuration for exposed credential checking.
        type: dict
        suboptions:
          password_expression:
            description:
              - An expression that selects the password used in the credentials check.
            type: str
            required: true
          username_expression:
            description:
              - An expression that selects the user ID used in the credentials check.
            type: str
            required: true
      expression:
        description:
          - Which requests the rule applies to, in the Rules language.
        type: str
        required: true
      logging:
        description:
          - An object configuring the rule's logging behavior.
        type: dict
        suboptions:
          enabled:
            description:
              - Whether to generate a log when the rule matches.
            type: bool
      ratelimit:
        description:
          - An object configuring the rule's rate limit behavior.
        type: dict
        suboptions:
          characteristics:
            description:
              - Characteristics of the request on which the rate limit counter will be incremented.
            type: list
            elements: str
            required: true
          counting_expression:
            description:
              - An expression that defines when the rate limit counter should be incremented. It defaults to
                the same as the rule's expression.
            type: str
          mitigation_timeout:
            description:
              - Period of time in seconds after which the action will be disabled following its first
                execution.
            type: int
          period:
            description:
              - Period in seconds over which the counter is being incremented.
            type: int
            required: true
          requests_per_period:
            description:
              - The threshold of requests per period after which the action will be executed for the first
                time.
            type: int
          requests_to_origin:
            description:
              - Whether counting is only performed when an origin is reached.
              - Cloudflare uses V(false) if you never set it.
            type: bool
          score_per_period:
            description:
              - The score threshold per period for which the action will be executed the first time.
            type: int
          score_response_header_name:
            description:
              - A response header name provided by the origin, which contains the score to increment rate
                limit counter with.
            type: str
      ref:
        description:
          - Your own name for the rule, which must be unique in the ruleset. It lets the rule keep its ID when
            you change everything else.
        type: str
  keep_other_rules:
    description:
      - Whether to keep rules that aren't in O(rules). Rules with the same V(ref) are replaced, and new ones
        are added at the end. With V(state=absent) only the rules you list are removed. Use it when several
        teams share a ruleset.
      - Cloudflare uses V(false) if you never set it.
    type: bool
    default: false
  validate_rules:
    description:
      - Whether check mode also asks Cloudflare to validate the rules, so a wrong expression fails before you
        apply it. Cloudflare doesn't save anything.
      - Cloudflare uses V(false) if you never set it.
    type: bool
    default: false
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
  state:
    description:
      - Whether the ruleset should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - O(rules) is the complete list, in order. A rule that isn't in it is removed, unless you set
    O(keep_other_rules=true).
  - A changed rule keeps its ID when its C(ref), description, or expression and action stay the same.
  - The API token needs at least one of these permissions, depending on what you manage - C(Account WAF
    Write), C(Cache Settings Write), C(Config Settings Write), C(Dynamic URL Redirects Write), C(HTTP DDoS
    Managed Ruleset Write), C(Origin Write), C(Transform Rules Write), C(Zone WAF Write).
seealso:
  - name: Cloudflare documentation for rulesets
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/ruleset-engine/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Block sign-in attempts from outside Australia and New Zealand
  talorh.cloudflare.ruleset:
    zone_id: example.com
    phase: http_request_firewall_custom
    rules:
      - ref: sign_in_geo
        description: Sign in from Australia and New Zealand only
        expression: (http.request.uri.path eq "/login" and not ip.src.country in {"AU" "NZ"})
        action: block
    state: present
- name: Limit how often one address can call the API
  talorh.cloudflare.ruleset:
    zone_id: example.com
    phase: http_ratelimit
    rules:
      - ref: api_limit
        description: 100 requests a minute
        expression: starts_with(http.request.uri.path, "/api/")
        action: block
        ratelimit:
          characteristics:
            - cf.colo.id
            - ip.src
          period: 60
          requests_per_period: 100
          mitigation_timeout: 60
    state: present
- name: Turn on the Cloudflare Managed Ruleset for every Enterprise zone in the account
  talorh.cloudflare.ruleset:
    account_id: Example Bank
    phase: http_request_firewall_managed
    rules:
      - ref: managed_rules
        description: Cloudflare Managed Ruleset
        expression: (cf.zone.plan eq "ENT")
        action: execute
        action_parameters:
          id: efb7b8c949ac4650a09736fc376e9aee
    state: present
- name: Redirect the old site
  talorh.cloudflare.ruleset:
    zone_id: example.com
    phase: http_request_dynamic_redirect
    rules:
      - ref: old_site
        description: Send old.example.com to the new site
        expression: (http.host eq "old.example.com")
        action: redirect
        action_parameters:
          from_value:
            status_code: 301
            preserve_query_string: true
            target_url:
              expression: concat("https://www.example.com", http.request.uri.path)
    state: present
- name: Add one rule and leave the other teams' rules alone
  talorh.cloudflare.ruleset:
    zone_id: example.com
    phase: http_request_firewall_custom
    keep_other_rules: true
    rules:
      - ref: block_wp_admin
        description: No WordPress here
        expression: starts_with(http.request.uri.path, "/wp-admin")
        action: block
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
        - The unique ID of the account.
      returned: when Cloudflare returns it
      type: str
    description:
      description:
        - What the ruleset is for.
      returned: when Cloudflare returns it
      type: str
    id:
      description:
        - The unique ID of the ruleset.
      returned: when Cloudflare returns it
      type: str
    kind:
      description:
        - V(zone) is the main ruleset of a zone and V(root) is the main ruleset of an account. These are the
          defaults. V(custom) is a ruleset that a rule in the V(root) ruleset has to run.
      returned: when Cloudflare returns it
      type: str
    last_updated:
      description:
        - The timestamp of when the ruleset was last modified.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - The name of the ruleset. Only needed for a custom ruleset, because Cloudflare names the others.
      returned: when Cloudflare returns it
      type: str
    phase:
      description:
        - When the rules run, which also decides what they can do. For example V(http_request_firewall_custom)
          holds WAF custom rules, and V(http_ratelimit) holds rate limiting rules.
      returned: when Cloudflare returns it
      type: str
    rules:
      description:
        - Every rule in the ruleset, in the order they run.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        action:
          description:
            - What to do when the expression matches. The phase limits the actions you can use.
          returned: when Cloudflare returns it
          type: str
        action_parameters:
          description:
            - The parameters configuring the rule's action.
          returned: when Cloudflare returns it
          type: dict
          contains:
            additional_cacheable_ports:
              description:
                - A list of additional ports that caching should be enabled on.
              returned: when Cloudflare returns it
              type: list
              elements: int
            algorithms:
              description:
                - Custom order for compression algorithms.
              returned: when Cloudflare returns it
              type: list
              elements: dict
              contains:
                name:
                  description:
                    - Name of the compression algorithm to enable.
                  returned: when Cloudflare returns it
                  type: str
            asset_name:
              description:
                - The name of a custom asset to serve as the response.
              returned: when Cloudflare returns it
              type: str
            automatic_https_rewrites:
              description:
                - Whether to enable Automatic HTTPS Rewrites.
              returned: when Cloudflare returns it
              type: bool
            autominify:
              description:
                - Which file extensions to minify automatically.
              returned: when Cloudflare returns it
              type: dict
              contains:
                css:
                  description:
                    - Whether to minify CSS files.
                  returned: when Cloudflare returns it
                  type: bool
                html:
                  description:
                    - Whether to minify HTML files.
                  returned: when Cloudflare returns it
                  type: bool
                js:
                  description:
                    - Whether to minify JavaScript files.
                  returned: when Cloudflare returns it
                  type: bool
            bic:
              description:
                - Whether to enable Browser Integrity Check (BIC).
              returned: when Cloudflare returns it
              type: bool
            browser_ttl:
              description:
                - How long client browsers should cache the response. Cloudflare cache purge will not purge
                  content cached on client browsers, so high browser TTLs may lead to stale content.
              returned: when Cloudflare returns it
              type: dict
              contains:
                default:
                  description:
                    - The browser TTL (in seconds) if you choose the "override_origin" mode.
                  returned: when Cloudflare returns it
                  type: int
                mode:
                  description:
                    - The browser TTL mode.
                  returned: when Cloudflare returns it
                  type: str
            cache:
              description:
                - Whether the request's response from the origin is eligible for caching. Caching itself will
                  still depend on the cache control header and your other caching configurations.
              returned: when Cloudflare returns it
              type: bool
            cache_key:
              description:
                - Which components of the request are included in or excluded from the cache key Cloudflare
                  uses to store the response in cache.
              returned: when Cloudflare returns it
              type: dict
              contains:
                cache_by_device_type:
                  description:
                    - Whether to separate cached content based on the visitor's device type.
                  returned: when Cloudflare returns it
                  type: bool
                cache_deception_armor:
                  description:
                    - Whether to protect from web cache deception attacks, while allowing static assets to be
                      cached.
                  returned: when Cloudflare returns it
                  type: bool
                custom_key:
                  description:
                    - Which components of the request are included or excluded from the cache key.
                  returned: when Cloudflare returns it
                  type: dict
                  contains:
                    cookie:
                      description:
                        - Which cookies to include in the cache key.
                      returned: when Cloudflare returns it
                      type: dict
                      contains:
                        check_presence:
                          description:
                            - A list of cookies to check for the presence of. The presence of these cookies is
                              included in the cache key.
                          returned: when Cloudflare returns it
                          type: list
                          elements: str
                        include:
                          description:
                            - A list of cookies to include in the cache key.
                          returned: when Cloudflare returns it
                          type: list
                          elements: str
                    header:
                      description:
                        - Which headers to include in the cache key.
                      returned: when Cloudflare returns it
                      type: dict
                      contains:
                        check_presence:
                          description:
                            - A list of headers to check for the presence of. The presence of these headers is
                              included in the cache key.
                          returned: when Cloudflare returns it
                          type: list
                          elements: str
                        contains:
                          description:
                            - A mapping of header names to a list of values. If a header is present in the
                              request and contains any of the values provided, its value is included in the
                              cache key.
                          returned: when Cloudflare returns it
                          type: dict
                        exclude_origin:
                          description:
                            - Whether to exclude the origin header in the cache key.
                          returned: when Cloudflare returns it
                          type: bool
                        include:
                          description:
                            - A list of headers to include in the cache key.
                          returned: when Cloudflare returns it
                          type: list
                          elements: str
                    host:
                      description:
                        - How to use the host in the cache key.
                      returned: when Cloudflare returns it
                      type: dict
                      contains:
                        resolved:
                          description:
                            - Whether to use the resolved host in the cache key.
                          returned: when Cloudflare returns it
                          type: bool
                    query_string:
                      description:
                        - Which query string parameters to include in or exclude from the cache key.
                      returned: when Cloudflare returns it
                      type: dict
                      contains:
                        exclude:
                          description:
                            - Which query string parameters to exclude from the cache key.
                          returned: when Cloudflare returns it
                          type: dict
                          contains:
                            all:
                              description:
                                - Whether to exclude all query string parameters from the cache key.
                              returned: when Cloudflare returns it
                              type: bool
                            list:
                              description:
                                - A list of query string parameters to exclude from the cache key.
                              returned: when Cloudflare returns it
                              type: list
                              elements: str
                        include:
                          description:
                            - Which query string parameters to include in the cache key.
                          returned: when Cloudflare returns it
                          type: dict
                          contains:
                            all:
                              description:
                                - Whether to include all query string parameters in the cache key.
                              returned: when Cloudflare returns it
                              type: bool
                            list:
                              description:
                                - A list of query string parameters to include in the cache key.
                              returned: when Cloudflare returns it
                              type: list
                              elements: str
                    user:
                      description:
                        - How to use characteristics of the request user agent in the cache key.
                      returned: when Cloudflare returns it
                      type: dict
                      contains:
                        device_type:
                          description:
                            - Whether to use the user agent's device type in the cache key.
                          returned: when Cloudflare returns it
                          type: bool
                        geo:
                          description:
                            - Whether to use the user agents's country in the cache key.
                          returned: when Cloudflare returns it
                          type: bool
                        lang:
                          description:
                            - Whether to use the user agent's language in the cache key.
                          returned: when Cloudflare returns it
                          type: bool
                ignore_query_strings_order:
                  description:
                    - Whether to treat requests with the same query parameters the same, regardless of the
                      order those query parameters are in.
                  returned: when Cloudflare returns it
                  type: bool
            cache_reserve:
              description:
                - Settings to determine whether the request's response from origin is eligible for Cache
                  Reserve (requires a Cache Reserve add-on plan).
              returned: when Cloudflare returns it
              type: dict
              contains:
                eligible:
                  description:
                    - Whether Cache Reserve is enabled. If this is true and a request meets eligibility
                      criteria, Cloudflare will write the resource to Cache Reserve.
                  returned: when Cloudflare returns it
                  type: bool
                minimum_file_size:
                  description:
                    - The minimum file size eligible for storage in Cache Reserve.
                  returned: when Cloudflare returns it
                  type: int
            content:
              description:
                - The response content.
              returned: when Cloudflare returns it
              type: str
            content_converter:
              description:
                - Whether to enable content conversion (e.g., HTML to Markdown).
              returned: when Cloudflare returns it
              type: bool
            content_type:
              description:
                - The content type header to set with the error response.
              returned: when Cloudflare returns it
              type: str
            cookie_fields:
              description:
                - The cookie fields to log.
              returned: when Cloudflare returns it
              type: list
              elements: dict
              contains:
                name:
                  description:
                    - The name of the cookie.
                  returned: when Cloudflare returns it
                  type: str
            disable_apps:
              description:
                - Whether to disable Cloudflare Apps.
              returned: when Cloudflare returns it
              type: bool
            disable_rum:
              description:
                - Whether to disable Real User Monitoring (RUM).
              returned: when Cloudflare returns it
              type: bool
            disable_zaraz:
              description:
                - Whether to disable Zaraz.
              returned: when Cloudflare returns it
              type: bool
            edge_ttl:
              description:
                - How long the Cloudflare edge network should cache the response.
              returned: when Cloudflare returns it
              type: dict
              contains:
                default:
                  description:
                    - The edge TTL (in seconds) if you choose the "override_origin" mode.
                  returned: when Cloudflare returns it
                  type: int
                mode:
                  description:
                    - The edge TTL mode.
                  returned: when Cloudflare returns it
                  type: str
                status_code_ttl:
                  description:
                    - A list of TTLs to apply to specific status codes or status code ranges.
                  returned: when Cloudflare returns it
                  type: list
                  elements: dict
                  contains:
                    status_code:
                      description:
                        - A single status code to apply the TTL to.
                      returned: when Cloudflare returns it
                      type: int
                    status_code_range:
                      description:
                        - A range of status codes to apply the TTL to.
                      returned: when Cloudflare returns it
                      type: dict
                      contains:
                        from:
                          description:
                            - The lower bound of the range.
                          returned: when Cloudflare returns it
                          type: int
                        to:
                          description:
                            - The upper bound of the range.
                          returned: when Cloudflare returns it
                          type: int
                    value:
                      description:
                        - The time to cache the response for (in seconds). A value of 0 is equivalent to
                          setting the cache control header with the value "no-cache". A value of -1 is
                          equivalent to setting the cache control header with the value of "no-store".
                      returned: when Cloudflare returns it
                      type: int
            email_obfuscation:
              description:
                - Whether to enable Email Obfuscation.
              returned: when Cloudflare returns it
              type: bool
            expression:
              description:
                - An expression to generate cache tags for set_cache_tags action.
              returned: when Cloudflare returns it
              type: str
            fonts:
              description:
                - Whether to enable Cloudflare Fonts.
              returned: when Cloudflare returns it
              type: bool
            from_list:
              description:
                - A redirect based on a bulk list lookup.
              returned: when Cloudflare returns it
              type: dict
              contains:
                key:
                  description:
                    - An expression that evaluates to the list lookup key.
                  returned: when Cloudflare returns it
                  type: str
                name:
                  description:
                    - The name of the list to match against.
                  returned: when Cloudflare returns it
                  type: str
            from_value:
              description:
                - A redirect based on the request properties.
              returned: when Cloudflare returns it
              type: dict
              contains:
                preserve_query_string:
                  description:
                    - Whether to keep the query string of the original request.
                  returned: when Cloudflare returns it
                  type: bool
                status_code:
                  description:
                    - The status code to use for the redirect.
                  returned: when Cloudflare returns it
                  type: int
                target_url:
                  description:
                    - A URL to redirect the request to.
                  returned: when Cloudflare returns it
                  type: dict
                  contains:
                    expression:
                      description:
                        - An expression that evaluates to a URL to redirect the request to.
                      returned: when Cloudflare returns it
                      type: str
                    value:
                      description:
                        - A URL to redirect the request to.
                      returned: when Cloudflare returns it
                      type: str
            headers:
              description:
                - A map of headers to rewrite.
              returned: when Cloudflare returns it
              type: dict
            host_header:
              description:
                - A value to rewrite the HTTP host header to.
              returned: when Cloudflare returns it
              type: str
            hotlink_protection:
              description:
                - Whether to enable Hotlink Protection.
              returned: when Cloudflare returns it
              type: bool
            id:
              description:
                - The ID of the ruleset to execute.
              returned: when Cloudflare returns it
              type: str
            immutable:
              description:
                - Set the immutable cache control directive.
              returned: when Cloudflare returns it
              type: dict
              contains:
                cloudflare_only:
                  description:
                    - Whether to apply the directive only to Cloudflare's cache.
                  returned: when Cloudflare returns it
                  type: bool
                operation:
                  description:
                    - The operation to perform.
                  returned: when Cloudflare returns it
                  type: str
            increment:
              description:
                - A delta to change the score by, which can be either positive or negative.
              returned: when Cloudflare returns it
              type: int
            matched_data:
              description:
                - The configuration to use for matched data logging.
              returned: when Cloudflare returns it
              type: dict
              contains:
                public_key:
                  description:
                    - The public key to encrypt matched data logs with.
                  returned: when Cloudflare returns it
                  type: str
            max_age:
              description:
                - Set the max-age cache control directive.
              returned: when Cloudflare returns it
              type: dict
              contains:
                cloudflare_only:
                  description:
                    - Whether to apply the directive only to Cloudflare's cache.
                  returned: when Cloudflare returns it
                  type: bool
                operation:
                  description:
                    - The operation to perform.
                  returned: when Cloudflare returns it
                  type: str
                value:
                  description:
                    - The value for the directive in seconds.
                  returned: when Cloudflare returns it
                  type: int
            mirage:
              description:
                - Whether to enable Mirage.
              returned: when Cloudflare returns it
              type: bool
            must_revalidate:
              description:
                - Set the must-revalidate cache control directive.
              returned: when Cloudflare returns it
              type: dict
              contains:
                cloudflare_only:
                  description:
                    - Whether to apply the directive only to Cloudflare's cache.
                  returned: when Cloudflare returns it
                  type: bool
                operation:
                  description:
                    - The operation to perform.
                  returned: when Cloudflare returns it
                  type: str
            must_understand:
              description:
                - Set the must-understand cache control directive.
              returned: when Cloudflare returns it
              type: dict
              contains:
                cloudflare_only:
                  description:
                    - Whether to apply the directive only to Cloudflare's cache.
                  returned: when Cloudflare returns it
                  type: bool
                operation:
                  description:
                    - The operation to perform.
                  returned: when Cloudflare returns it
                  type: str
            no_cache:
              description:
                - Set the no-cache cache control directive.
              returned: when Cloudflare returns it
              type: dict
              contains:
                cloudflare_only:
                  description:
                    - Whether to apply the directive only to Cloudflare's cache.
                  returned: when Cloudflare returns it
                  type: bool
                operation:
                  description:
                    - The operation to perform.
                  returned: when Cloudflare returns it
                  type: str
                qualifiers:
                  description:
                    - The qualifiers for the directive.
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
            no_store:
              description:
                - Set the no-store cache control directive.
              returned: when Cloudflare returns it
              type: dict
              contains:
                cloudflare_only:
                  description:
                    - Whether to apply the directive only to Cloudflare's cache.
                  returned: when Cloudflare returns it
                  type: bool
                operation:
                  description:
                    - The operation to perform.
                  returned: when Cloudflare returns it
                  type: str
            no_transform:
              description:
                - Set the no-transform cache control directive.
              returned: when Cloudflare returns it
              type: dict
              contains:
                cloudflare_only:
                  description:
                    - Whether to apply the directive only to Cloudflare's cache.
                  returned: when Cloudflare returns it
                  type: bool
                operation:
                  description:
                    - The operation to perform.
                  returned: when Cloudflare returns it
                  type: str
            operation:
              description:
                - The operation to perform for set_cache_tags action.
              returned: when Cloudflare returns it
              type: str
            opportunistic_encryption:
              description:
                - Whether to enable Opportunistic Encryption.
              returned: when Cloudflare returns it
              type: bool
            origin:
              description:
                - An origin to route to.
              returned: when Cloudflare returns it
              type: dict
              contains:
                host:
                  description:
                    - A resolved host to route to.
                  returned: when Cloudflare returns it
                  type: str
                port:
                  description:
                    - A destination port to route to.
                  returned: when Cloudflare returns it
                  type: int
            origin_cache_control:
              description:
                - Whether Cloudflare will aim to strictly adhere to RFC 7234.
              returned: when Cloudflare returns it
              type: bool
            origin_error_page_passthru:
              description:
                - Whether to generate Cloudflare error pages for issues from the origin server.
              returned: when Cloudflare returns it
              type: bool
            origin_range_requests:
              description:
                - Controls whether Cloudflare fetches a large asset from the origin as a series of range
                  requests instead of one whole-body request.
              returned: when Cloudflare returns it
              type: dict
              contains:
                mode:
                  description:
                    - Whether to use range requests. V(default) is the behaviour the zone gets without this
                      rule.
                  returned: when Cloudflare returns it
                  type: str
            overrides:
              description:
                - A set of overrides to apply to the target ruleset.
              returned: when Cloudflare returns it
              type: dict
              contains:
                action:
                  description:
                    - An action to override all rules with. This option has lower precedence than rule and
                      category overrides.
                  returned: when Cloudflare returns it
                  type: str
                categories:
                  description:
                    - A list of category-level overrides. This option has the second-highest precedence after
                      rule-level overrides.
                  returned: when Cloudflare returns it
                  type: list
                  elements: dict
                  contains:
                    action:
                      description:
                        - The action to override rules in the category with.
                      returned: when Cloudflare returns it
                      type: str
                    category:
                      description:
                        - The name of the category to override.
                      returned: when Cloudflare returns it
                      type: str
                    enabled:
                      description:
                        - Whether to enable execution of rules in the category.
                      returned: when Cloudflare returns it
                      type: bool
                    sensitivity_level:
                      description:
                        - The sensitivity level to use for rules in the category. This option is only
                          applicable for DDoS phases.
                      returned: when Cloudflare returns it
                      type: str
                enabled:
                  description:
                    - Whether to enable execution of all rules. This option has lower precedence than rule and
                      category overrides.
                  returned: when Cloudflare returns it
                  type: bool
                rules:
                  description:
                    - A list of rule-level overrides. This option has the highest precedence.
                  returned: when Cloudflare returns it
                  type: list
                  elements: dict
                  contains:
                    action:
                      description:
                        - The action to override the rule with.
                      returned: when Cloudflare returns it
                      type: str
                    enabled:
                      description:
                        - Whether to enable execution of the rule.
                      returned: when Cloudflare returns it
                      type: bool
                    id:
                      description:
                        - The ID of the rule to override.
                      returned: when Cloudflare returns it
                      type: str
                    score_threshold:
                      description:
                        - The score threshold to use for the rule.
                      returned: when Cloudflare returns it
                      type: int
                    sensitivity_level:
                      description:
                        - The sensitivity level to use for the rule. This option is only applicable for DDoS
                          phases.
                      returned: when Cloudflare returns it
                      type: str
                sensitivity_level:
                  description:
                    - A sensitivity level to set for all rules. This option has lower precedence than rule and
                      category overrides and is only applicable for DDoS phases.
                  returned: when Cloudflare returns it
                  type: str
            phases:
              description:
                - A list of phases to skip the execution of. This option is incompatible with the rulesets
                  option.
              returned: when Cloudflare returns it
              type: list
              elements: str
            polish:
              description:
                - The Polish level to configure.
              returned: when Cloudflare returns it
              type: str
            private:
              description:
                - Set the private cache control directive.
              returned: when Cloudflare returns it
              type: dict
              contains:
                cloudflare_only:
                  description:
                    - Whether to apply the directive only to Cloudflare's cache.
                  returned: when Cloudflare returns it
                  type: bool
                operation:
                  description:
                    - The operation to perform.
                  returned: when Cloudflare returns it
                  type: str
                qualifiers:
                  description:
                    - The qualifiers for the directive.
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
            products:
              description:
                - A list of legacy security products to skip the execution of.
              returned: when Cloudflare returns it
              type: list
              elements: str
            proxy_revalidate:
              description:
                - Set the proxy-revalidate cache control directive.
              returned: when Cloudflare returns it
              type: dict
              contains:
                cloudflare_only:
                  description:
                    - Whether to apply the directive only to Cloudflare's cache.
                  returned: when Cloudflare returns it
                  type: bool
                operation:
                  description:
                    - The operation to perform.
                  returned: when Cloudflare returns it
                  type: str
            public:
              description:
                - Set the public cache control directive.
              returned: when Cloudflare returns it
              type: dict
              contains:
                cloudflare_only:
                  description:
                    - Whether to apply the directive only to Cloudflare's cache.
                  returned: when Cloudflare returns it
                  type: bool
                operation:
                  description:
                    - The operation to perform.
                  returned: when Cloudflare returns it
                  type: str
            raw_response_fields:
              description:
                - The raw response fields to log.
              returned: when Cloudflare returns it
              type: list
              elements: dict
              contains:
                name:
                  description:
                    - The name of the response header.
                  returned: when Cloudflare returns it
                  type: str
                preserve_duplicates:
                  description:
                    - Whether to log duplicate values of the same header.
                  returned: when Cloudflare returns it
                  type: bool
            read_timeout:
              description:
                - A timeout value between two successive read operations to use for your origin server.
                  Historically, the timeout value between two read options from Cloudflare to an origin server
                  is 100 seconds. If you are attempting to reduce HTTP 524 errors because of timeouts from an
                  origin server, try increasing this timeout value.
              returned: when Cloudflare returns it
              type: int
            redirects_for_ai_training:
              description:
                - Whether to redirect verified AI training crawlers to canonical URLs.
              returned: when Cloudflare returns it
              type: bool
            request_body_buffering:
              description:
                - The request body buffering mode to configure.
              returned: when Cloudflare returns it
              type: str
            request_fields:
              description:
                - The raw request fields to log.
              returned: when Cloudflare returns it
              type: list
              elements: dict
              contains:
                name:
                  description:
                    - The name of the header.
                  returned: when Cloudflare returns it
                  type: str
            respect_strong_etags:
              description:
                - Whether Cloudflare should respect strong ETag (entity tag) headers. If false, Cloudflare
                  converts strong ETag headers to weak ETag headers.
              returned: when Cloudflare returns it
              type: bool
            response:
              description:
                - The response to show when the block is applied.
              returned: when Cloudflare returns it
              type: dict
              contains:
                content:
                  description:
                    - The content to return.
                  returned: when Cloudflare returns it
                  type: str
                content_type:
                  description:
                    - The type of the content to return.
                  returned: when Cloudflare returns it
                  type: str
                status_code:
                  description:
                    - The status code to return.
                  returned: when Cloudflare returns it
                  type: int
            response_body_buffering:
              description:
                - The response body buffering mode to configure.
              returned: when Cloudflare returns it
              type: str
            response_fields:
              description:
                - The transformed response fields to log.
              returned: when Cloudflare returns it
              type: list
              elements: dict
              contains:
                name:
                  description:
                    - The name of the response header.
                  returned: when Cloudflare returns it
                  type: str
                preserve_duplicates:
                  description:
                    - Whether to log duplicate values of the same header.
                  returned: when Cloudflare returns it
                  type: bool
            rocket_loader:
              description:
                - Whether to enable Rocket Loader.
              returned: when Cloudflare returns it
              type: bool
            rules:
              description:
                - A mapping of ruleset IDs to a list of rule IDs in that ruleset to skip the execution of.
                  This option is incompatible with the ruleset option.
              returned: when Cloudflare returns it
              type: dict
            ruleset:
              description:
                - A ruleset to skip the execution of. This option is incompatible with the rulesets option.
              returned: when Cloudflare returns it
              type: str
            rulesets:
              description:
                - A list of ruleset IDs to skip the execution of. This option is incompatible with the ruleset
                  and phases options.
              returned: when Cloudflare returns it
              type: list
              elements: str
            s_maxage:
              description:
                - Set the s-maxage cache control directive.
              returned: when Cloudflare returns it
              type: dict
              contains:
                cloudflare_only:
                  description:
                    - Whether to apply the directive only to Cloudflare's cache.
                  returned: when Cloudflare returns it
                  type: bool
                operation:
                  description:
                    - The operation to perform.
                  returned: when Cloudflare returns it
                  type: str
                value:
                  description:
                    - The value for the directive in seconds.
                  returned: when Cloudflare returns it
                  type: int
            security_level:
              description:
                - The Security Level to configure.
              returned: when Cloudflare returns it
              type: str
            serve_stale:
              description:
                - When to serve stale content from cache.
              returned: when Cloudflare returns it
              type: dict
              contains:
                disable_stale_while_updating:
                  description:
                    - Whether Cloudflare should disable serving stale content while getting the latest content
                      from the origin.
                  returned: when Cloudflare returns it
                  type: bool
            server_side_excludes:
              description:
                - Whether to enable Server-Side Excludes.
              returned: when Cloudflare returns it
              type: bool
            sni:
              description:
                - A Server Name Indication (SNI) override.
              returned: when Cloudflare returns it
              type: dict
              contains:
                value:
                  description:
                    - A value to override the SNI to.
                  returned: when Cloudflare returns it
                  type: str
            ssl:
              description:
                - The SSL level to configure.
              returned: when Cloudflare returns it
              type: str
            stale_if_error:
              description:
                - Set the stale-if-error cache control directive.
              returned: when Cloudflare returns it
              type: dict
              contains:
                cloudflare_only:
                  description:
                    - Whether to apply the directive only to Cloudflare's cache.
                  returned: when Cloudflare returns it
                  type: bool
                operation:
                  description:
                    - The operation to perform.
                  returned: when Cloudflare returns it
                  type: str
                value:
                  description:
                    - The value for the directive in seconds.
                  returned: when Cloudflare returns it
                  type: int
            stale_while_revalidate:
              description:
                - Set the stale-while-revalidate cache control directive.
              returned: when Cloudflare returns it
              type: dict
              contains:
                cloudflare_only:
                  description:
                    - Whether to apply the directive only to Cloudflare's cache.
                  returned: when Cloudflare returns it
                  type: bool
                operation:
                  description:
                    - The operation to perform.
                  returned: when Cloudflare returns it
                  type: str
                value:
                  description:
                    - The value for the directive in seconds.
                  returned: when Cloudflare returns it
                  type: int
            status_code:
              description:
                - The status code to use for the error.
              returned: when Cloudflare returns it
              type: int
            strip_etags:
              description:
                - Whether to strip the ETag header from the response.
              returned: when Cloudflare returns it
              type: bool
            strip_last_modified:
              description:
                - Whether to strip the Last-Modified header from the response.
              returned: when Cloudflare returns it
              type: bool
            strip_set_cookie:
              description:
                - Whether to strip the Set-Cookie header from the response.
              returned: when Cloudflare returns it
              type: bool
            sxg:
              description:
                - Whether to enable Signed Exchanges (SXG).
              returned: when Cloudflare returns it
              type: bool
            transformed_request_fields:
              description:
                - The transformed request fields to log.
              returned: when Cloudflare returns it
              type: list
              elements: dict
              contains:
                name:
                  description:
                    - The name of the header.
                  returned: when Cloudflare returns it
                  type: str
            uri:
              description:
                - A URI rewrite.
              returned: when Cloudflare returns it
              type: dict
              contains:
                path:
                  description:
                    - A URI path rewrite.
                  returned: when Cloudflare returns it
                  type: dict
                  contains:
                    expression:
                      description:
                        - An expression that evaluates to a value to rewrite the URI path to.
                      returned: when Cloudflare returns it
                      type: str
                    value:
                      description:
                        - A value to rewrite the URI path to.
                      returned: when Cloudflare returns it
                      type: str
                query:
                  description:
                    - A URI query rewrite.
                  returned: when Cloudflare returns it
                  type: dict
                  contains:
                    expression:
                      description:
                        - An expression that evaluates to a value to rewrite the URI query to.
                      returned: when Cloudflare returns it
                      type: str
                    value:
                      description:
                        - A value to rewrite the URI query to.
                      returned: when Cloudflare returns it
                      type: str
            values:
              description:
                - The cache tag values for set_cache_tags action.
              returned: when Cloudflare returns it
              type: list
              elements: str
            vary:
              description:
                - Controls how cached responses vary based on request headers. V(default) is required and
                  applies to any Vary response header that does not have a per-header override.
              returned: when Cloudflare returns it
              type: dict
              contains:
                default:
                  description:
                    - Controls how response Vary headers without a per-header override contribute to the cache
                      key.
                  returned: when Cloudflare returns it
                  type: dict
                  contains:
                    action:
                      description:
                        - How the header value is treated when building the cache key.
                      returned: when Cloudflare returns it
                      type: str
                headers:
                  description:
                    - A mapping of lowercase request header names to their vary configuration.
                  returned: when Cloudflare returns it
                  type: dict
            webmcp_enabled:
              description:
                - Whether to serve the WebMCP bridge script, which exposes the page's tools to browser AI
                  agents.
              returned: when Cloudflare returns it
              type: bool
            webmcp_packs:
              description:
                - Bundled WebMCP tool packs to activate for matching requests. An empty list disables all
                  packs. Omitting this parameter leaves the pack selection unchanged. Does not enable the
                  WebMCP bridge itself.
              returned: when Cloudflare returns it
              type: list
              elements: str
        description:
          description:
            - An informative description of the rule.
          returned: when Cloudflare returns it
          type: str
        enabled:
          description:
            - Whether the rule runs.
          returned: when Cloudflare returns it
          type: bool
        exposed_credential_check:
          description:
            - Configuration for exposed credential checking.
          returned: when Cloudflare returns it
          type: dict
          contains:
            password_expression:
              description:
                - An expression that selects the password used in the credentials check.
              returned: when Cloudflare returns it
              type: str
            username_expression:
              description:
                - An expression that selects the user ID used in the credentials check.
              returned: when Cloudflare returns it
              type: str
        expression:
          description:
            - Which requests the rule applies to, in the Rules language.
          returned: when Cloudflare returns it
          type: str
        id:
          description:
            - The unique ID of the rule.
          returned: when Cloudflare returns it
          type: str
        logging:
          description:
            - An object configuring the rule's logging behavior.
          returned: when Cloudflare returns it
          type: dict
          contains:
            enabled:
              description:
                - Whether to generate a log when the rule matches.
              returned: when Cloudflare returns it
              type: bool
        ratelimit:
          description:
            - An object configuring the rule's rate limit behavior.
          returned: when Cloudflare returns it
          type: dict
          contains:
            characteristics:
              description:
                - Characteristics of the request on which the rate limit counter will be incremented.
              returned: when Cloudflare returns it
              type: list
              elements: str
            counting_expression:
              description:
                - An expression that defines when the rate limit counter should be incremented. It defaults to
                  the same as the rule's expression.
              returned: when Cloudflare returns it
              type: str
            mitigation_timeout:
              description:
                - Period of time in seconds after which the action will be disabled following its first
                  execution.
              returned: when Cloudflare returns it
              type: int
            period:
              description:
                - Period in seconds over which the counter is being incremented.
              returned: when Cloudflare returns it
              type: int
            requests_per_period:
              description:
                - The threshold of requests per period after which the action will be executed for the first
                  time.
              returned: when Cloudflare returns it
              type: int
            requests_to_origin:
              description:
                - Whether counting is only performed when an origin is reached.
              returned: when Cloudflare returns it
              type: bool
            score_per_period:
              description:
                - The score threshold per period for which the action will be executed the first time.
              returned: when Cloudflare returns it
              type: int
            score_response_header_name:
              description:
                - A response header name provided by the origin, which contains the score to increment rate
                  limit counter with.
              returned: when Cloudflare returns it
              type: str
        ref:
          description:
            - Your own name for the rule, which must be unique in the ruleset. It lets the rule keep its ID
              when you change everything else.
          returned: when Cloudflare returns it
          type: str
    version:
      description:
        - The version of the ruleset.
      returned: when Cloudflare returns it
      type: str
    zone_id:
      description:
        - The unique ID of the zone.
      returned: when Cloudflare returns it
      type: str
    keep_other_rules:
      description:
        - Whether to keep rules that aren't in V(rules). Rules with the same V(ref) are replaced, and new ones
          are added at the end. With V(state=absent) only the rules you list are removed. Use it when several
          teams share a ruleset.
      returned: when Cloudflare returns it
      type: bool
    validate_rules:
      description:
        - Whether check mode also asks Cloudflare to validate the rules, so a wrong expression fails before
          you apply it. Cloudflare doesn't save anything.
      returned: when Cloudflare returns it
      type: bool
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.rulesets import Ruleset
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
)

DEFINITION = {
    "name": "ruleset",
    "fields": {
        "description": {},
        "kind": {"nocase": True},
        "name": {},
        "phase": {"nocase": True},
        "rules": {
            "fields": {
                "action": {"nocase": True},
                "action_parameters": {
                    "kept": True,
                    "fields": {
                        "additional_cacheable_ports": {},
                        "algorithms": {"fields": {"name": {"nocase": True}}},
                        "asset_name": {},
                        "automatic_https_rewrites": {},
                        "autominify": {
                            "fields": {"css": {"default": False}, "html": {"default": False}, "js": {"default": False}}
                        },
                        "bic": {},
                        "browser_ttl": {"fields": {"default": {}, "mode": {"nocase": True}}},
                        "cache": {},
                        "cache_key": {
                            "fields": {
                                "cache_by_device_type": {},
                                "cache_deception_armor": {},
                                "custom_key": {
                                    "fields": {
                                        "cookie": {"fields": {"check_presence": {}, "include": {}}},
                                        "header": {
                                            "fields": {
                                                "check_presence": {},
                                                "contains": {"map": True},
                                                "exclude_origin": {},
                                                "include": {},
                                            }
                                        },
                                        "host": {"fields": {"resolved": {}}},
                                        "query_string": {
                                            "fields": {
                                                "exclude": {"fields": {"all": {}, "list": {}}},
                                                "include": {"fields": {"all": {}, "list": {}}},
                                            }
                                        },
                                        "user": {"fields": {"device_type": {}, "geo": {}, "lang": {}}},
                                    }
                                },
                                "ignore_query_strings_order": {},
                            }
                        },
                        "cache_reserve": {"fields": {"eligible": {}, "minimum_file_size": {}}},
                        "content": {},
                        "content_converter": {},
                        "content_type": {"nocase": True},
                        "cookie_fields": {"fields": {"name": {}}},
                        "disable_apps": {},
                        "disable_rum": {},
                        "disable_zaraz": {},
                        "edge_ttl": {
                            "fields": {
                                "default": {},
                                "mode": {"nocase": True},
                                "status_code_ttl": {
                                    "fields": {
                                        "status_code": {},
                                        "status_code_range": {"fields": {"from": {}, "to": {}}},
                                        "value": {},
                                    }
                                },
                            }
                        },
                        "email_obfuscation": {},
                        "expression": {},
                        "fonts": {},
                        "from_list": {"fields": {"key": {}, "name": {}}},
                        "from_value": {
                            "fields": {
                                "preserve_query_string": {"default": False},
                                "status_code": {},
                                "target_url": {"fields": {"expression": {}, "value": {}}},
                            }
                        },
                        "headers": {
                            "map": True,
                            "fields": {"expression": {}, "operation": {"nocase": True}, "value": {}},
                        },
                        "host_header": {},
                        "hotlink_protection": {},
                        "id": {"ref": "managed_ruleset"},
                        "immutable": {"fields": {"cloudflare_only": {"default": False}, "operation": {"nocase": True}}},
                        "increment": {},
                        "matched_data": {"fields": {"public_key": {}}},
                        "max_age": {
                            "wire": "max-age",
                            "fields": {
                                "cloudflare_only": {"default": False},
                                "operation": {"nocase": True},
                                "value": {},
                            },
                        },
                        "mirage": {},
                        "must_revalidate": {
                            "wire": "must-revalidate",
                            "fields": {"cloudflare_only": {"default": False}, "operation": {"nocase": True}},
                        },
                        "must_understand": {
                            "wire": "must-understand",
                            "fields": {"cloudflare_only": {"default": False}, "operation": {"nocase": True}},
                        },
                        "no_cache": {
                            "wire": "no-cache",
                            "fields": {
                                "cloudflare_only": {"default": False},
                                "operation": {"nocase": True},
                                "qualifiers": {},
                            },
                        },
                        "no_store": {
                            "wire": "no-store",
                            "fields": {"cloudflare_only": {"default": False}, "operation": {"nocase": True}},
                        },
                        "no_transform": {
                            "wire": "no-transform",
                            "fields": {"cloudflare_only": {"default": False}, "operation": {"nocase": True}},
                        },
                        "operation": {"nocase": True},
                        "opportunistic_encryption": {},
                        "origin": {"fields": {"host": {}, "port": {}}},
                        "origin_cache_control": {},
                        "origin_error_page_passthru": {},
                        "origin_range_requests": {"fields": {"mode": {}}},
                        "overrides": {
                            "fields": {
                                "action": {},
                                "categories": {
                                    "fields": {
                                        "action": {},
                                        "category": {},
                                        "enabled": {},
                                        "sensitivity_level": {"nocase": True},
                                    }
                                },
                                "enabled": {},
                                "rules": {
                                    "fields": {
                                        "action": {},
                                        "enabled": {},
                                        "id": {},
                                        "score_threshold": {},
                                        "sensitivity_level": {"nocase": True},
                                    }
                                },
                                "sensitivity_level": {"nocase": True},
                            }
                        },
                        "phases": {"nocase": True},
                        "polish": {"nocase": True},
                        "private": {
                            "fields": {
                                "cloudflare_only": {"default": False},
                                "operation": {"nocase": True},
                                "qualifiers": {},
                            }
                        },
                        "products": {"nocase": True},
                        "proxy_revalidate": {
                            "wire": "proxy-revalidate",
                            "fields": {"cloudflare_only": {"default": False}, "operation": {"nocase": True}},
                        },
                        "public": {"fields": {"cloudflare_only": {"default": False}, "operation": {"nocase": True}}},
                        "raw_response_fields": {"fields": {"name": {}, "preserve_duplicates": {"default": False}}},
                        "read_timeout": {},
                        "redirects_for_ai_training": {},
                        "request_body_buffering": {"nocase": True},
                        "request_fields": {"fields": {"name": {}}},
                        "respect_strong_etags": {},
                        "response": {"fields": {"content": {}, "content_type": {}, "status_code": {}}},
                        "response_body_buffering": {"nocase": True},
                        "response_fields": {"fields": {"name": {}, "preserve_duplicates": {"default": False}}},
                        "rocket_loader": {},
                        "rules": {"map": True},
                        "ruleset": {"nocase": True},
                        "rulesets": {},
                        "s_maxage": {
                            "wire": "s-maxage",
                            "fields": {
                                "cloudflare_only": {"default": False},
                                "operation": {"nocase": True},
                                "value": {},
                            },
                        },
                        "security_level": {"nocase": True},
                        "serve_stale": {"fields": {"disable_stale_while_updating": {}}},
                        "server_side_excludes": {},
                        "sni": {"fields": {"value": {}}},
                        "ssl": {"nocase": True},
                        "stale_if_error": {
                            "wire": "stale-if-error",
                            "fields": {
                                "cloudflare_only": {"default": False},
                                "operation": {"nocase": True},
                                "value": {},
                            },
                        },
                        "stale_while_revalidate": {
                            "wire": "stale-while-revalidate",
                            "fields": {
                                "cloudflare_only": {"default": False},
                                "operation": {"nocase": True},
                                "value": {},
                            },
                        },
                        "status_code": {},
                        "strip_etags": {},
                        "strip_last_modified": {},
                        "strip_set_cookie": {},
                        "sxg": {},
                        "transformed_request_fields": {"fields": {"name": {}}},
                        "uri": {
                            "fields": {
                                "path": {"fields": {"expression": {}, "value": {}}},
                                "query": {"fields": {"expression": {}, "value": {}}},
                            }
                        },
                        "values": {},
                        "vary": {
                            "fields": {
                                "default": {"fields": {"action": {}}},
                                "headers": {"map": True, "fields": {"action": {}, "languages": {}, "media_types": {}}},
                            }
                        },
                        "webmcp_enabled": {},
                        "webmcp_packs": {},
                    },
                },
                "description": {"kept": True},
                "enabled": {"default": True},
                "exposed_credential_check": {"fields": {"password_expression": {}, "username_expression": {}}},
                "expression": {},
                "logging": {"kept": True, "fields": {"enabled": {"kept": True}}},
                "ratelimit": {
                    "fields": {
                        "characteristics": {},
                        "counting_expression": {},
                        "mitigation_timeout": {"kept": True},
                        "period": {},
                        "requests_per_period": {},
                        "requests_to_origin": {"default": False},
                        "score_per_period": {},
                        "score_response_header_name": {},
                    }
                },
                "ref": {"kept": True},
            }
        },
    },
    "create": ["POST", "/{scope}/rulesets"],
    "read": ["GET", "/{scope}/rulesets/{id}"],
    "update": ["PUT", "/{scope}/rulesets/{id}"],
    "delete": ["DELETE", "/{scope}/rulesets/{id}"],
    "list": "/{scope}/rulesets",
    "match": ["name"],
    "required": ["phase"],
    "immutable": ["kind", "name", "phase"],
    "targets": {"managed_ruleset": {"label": "ruleset", "list": "/{scope}/rulesets", "name": "name", "id": "id"}},
}

ARGUMENT_SPEC = {
    "account_id": dict(type="str"),
    "zone_id": dict(type="str"),
    "id": dict(type="str"),
    "description": dict(type="str"),
    "kind": dict(type="str", choices=["managed", "custom", "root", "zone"]),
    "name": dict(type="str"),
    "phase": dict(
        type="str",
        choices=[
            "ddos_l4",
            "ddos_l7",
            "http_config_settings",
            "http_custom_errors",
            "http_log_custom_fields",
            "http_ratelimit",
            "http_request_cache_settings",
            "http_request_dynamic_redirect",
            "http_request_firewall_custom",
            "http_request_firewall_managed",
            "http_request_late_transform",
            "http_request_origin",
            "http_request_redirect",
            "http_request_sanitize",
            "http_request_sbfm",
            "http_request_transform",
            "http_response_cache_settings",
            "http_response_compression",
            "http_response_firewall_managed",
            "http_response_headers_transform",
            "magic_transit",
            "magic_transit_ids_managed",
            "magic_transit_managed",
            "magic_transit_ratelimit",
        ],
    ),
    "rules": dict(
        type="list",
        elements="dict",
        options={
            "action": dict(
                type="str",
                choices=[
                    "block",
                    "challenge",
                    "compress_response",
                    "ddos_dynamic",
                    "execute",
                    "force_connection_close",
                    "js_challenge",
                    "log",
                    "log_custom_field",
                    "managed_challenge",
                    "redirect",
                    "rewrite",
                    "route",
                    "score",
                    "serve_error",
                    "set_cache_control",
                    "set_cache_settings",
                    "set_cache_tags",
                    "set_config",
                    "skip",
                ],
                required=True,
            ),
            "action_parameters": dict(
                type="dict",
                options={
                    "additional_cacheable_ports": dict(type="list", elements="int"),
                    "algorithms": dict(
                        type="list",
                        elements="dict",
                        options={
                            "name": dict(type="str", choices=["none", "auto", "default", "gzip", "brotli", "zstd"]),
                        },
                    ),
                    "asset_name": dict(type="str"),
                    "automatic_https_rewrites": dict(type="bool"),
                    "autominify": dict(
                        type="dict",
                        options={
                            "css": dict(type="bool"),
                            "html": dict(type="bool"),
                            "js": dict(type="bool"),
                        },
                    ),
                    "bic": dict(type="bool"),
                    "browser_ttl": dict(
                        type="dict",
                        options={
                            "default": dict(type="int"),
                            "mode": dict(
                                type="str",
                                choices=["respect_origin", "bypass_by_default", "override_origin", "bypass"],
                                required=True,
                            ),
                        },
                    ),
                    "cache": dict(type="bool"),
                    "cache_key": dict(
                        type="dict",
                        options={
                            "cache_by_device_type": dict(type="bool"),
                            "cache_deception_armor": dict(type="bool"),
                            "custom_key": dict(
                                type="dict",
                                options={
                                    "cookie": dict(
                                        type="dict",
                                        options={
                                            "check_presence": dict(type="list", elements="str"),
                                            "include": dict(type="list", elements="str"),
                                        },
                                    ),
                                    "header": dict(
                                        type="dict",
                                        options={
                                            "check_presence": dict(type="list", elements="str"),
                                            "contains": dict(type="dict"),
                                            "exclude_origin": dict(type="bool"),
                                            "include": dict(type="list", elements="str"),
                                        },
                                    ),
                                    "host": dict(
                                        type="dict",
                                        options={
                                            "resolved": dict(type="bool"),
                                        },
                                    ),
                                    "query_string": dict(
                                        type="dict",
                                        options={
                                            "exclude": dict(
                                                type="dict",
                                                options={
                                                    "all": dict(type="bool"),
                                                    "list": dict(type="list", elements="str"),
                                                },
                                            ),
                                            "include": dict(
                                                type="dict",
                                                options={
                                                    "all": dict(type="bool"),
                                                    "list": dict(type="list", elements="str"),
                                                },
                                            ),
                                        },
                                    ),
                                    "user": dict(
                                        type="dict",
                                        options={
                                            "device_type": dict(type="bool"),
                                            "geo": dict(type="bool"),
                                            "lang": dict(type="bool"),
                                        },
                                    ),
                                },
                                no_log=False,
                            ),
                            "ignore_query_strings_order": dict(type="bool"),
                        },
                        no_log=False,
                    ),
                    "cache_reserve": dict(
                        type="dict",
                        options={
                            "eligible": dict(type="bool", required=True),
                            "minimum_file_size": dict(type="int"),
                        },
                    ),
                    "content": dict(type="str"),
                    "content_converter": dict(type="bool"),
                    "content_type": dict(
                        type="str", choices=["application/json", "text/html", "text/plain", "text/xml"]
                    ),
                    "cookie_fields": dict(
                        type="list",
                        elements="dict",
                        options={
                            "name": dict(type="str", required=True),
                        },
                    ),
                    "disable_apps": dict(type="bool"),
                    "disable_rum": dict(type="bool"),
                    "disable_zaraz": dict(type="bool"),
                    "edge_ttl": dict(
                        type="dict",
                        options={
                            "default": dict(type="int"),
                            "mode": dict(
                                type="str",
                                choices=["respect_origin", "bypass_by_default", "override_origin"],
                                required=True,
                            ),
                            "status_code_ttl": dict(
                                type="list",
                                elements="dict",
                                options={
                                    "status_code": dict(type="int"),
                                    "status_code_range": dict(
                                        type="dict",
                                        options={
                                            "from": dict(type="int"),
                                            "to": dict(type="int"),
                                        },
                                    ),
                                    "value": dict(type="int", required=True),
                                },
                            ),
                        },
                    ),
                    "email_obfuscation": dict(type="bool"),
                    "expression": dict(type="str"),
                    "fonts": dict(type="bool"),
                    "from_list": dict(
                        type="dict",
                        options={
                            "key": dict(type="str", required=True, no_log=False),
                            "name": dict(type="str", required=True),
                        },
                    ),
                    "from_value": dict(
                        type="dict",
                        options={
                            "preserve_query_string": dict(type="bool"),
                            "status_code": dict(type="int", choices=[301, 302, 303, 307, 308]),
                            "target_url": dict(
                                type="dict",
                                required=True,
                                options={
                                    "expression": dict(type="str"),
                                    "value": dict(type="str"),
                                },
                            ),
                        },
                    ),
                    "headers": dict(type="dict"),
                    "host_header": dict(type="str"),
                    "hotlink_protection": dict(type="bool"),
                    "id": dict(type="str"),
                    "immutable": dict(
                        type="dict",
                        options={
                            "cloudflare_only": dict(type="bool"),
                            "operation": dict(type="str", choices=["set", "remove"], required=True),
                        },
                    ),
                    "increment": dict(type="int"),
                    "matched_data": dict(
                        type="dict",
                        options={
                            "public_key": dict(type="str", required=True, no_log=False),
                        },
                    ),
                    "max_age": dict(
                        type="dict",
                        options={
                            "cloudflare_only": dict(type="bool"),
                            "operation": dict(type="str", choices=["set", "remove"], required=True),
                            "value": dict(type="int"),
                        },
                    ),
                    "mirage": dict(type="bool"),
                    "must_revalidate": dict(
                        type="dict",
                        options={
                            "cloudflare_only": dict(type="bool"),
                            "operation": dict(type="str", choices=["set", "remove"], required=True),
                        },
                    ),
                    "must_understand": dict(
                        type="dict",
                        options={
                            "cloudflare_only": dict(type="bool"),
                            "operation": dict(type="str", choices=["set", "remove"], required=True),
                        },
                    ),
                    "no_cache": dict(
                        type="dict",
                        options={
                            "cloudflare_only": dict(type="bool"),
                            "operation": dict(type="str", choices=["set", "remove"], required=True),
                            "qualifiers": dict(type="list", elements="str"),
                        },
                    ),
                    "no_store": dict(
                        type="dict",
                        options={
                            "cloudflare_only": dict(type="bool"),
                            "operation": dict(type="str", choices=["set", "remove"], required=True),
                        },
                    ),
                    "no_transform": dict(
                        type="dict",
                        options={
                            "cloudflare_only": dict(type="bool"),
                            "operation": dict(type="str", choices=["set", "remove"], required=True),
                        },
                    ),
                    "operation": dict(type="str", choices=["set", "add", "remove"]),
                    "opportunistic_encryption": dict(type="bool"),
                    "origin": dict(
                        type="dict",
                        options={
                            "host": dict(type="str"),
                            "port": dict(type="int"),
                        },
                    ),
                    "origin_cache_control": dict(type="bool"),
                    "origin_error_page_passthru": dict(type="bool"),
                    "origin_range_requests": dict(
                        type="dict",
                        options={
                            "mode": dict(type="str", choices=["on", "off", "default"], required=True),
                        },
                    ),
                    "overrides": dict(
                        type="dict",
                        options={
                            "action": dict(type="str"),
                            "categories": dict(
                                type="list",
                                elements="dict",
                                options={
                                    "action": dict(type="str"),
                                    "category": dict(type="str", required=True),
                                    "enabled": dict(type="bool"),
                                    "sensitivity_level": dict(type="str", choices=["default", "medium", "low", "eoff"]),
                                },
                            ),
                            "enabled": dict(type="bool"),
                            "rules": dict(
                                type="list",
                                elements="dict",
                                options={
                                    "action": dict(type="str"),
                                    "enabled": dict(type="bool"),
                                    "id": dict(type="str", required=True),
                                    "score_threshold": dict(type="int"),
                                    "sensitivity_level": dict(type="str", choices=["default", "medium", "low", "eoff"]),
                                },
                            ),
                            "sensitivity_level": dict(type="str", choices=["default", "medium", "low", "eoff"]),
                        },
                    ),
                    "phases": dict(
                        type="list",
                        elements="str",
                        choices=[
                            "ddos_l4",
                            "ddos_l7",
                            "http_config_settings",
                            "http_custom_errors",
                            "http_log_custom_fields",
                            "http_ratelimit",
                            "http_request_cache_settings",
                            "http_request_dynamic_redirect",
                            "http_request_firewall_custom",
                            "http_request_firewall_managed",
                            "http_request_late_transform",
                            "http_request_origin",
                            "http_request_redirect",
                            "http_request_sanitize",
                            "http_request_sbfm",
                            "http_request_transform",
                            "http_response_cache_settings",
                            "http_response_compression",
                            "http_response_firewall_managed",
                            "http_response_headers_transform",
                            "magic_transit",
                            "magic_transit_ids_managed",
                            "magic_transit_managed",
                            "magic_transit_ratelimit",
                        ],
                    ),
                    "polish": dict(type="str", choices=["off", "lossless", "lossy", "webp"]),
                    "private": dict(
                        type="dict",
                        options={
                            "cloudflare_only": dict(type="bool"),
                            "operation": dict(type="str", choices=["set", "remove"], required=True),
                            "qualifiers": dict(type="list", elements="str"),
                        },
                    ),
                    "products": dict(
                        type="list",
                        elements="str",
                        choices=["bic", "hot", "rateLimit", "securityLevel", "uaBlock", "waf", "zoneLockdown"],
                    ),
                    "proxy_revalidate": dict(
                        type="dict",
                        options={
                            "cloudflare_only": dict(type="bool"),
                            "operation": dict(type="str", choices=["set", "remove"], required=True),
                        },
                    ),
                    "public": dict(
                        type="dict",
                        options={
                            "cloudflare_only": dict(type="bool"),
                            "operation": dict(type="str", choices=["set", "remove"], required=True),
                        },
                    ),
                    "raw_response_fields": dict(
                        type="list",
                        elements="dict",
                        options={
                            "name": dict(type="str", required=True),
                            "preserve_duplicates": dict(type="bool"),
                        },
                    ),
                    "read_timeout": dict(type="int"),
                    "redirects_for_ai_training": dict(type="bool"),
                    "request_body_buffering": dict(type="str", choices=["none", "standard", "full"]),
                    "request_fields": dict(
                        type="list",
                        elements="dict",
                        options={
                            "name": dict(type="str", required=True),
                        },
                    ),
                    "respect_strong_etags": dict(type="bool"),
                    "response": dict(
                        type="dict",
                        options={
                            "content": dict(type="str", required=True),
                            "content_type": dict(type="str", required=True),
                            "status_code": dict(type="int", required=True),
                        },
                    ),
                    "response_body_buffering": dict(type="str", choices=["none", "standard"]),
                    "response_fields": dict(
                        type="list",
                        elements="dict",
                        options={
                            "name": dict(type="str", required=True),
                            "preserve_duplicates": dict(type="bool"),
                        },
                    ),
                    "rocket_loader": dict(type="bool"),
                    "rules": dict(type="dict"),
                    "ruleset": dict(type="str", choices=["current"]),
                    "rulesets": dict(type="list", elements="str"),
                    "s_maxage": dict(
                        type="dict",
                        options={
                            "cloudflare_only": dict(type="bool"),
                            "operation": dict(type="str", choices=["set", "remove"], required=True),
                            "value": dict(type="int"),
                        },
                    ),
                    "security_level": dict(
                        type="str", choices=["off", "essentially_off", "low", "medium", "high", "under_attack"]
                    ),
                    "serve_stale": dict(
                        type="dict",
                        options={
                            "disable_stale_while_updating": dict(type="bool"),
                        },
                    ),
                    "server_side_excludes": dict(type="bool"),
                    "sni": dict(
                        type="dict",
                        options={
                            "value": dict(type="str", required=True),
                        },
                    ),
                    "ssl": dict(type="str", choices=["off", "flexible", "full", "strict", "origin_pull"]),
                    "stale_if_error": dict(
                        type="dict",
                        options={
                            "cloudflare_only": dict(type="bool"),
                            "operation": dict(type="str", choices=["set", "remove"], required=True),
                            "value": dict(type="int"),
                        },
                    ),
                    "stale_while_revalidate": dict(
                        type="dict",
                        options={
                            "cloudflare_only": dict(type="bool"),
                            "operation": dict(type="str", choices=["set", "remove"], required=True),
                            "value": dict(type="int"),
                        },
                    ),
                    "status_code": dict(type="int"),
                    "strip_etags": dict(type="bool"),
                    "strip_last_modified": dict(type="bool"),
                    "strip_set_cookie": dict(type="bool"),
                    "sxg": dict(type="bool"),
                    "transformed_request_fields": dict(
                        type="list",
                        elements="dict",
                        options={
                            "name": dict(type="str", required=True),
                        },
                    ),
                    "uri": dict(
                        type="dict",
                        options={
                            "path": dict(
                                type="dict",
                                options={
                                    "expression": dict(type="str"),
                                    "value": dict(type="str"),
                                },
                            ),
                            "query": dict(
                                type="dict",
                                options={
                                    "expression": dict(type="str"),
                                    "value": dict(type="str"),
                                },
                            ),
                        },
                    ),
                    "values": dict(type="list", elements="str"),
                    "vary": dict(
                        type="dict",
                        options={
                            "default": dict(
                                type="dict",
                                required=True,
                                options={
                                    "action": dict(
                                        type="str", choices=["bypass", "passthrough", "normalize"], required=True
                                    ),
                                },
                            ),
                            "headers": dict(type="dict"),
                        },
                    ),
                    "webmcp_enabled": dict(type="bool"),
                    "webmcp_packs": dict(type="list", elements="str"),
                },
            ),
            "description": dict(type="str"),
            "enabled": dict(type="bool"),
            "exposed_credential_check": dict(
                type="dict",
                options={
                    "password_expression": dict(type="str", required=True, no_log=False),
                    "username_expression": dict(type="str", required=True),
                },
            ),
            "expression": dict(type="str", required=True),
            "logging": dict(
                type="dict",
                options={
                    "enabled": dict(type="bool"),
                },
            ),
            "ratelimit": dict(
                type="dict",
                options={
                    "characteristics": dict(type="list", elements="str", required=True),
                    "counting_expression": dict(type="str"),
                    "mitigation_timeout": dict(type="int"),
                    "period": dict(type="int", required=True),
                    "requests_per_period": dict(type="int"),
                    "requests_to_origin": dict(type="bool"),
                    "score_per_period": dict(type="int"),
                    "score_response_header_name": dict(type="str"),
                },
            ),
            "ref": dict(type="str"),
        },
    ),
    "keep_other_rules": dict(type="bool", default=False),
    "validate_rules": dict(type="bool", default=False),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(
        DEFINITION,
        ARGUMENT_SPEC,
        resource_class=Ruleset,
        mutually_exclusive=[("account_id", "zone_id")],
        required_one_of=[("account_id", "zone_id")],
    )


if __name__ == "__main__":
    main()
