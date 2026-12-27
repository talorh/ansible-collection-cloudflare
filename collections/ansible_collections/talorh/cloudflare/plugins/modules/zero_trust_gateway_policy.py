#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_gateway_policy
short_description: Manage Cloudflare Gateway policies
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates DNS, network, HTTP, egress and resolver policies.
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
      - The ID of an existing Gateway policy.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  action:
    description:
      - What to do with the traffic that matches. Each kind of policy allows different actions.
      - Required when the object doesn't exist yet.
    type: str
    choices:
      - "on"
      - "off"
      - allow
      - block
      - scan
      - noscan
      - safesearch
      - ytrestricted
      - isolate
      - noisolate
      - override
      - l4_override
      - egress
      - resolve
      - quarantine
      - redirect
      - forward
  description:
    description:
      - Specify the rule description.
    type: str
  device_posture:
    description:
      - The expression for the device.
    type: str
  enabled:
    description:
      - Whether the policy is on.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  expiration:
    description:
      - Defines the expiration time stamp and default duration of a DNS policy. Takes precedence over the
        policy's O(schedule) configuration, if any. This does not apply to HTTP or network policies. Settable
        only for V(dns) rules.
    type: dict
    suboptions:
      duration:
        description:
          - Defines the default duration a policy active in minutes. Must set in order to use the
            V(reset_expiration) endpoint on this rule.
        type: int
      expires_at:
        description:
          - Show the timestamp when the policy expires and stops applying. The value must follow RFC 3339 and
            include a UTC offset. The system accepts non-zero offsets but converts them to the equivalent
            UTC+00:00 value and returns timestamps with a trailing Z. Expiration policies ignore client
            timezones and expire globally at the specified expires_at time.
        type: str
        required: true
  filters:
    description:
      - The kind of policy. Use one of V(dns), V(http), V(l4), V(egress) or V(dns_resolver).
    type: list
    elements: str
    choices:
      - http
      - dns
      - l4
      - egress
      - dns_resolver
  identity:
    description:
      - The expression for the person, such as "any(identity.groups.name[*] in {"Finance"})".
    type: str
  name:
    description:
      - The name of the policy.
      - Required when the object doesn't exist yet.
    type: str
  precedence:
    description:
      - The place of the policy in the order. Lower numbers are checked first.
    type: int
  rule_settings:
    description:
      - More settings for some of the actions.
    type: dict
    suboptions:
      add_headers:
        description:
          - Add custom headers to allowed requests as key-value pairs. Use header names as keys that map to
            arrays of header values. Settable only for V(http) rules with the action set to V(allow).
        type: dict
      allow_child_bypass:
        description:
          - Set to enable MSP children to bypass this rule. Only parent MSP accounts can set this. this rule.
            Settable for all types of rules.
        type: bool
      biso_admin_controls:
        description:
          - Configure browser isolation behavior. Settable only for V(http) rules with the action set to
            V(isolate).
        type: dict
        suboptions:
          copy:
            description:
              - Configure copy behavior. If set to remote_only, users cannot copy isolated content from the
                remote browser to the local clipboard. If this field is absent, copying remains enabled.
                Applies only when version == "v2".
            type: str
            choices:
              - enabled
              - disabled
              - remote_only
          dcp:
            description:
              - Set to false to enable copy-pasting. Only applies when V(version == "v1").
            type: bool
          dd:
            description:
              - Set to false to enable downloading. Only applies when V(version == "v1").
            type: bool
          dk:
            description:
              - Set to false to enable keyboard usage. Only applies when V(version == "v1").
            type: bool
          download:
            description:
              - Configure download behavior. When set to remote_only, users can view downloads but cannot save
                them. If this field is absent, downloading remains enabled. Applies only when version == "v2".
            type: str
            choices:
              - enabled
              - disabled
              - remote_only
          dp:
            description:
              - Set to false to enable printing. Only applies when V(version == "v1").
            type: bool
          du:
            description:
              - Set to false to enable uploading. Only applies when V(version == "v1").
            type: bool
          keyboard:
            description:
              - Configure keyboard usage behavior. When set to enable_read_only_actions, only approved browser
                commands (find, copy, print, zoom, and select-all) may execute; other keyboard input is
                blocked from reaching the page. Copy and print remain subject to their independent controls.
                If this field is absent, keyboard usage remains enabled. Applies only when version == "v2".
                The enable_read_only_actions value requires an explicit version of "v2".
            type: str
            choices:
              - enabled
              - disabled
              - enable_read_only_actions
          paste:
            description:
              - Configure paste behavior. If set to remote_only, users cannot paste content from the local
                clipboard into isolated pages. If this field is absent, pasting remains enabled. Applies only
                when version == "v2".
            type: str
            choices:
              - enabled
              - disabled
              - remote_only
          printing:
            description:
              - Configure print behavior. Default, Printing is enabled. Applies only when version == "v2".
            type: str
            choices:
              - enabled
              - disabled
          upload:
            description:
              - Configure upload behavior. If this field is absent, uploading remains enabled. Applies only
                when version == "v2".
            type: str
            choices:
              - enabled
              - disabled
          version:
            description:
              - Indicate which version of the browser isolation controls should apply.
            type: str
            choices:
              - v1
              - v2
          wm_id:
            description:
              - Specify the watermark ID (UUID) to apply to the isolated browser session. When present,
                enables watermark rendering in the isolated browser.
            type: str
      block_page:
        description:
          - Configure custom block page settings. If missing or null, use the account settings. Settable only
            for V(http) rules with the action set to V(block).
        type: dict
        suboptions:
          include_context:
            description:
              - Specify whether to pass the context information as query parameters.
            type: bool
          target_uri:
            description:
              - Specify the URI to which the user is redirected.
            type: str
            required: true
      block_page_enabled:
        description:
          - Enable the custom block page. Settable only for V(dns) rules with action V(block).
        type: bool
      block_reason:
        description:
          - Explain why the rule blocks the request. The custom block page shows this text (if enabled).
            Settable only for V(dns), V(l4), and V(http) rules when the action set to V(block).
        type: str
      bypass_parent_rule:
        description:
          - Set to enable MSP accounts to bypass their parent's rules. Only MSP child accounts can set this.
            Settable for all types of rules.
        type: bool
      check_session:
        description:
          - Configure session check behavior. Settable only for V(l4) and V(http) rules with the action set to
            V(allow).
        type: dict
        suboptions:
          duration:
            description:
              - Sets the required session freshness threshold. The API returns a normalized version of this
                value.
            type: str
          enforce:
            description:
              - Enable session enforcement.
            type: bool
      delete_headers:
        description:
          - Remove headers from allowed requests by name. A maximum of 20 header operations (add + set +
            delete) is allowed per policy. Each header name may not exceed 256 bytes. Settable only for
            V(http) rules with the action set to V(allow).
        type: list
        elements: str
      dns_resolvers:
        description:
          - Configure custom resolvers to route queries that match the resolver policy. Unused with
            'resolve_dns_through_cloudflare' or 'resolve_dns_internally' settings. DNS queries get routed to
            the address closest to their origin. Only valid when a rule's action set to 'resolve'. Settable
            only for V(dns_resolver) rules.
        type: dict
        suboptions:
          ipv4:
            description:
              - The IPv4.
            type: list
            elements: dict
            suboptions:
              ip:
                description:
                  - Specify the IPv4 address of the upstream resolver.
                type: str
                required: true
              port:
                description:
                  - Specify a port number to use for the upstream resolver. Defaults to 53 if unspecified.
                type: int
              route_through_private_network:
                description:
                  - Indicate whether to connect to this resolver over a private network. Must set when vnet_id
                    set.
                type: bool
              vnet_id:
                description:
                  - Specify an optional virtual network for this resolver. Uses default virtual network id if
                    omitted.
                  - You can use a name in place of an ID.
                type: str
          ipv6:
            description:
              - The IPv6.
            type: list
            elements: dict
            suboptions:
              ip:
                description:
                  - Specify the IPv6 address of the upstream resolver.
                type: str
                required: true
              port:
                description:
                  - Specify a port number to use for the upstream resolver. Defaults to 53 if unspecified.
                type: int
              route_through_private_network:
                description:
                  - Indicate whether to connect to this resolver over a private network. Must set when vnet_id
                    set.
                type: bool
              vnet_id:
                description:
                  - Specify an optional virtual network for this resolver. Uses default virtual network id if
                    omitted.
                  - You can use a name in place of an ID.
                type: str
      egress:
        description:
          - Configure how Gateway Proxy traffic egresses. You can enable this setting for rules with Egress
            actions and filters, or omit it to indicate local egress via WARP IPs. Settable only for
            O(rule_settings.egress) rules.
        type: dict
        suboptions:
          ipv4:
            description:
              - Specify the IPv4 address to use for egress.
            type: str
          ipv4_fallback:
            description:
              - Specify the fallback IPv4 address to use for egress when the primary IPv4 fails. Set '0.0.0.0'
                to indicate local egress via WARP IPs.
            type: str
          ipv6:
            description:
              - Specify the IPv6 range to use for egress.
            type: str
      forensic_copy:
        description:
          - Configure whether a copy of the HTTP request will be sent to storage when the rule matches.
        type: dict
        suboptions:
          enabled:
            description:
              - Enable sending the copy to storage.
            type: bool
      forward:
        description:
          - Forward matching HTTP requests to a Worker. Required for V(http) rules with the action set to
            O(rule_settings.forward).
        type: dict
        suboptions:
          worker_id:
            description:
              - Specify the public Worker ID of the target Worker.
            type: str
            required: true
      ignore_cname_category_matches:
        description:
          - Ignore category matches at CNAME domains in a response. When off, evaluate categories in this rule
            against all CNAME domain categories in the response. Settable only for V(dns) and V(dns_resolver)
            rules.
        type: bool
      insecure_disable_dnssec_validation:
        description:
          - Specify whether to disable DNSSEC validation (for Allow actions) [INSECURE]. Settable only for
            V(dns) rules.
        type: bool
      ip_categories:
        description:
          - Enable IPs in DNS resolver category blocks. The system blocks only domain name categories unless
            you enable this setting. Settable only for V(dns) and V(dns_resolver) rules.
        type: bool
      ip_indicator_feeds:
        description:
          - Indicates whether to include IPs in DNS resolver indicator feed blocks. Default, indicator feeds
            block only domain names. Settable only for V(dns) and V(dns_resolver) rules.
        type: bool
      l4override:
        description:
          - Send matching traffic to the supplied destination IP address and port. Settable only for V(l4)
            rules with the action set to V(l4_override).
        type: dict
        suboptions:
          ip:
            description:
              - Defines the IPv4 or IPv6 address.
            type: str
          port:
            description:
              - Defines a port number to use for TCP/UDP overrides.
            type: int
      notification_settings:
        description:
          - Configure a notification to display on the user's device when this rule matched. Settable for all
            types of rules with the action set to V(block).
        type: dict
        suboptions:
          enabled:
            description:
              - Enable notification.
            type: bool
          include_context:
            description:
              - Indicates whether to pass the context information as query parameters.
            type: bool
          msg:
            description:
              - Customize the message shown in the notification.
            type: str
          support_url:
            description:
              - Defines an optional URL to direct users to additional information. If unset, the notification
                opens a block page.
            type: str
      override_host:
        description:
          - Defines a hostname for override, for the matching DNS queries. Settable only for V(dns) rules with
            the action set to V(override).
        type: str
      override_ips:
        description:
          - Defines a an IP or set of IPs for overriding matched DNS queries. Settable only for V(dns) rules
            with the action set to V(override).
        type: list
        elements: str
      payload_log:
        description:
          - Configure DLP payload logging. Settable only for V(http) rules.
        type: dict
        suboptions:
          enabled:
            description:
              - Enable DLP payload logging for this rule.
            type: bool
      quarantine:
        description:
          - Configure settings that apply to quarantine rules. Settable only for V(http) rules.
        type: dict
        suboptions:
          file_types:
            description:
              - Specify the types of files to sandbox.
            type: list
            elements: str
            choices:
              - exe
              - pdf
              - doc
              - docm
              - docx
              - rtf
              - ppt
              - pptx
              - xls
              - xlsm
              - xlsx
              - zip
              - rar
      redirect:
        description:
          - Apply settings to redirect rules. Settable only for V(http) rules with the action set to
            O(rule_settings.redirect).
        type: dict
        suboptions:
          include_context:
            description:
              - Specify whether to pass the context information as query parameters.
            type: bool
          preserve_path_and_query:
            description:
              - Specify whether to append the path and query parameters from the original request to
                target_uri.
            type: bool
          target_uri:
            description:
              - Specify the URI to which the user is redirected.
            type: str
            required: true
      resolve_dns_internally:
        description:
          - Configure to forward the query to the internal DNS service, passing the specified 'view_id' as
            input. Not used when 'dns_resolvers' is specified or 'resolve_dns_through_cloudflare' is set. Only
            valid when a rule's action set to 'resolve'. Settable only for V(dns_resolver) rules.
        type: dict
        suboptions:
          fallback:
            description:
              - Specify the fallback behavior to apply when the internal DNS response code differs from
                'NOERROR' or when the response data contains only CNAME records for 'A' or 'AAAA' queries.
            type: str
            choices:
              - none
              - public_dns
          view_id:
            description:
              - Specify the internal DNS view identifier to pass to the internal DNS service.
              - You can use a name in place of an ID.
            type: str
      resolve_dns_through_cloudflare:
        description:
          - Enable to send queries that match the policy to Cloudflare's default 1.1.1.1 DNS resolver. Cannot
            set when 'dns_resolvers' specified or 'resolve_dns_internally' is set. Only valid when a rule's
            action set to 'resolve'. Settable only for V(dns_resolver) rules.
        type: bool
      set_headers:
        description:
          - Replace existing headers on allowed requests with the specified key-value pairs. If a header does
            not exist, it is added. Header values may contain V(@{selector.name}) variable references that are
            interpolated at the edge. Use V(@@{) to escape a literal V(@{). A maximum of 20 header operations
            (add + set + delete) is allowed per policy. Each header name may not exceed 256 bytes and each
            header value may not exceed 4 KB. Settable only for V(http) rules with the action set to V(allow).
        type: dict
      untrusted_cert:
        description:
          - Configure behavior when an upstream certificate is invalid or an SSL error occurs. Settable only
            for V(http) rules with the action set to V(allow).
        type: dict
        suboptions:
          action:
            description:
              - Defines the action performed when an untrusted certificate seen. The default action an error
                with HTTP code 526.
            type: str
            choices:
              - pass_through
              - block
              - error
  schedule:
    description:
      - Defines the schedule for activating DNS policies. Settable only for V(dns) and V(dns_resolver) rules.
    type: dict
    suboptions:
      fri:
        description:
          - Specify the time intervals when the rule is active on Fridays, in the increasing order from
            00:00-24:00. If this parameter omitted, the rule is deactivated on Fridays.
        type: str
      mon:
        description:
          - Specify the time intervals when the rule is active on Mondays, in the increasing order from
            00:00-24:00(capped at maximum of 6 time splits). If this parameter omitted, the rule is
            deactivated on Mondays.
        type: str
      sat:
        description:
          - Specify the time intervals when the rule is active on Saturdays, in the increasing order from
            00:00-24:00. If this parameter omitted, the rule is deactivated on Saturdays.
        type: str
      sun:
        description:
          - Specify the time intervals when the rule is active on Sundays, in the increasing order from
            00:00-24:00. If this parameter omitted, the rule is deactivated on Sundays.
        type: str
      thu:
        description:
          - Specify the time intervals when the rule is active on Thursdays, in the increasing order from
            00:00-24:00. If this parameter omitted, the rule is deactivated on Thursdays.
        type: str
      time_zone:
        description:
          - Specify the time zone for rule evaluation. When a L(valid time zone city name,
            https://en.wikipedia.org/wiki/List_of_tz_database_time_zones#List) is provided, Gateway always
            uses the current time for that time zone. When this parameter is omitted, Gateway uses the time
            zone determined from the user's IP address. Colo time zone is used when the user's IP address does
            not resolve to a location.
        type: str
      tue:
        description:
          - Specify the time intervals when the rule is active on Tuesdays, in the increasing order from
            00:00-24:00. If this parameter omitted, the rule is deactivated on Tuesdays.
        type: str
      wed:
        description:
          - Specify the time intervals when the rule is active on Wednesdays, in the increasing order from
            00:00-24:00. If this parameter omitted, the rule is deactivated on Wednesdays.
        type: str
  traffic:
    description:
      - The expression for the traffic, such as "any(dns.content_category[*] in {68 178})".
    type: str
  match_on:
    description:
      - The options that identify an existing Gateway policy when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - action
      - device_posture
      - identity
      - name
      - precedence
      - traffic
    default:
      - name
  state:
    description:
      - Whether the Gateway policy should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Zero Trust Write) permission.
seealso:
  - name: Cloudflare documentation for Gateway policies
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/traffic-controls/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Block sites that are a security risk
  talorh.cloudflare.zero_trust_gateway_policy:
    account_id: Example Bank
    name: Block security risks
    action: block
    enabled: true
    filters:
      - dns
    traffic: any(dns.security_category[*] in {68 178 80 83 176 175 117 131 134 151 153})
    precedence: 10
    rule_settings:
      block_page_enabled: true
      block_reason: This site is a security risk
    state: present
- name: Don't inspect banking sites
  talorh.cloudflare.zero_trust_gateway_policy:
    account_id: Example Bank
    name: Do not inspect banking
    action: "off"
    enabled: true
    filters:
      - http
    traffic: any(http.conn.domains[*] in $f174e90afafe4643bbbc4a0ed4fc8415)
    precedence: 20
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
        - Specify the Cloudflare account identifier.
      returned: when Cloudflare returns it
      type: str
    action:
      description:
        - What to do with the traffic that matches. Each kind of policy allows different actions.
      returned: when Cloudflare returns it
      type: str
      sample: allow
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    deleted_at:
      description:
        - Indicate the date of deletion, if any.
      returned: when Cloudflare returns it
      type: str
    description:
      description:
        - Specify the rule description.
      returned: when Cloudflare returns it
      type: str
      sample: Block bad websites based on their host name.
    device_posture:
      description:
        - The expression for the device.
      returned: when Cloudflare returns it
      type: str
      sample: any(device_posture.checks.passed[*] in {"1308749e-fcfb-4ebc-b051-fe022b632644"})
    enabled:
      description:
        - Whether the policy is on.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    expiration:
      description:
        - Defines the expiration time stamp and default duration of a DNS policy. Takes precedence over the
          policy's V(schedule) configuration, if any. This does not apply to HTTP or network policies.
          Settable only for V(dns) rules.
      returned: when Cloudflare returns it
      type: dict
      contains:
        duration:
          description:
            - Defines the default duration a policy active in minutes. Must set in order to use the
              V(reset_expiration) endpoint on this rule.
          returned: when Cloudflare returns it
          type: int
        expired:
          description:
            - Indicates whether the policy is expired.
          returned: when Cloudflare returns it
          type: bool
        expires_at:
          description:
            - Show the timestamp when the policy expires and stops applying. The value must follow RFC 3339
              and include a UTC offset. The system accepts non-zero offsets but converts them to the
              equivalent UTC+00:00 value and returns timestamps with a trailing Z. Expiration policies ignore
              client timezones and expire globally at the specified expires_at time.
          returned: when Cloudflare returns it
          type: str
    filters:
      description:
        - The kind of policy. Use one of V(dns), V(http), V(l4), V(egress) or V(dns_resolver).
      returned: when Cloudflare returns it
      type: list
      elements: str
    id:
      description:
        - Identify the API resource with a UUID.
      returned: when Cloudflare returns it
      type: str
      sample: f174e90a-fafe-4643-bbbc-4a0ed4fc8415
    identity:
      description:
        - The expression for the person, such as "any(identity.groups.name[*] in {"Finance"})".
      returned: when Cloudflare returns it
      type: str
      sample: any(identity.groups.name[*] in {"finance"})
    name:
      description:
        - The name of the policy.
      returned: when Cloudflare returns it
      type: str
      sample: block bad websites
    precedence:
      description:
        - The place of the policy in the order. Lower numbers are checked first.
      returned: when Cloudflare returns it
      type: int
    read_only:
      description:
        - Indicate that this rule is shared via the Orgs API and read only.
      returned: when Cloudflare returns it
      type: bool
    rule_settings:
      description:
        - More settings for some of the actions.
      returned: when Cloudflare returns it
      type: dict
      contains:
        add_headers:
          description:
            - Add custom headers to allowed requests as key-value pairs. Use header names as keys that map to
              arrays of header values. Settable only for V(http) rules with the action set to V(allow).
          returned: when Cloudflare returns it
          type: dict
        allow_child_bypass:
          description:
            - Set to enable MSP children to bypass this rule. Only parent MSP accounts can set this. this
              rule. Settable for all types of rules.
          returned: when Cloudflare returns it
          type: bool
        biso_admin_controls:
          description:
            - Configure browser isolation behavior. Settable only for V(http) rules with the action set to
              V(isolate).
          returned: when Cloudflare returns it
          type: dict
          contains:
            copy:
              description:
                - Configure copy behavior. If set to remote_only, users cannot copy isolated content from the
                  remote browser to the local clipboard. If this field is absent, copying remains enabled.
                  Applies only when version == "v2".
              returned: when Cloudflare returns it
              type: str
            dcp:
              description:
                - Set to false to enable copy-pasting. Only applies when V(version == "v1").
              returned: when Cloudflare returns it
              type: bool
            dd:
              description:
                - Set to false to enable downloading. Only applies when V(version == "v1").
              returned: when Cloudflare returns it
              type: bool
            dk:
              description:
                - Set to false to enable keyboard usage. Only applies when V(version == "v1").
              returned: when Cloudflare returns it
              type: bool
            download:
              description:
                - Configure download behavior. When set to remote_only, users can view downloads but cannot
                  save them. If this field is absent, downloading remains enabled. Applies only when version
                  == "v2".
              returned: when Cloudflare returns it
              type: str
            dp:
              description:
                - Set to false to enable printing. Only applies when V(version == "v1").
              returned: when Cloudflare returns it
              type: bool
            du:
              description:
                - Set to false to enable uploading. Only applies when V(version == "v1").
              returned: when Cloudflare returns it
              type: bool
            keyboard:
              description:
                - Configure keyboard usage behavior. When set to enable_read_only_actions, only approved
                  browser commands (find, copy, print, zoom, and select-all) may execute; other keyboard input
                  is blocked from reaching the page. Copy and print remain subject to their independent
                  controls. If this field is absent, keyboard usage remains enabled. Applies only when version
                  == "v2". The enable_read_only_actions value requires an explicit version of "v2".
              returned: when Cloudflare returns it
              type: str
            paste:
              description:
                - Configure paste behavior. If set to remote_only, users cannot paste content from the local
                  clipboard into isolated pages. If this field is absent, pasting remains enabled. Applies
                  only when version == "v2".
              returned: when Cloudflare returns it
              type: str
            printing:
              description:
                - Configure print behavior. Default, Printing is enabled. Applies only when version == "v2".
              returned: when Cloudflare returns it
              type: str
            upload:
              description:
                - Configure upload behavior. If this field is absent, uploading remains enabled. Applies only
                  when version == "v2".
              returned: when Cloudflare returns it
              type: str
            version:
              description:
                - Indicate which version of the browser isolation controls should apply.
              returned: when Cloudflare returns it
              type: str
            wm_id:
              description:
                - Specify the watermark ID (UUID) to apply to the isolated browser session. When present,
                  enables watermark rendering in the isolated browser.
              returned: when Cloudflare returns it
              type: str
        block_page:
          description:
            - Configure custom block page settings. If missing or null, use the account settings. Settable
              only for V(http) rules with the action set to V(block).
          returned: when Cloudflare returns it
          type: dict
          contains:
            include_context:
              description:
                - Specify whether to pass the context information as query parameters.
              returned: when Cloudflare returns it
              type: bool
            target_uri:
              description:
                - Specify the URI to which the user is redirected.
              returned: when Cloudflare returns it
              type: str
        block_page_enabled:
          description:
            - Enable the custom block page. Settable only for V(dns) rules with action V(block).
          returned: when Cloudflare returns it
          type: bool
        block_reason:
          description:
            - Explain why the rule blocks the request. The custom block page shows this text (if enabled).
              Settable only for V(dns), V(l4), and V(http) rules when the action set to V(block).
          returned: when Cloudflare returns it
          type: str
        bypass_parent_rule:
          description:
            - Set to enable MSP accounts to bypass their parent's rules. Only MSP child accounts can set this.
              Settable for all types of rules.
          returned: when Cloudflare returns it
          type: bool
        check_session:
          description:
            - Configure session check behavior. Settable only for V(l4) and V(http) rules with the action set
              to V(allow).
          returned: when Cloudflare returns it
          type: dict
          contains:
            duration:
              description:
                - Sets the required session freshness threshold. The API returns a normalized version of this
                  value.
              returned: when Cloudflare returns it
              type: str
            enforce:
              description:
                - Enable session enforcement.
              returned: when Cloudflare returns it
              type: bool
        delete_headers:
          description:
            - Remove headers from allowed requests by name. A maximum of 20 header operations (add + set +
              delete) is allowed per policy. Each header name may not exceed 256 bytes. Settable only for
              V(http) rules with the action set to V(allow).
          returned: when Cloudflare returns it
          type: list
          elements: str
        dns_resolvers:
          description:
            - Configure custom resolvers to route queries that match the resolver policy. Unused with
              'resolve_dns_through_cloudflare' or 'resolve_dns_internally' settings. DNS queries get routed to
              the address closest to their origin. Only valid when a rule's action set to 'resolve'. Settable
              only for V(dns_resolver) rules.
          returned: when Cloudflare returns it
          type: dict
          contains:
            ipv4:
              description:
                - The IPv4.
              returned: when Cloudflare returns it
              type: list
              elements: dict
              contains:
                ip:
                  description:
                    - Specify the IPv4 address of the upstream resolver.
                  returned: when Cloudflare returns it
                  type: str
                port:
                  description:
                    - Specify a port number to use for the upstream resolver. Defaults to 53 if unspecified.
                  returned: when Cloudflare returns it
                  type: int
                route_through_private_network:
                  description:
                    - Indicate whether to connect to this resolver over a private network. Must set when
                      vnet_id set.
                  returned: when Cloudflare returns it
                  type: bool
                vnet_id:
                  description:
                    - Specify an optional virtual network for this resolver. Uses default virtual network id
                      if omitted.
                  returned: when Cloudflare returns it
                  type: str
            ipv6:
              description:
                - The IPv6.
              returned: when Cloudflare returns it
              type: list
              elements: dict
              contains:
                ip:
                  description:
                    - Specify the IPv6 address of the upstream resolver.
                  returned: when Cloudflare returns it
                  type: str
                port:
                  description:
                    - Specify a port number to use for the upstream resolver. Defaults to 53 if unspecified.
                  returned: when Cloudflare returns it
                  type: int
                route_through_private_network:
                  description:
                    - Indicate whether to connect to this resolver over a private network. Must set when
                      vnet_id set.
                  returned: when Cloudflare returns it
                  type: bool
                vnet_id:
                  description:
                    - Specify an optional virtual network for this resolver. Uses default virtual network id
                      if omitted.
                  returned: when Cloudflare returns it
                  type: str
        egress:
          description:
            - Configure how Gateway Proxy traffic egresses. You can enable this setting for rules with Egress
              actions and filters, or omit it to indicate local egress via WARP IPs. Settable only for
              V(egress) rules.
          returned: when Cloudflare returns it
          type: dict
          contains:
            ipv4:
              description:
                - Specify the IPv4 address to use for egress.
              returned: when Cloudflare returns it
              type: str
            ipv4_fallback:
              description:
                - Specify the fallback IPv4 address to use for egress when the primary IPv4 fails. Set
                  '0.0.0.0' to indicate local egress via WARP IPs.
              returned: when Cloudflare returns it
              type: str
            ipv6:
              description:
                - Specify the IPv6 range to use for egress.
              returned: when Cloudflare returns it
              type: str
        forensic_copy:
          description:
            - Configure whether a copy of the HTTP request will be sent to storage when the rule matches.
          returned: when Cloudflare returns it
          type: dict
          contains:
            enabled:
              description:
                - Enable sending the copy to storage.
              returned: when Cloudflare returns it
              type: bool
        forward:
          description:
            - Forward matching HTTP requests to a Worker. Required for V(http) rules with the action set to
              V(forward).
          returned: when Cloudflare returns it
          type: dict
          contains:
            worker_id:
              description:
                - Specify the public Worker ID of the target Worker.
              returned: when Cloudflare returns it
              type: str
        ignore_cname_category_matches:
          description:
            - Ignore category matches at CNAME domains in a response. When off, evaluate categories in this
              rule against all CNAME domain categories in the response. Settable only for V(dns) and
              V(dns_resolver) rules.
          returned: when Cloudflare returns it
          type: bool
        insecure_disable_dnssec_validation:
          description:
            - Specify whether to disable DNSSEC validation (for Allow actions) [INSECURE]. Settable only for
              V(dns) rules.
          returned: when Cloudflare returns it
          type: bool
        ip_categories:
          description:
            - Enable IPs in DNS resolver category blocks. The system blocks only domain name categories unless
              you enable this setting. Settable only for V(dns) and V(dns_resolver) rules.
          returned: when Cloudflare returns it
          type: bool
        ip_indicator_feeds:
          description:
            - Indicates whether to include IPs in DNS resolver indicator feed blocks. Default, indicator feeds
              block only domain names. Settable only for V(dns) and V(dns_resolver) rules.
          returned: when Cloudflare returns it
          type: bool
        l4override:
          description:
            - Send matching traffic to the supplied destination IP address and port. Settable only for V(l4)
              rules with the action set to V(l4_override).
          returned: when Cloudflare returns it
          type: dict
          contains:
            ip:
              description:
                - Defines the IPv4 or IPv6 address.
              returned: when Cloudflare returns it
              type: str
            port:
              description:
                - Defines a port number to use for TCP/UDP overrides.
              returned: when Cloudflare returns it
              type: int
        notification_settings:
          description:
            - Configure a notification to display on the user's device when this rule matched. Settable for
              all types of rules with the action set to V(block).
          returned: when Cloudflare returns it
          type: dict
          contains:
            enabled:
              description:
                - Enable notification.
              returned: when Cloudflare returns it
              type: bool
            include_context:
              description:
                - Indicates whether to pass the context information as query parameters.
              returned: when Cloudflare returns it
              type: bool
            msg:
              description:
                - Customize the message shown in the notification.
              returned: when Cloudflare returns it
              type: str
            support_url:
              description:
                - Defines an optional URL to direct users to additional information. If unset, the
                  notification opens a block page.
              returned: when Cloudflare returns it
              type: str
        override_host:
          description:
            - Defines a hostname for override, for the matching DNS queries. Settable only for V(dns) rules
              with the action set to V(override).
          returned: when Cloudflare returns it
          type: str
        override_ips:
          description:
            - Defines a an IP or set of IPs for overriding matched DNS queries. Settable only for V(dns) rules
              with the action set to V(override).
          returned: when Cloudflare returns it
          type: list
          elements: str
        payload_log:
          description:
            - Configure DLP payload logging. Settable only for V(http) rules.
          returned: when Cloudflare returns it
          type: dict
          contains:
            enabled:
              description:
                - Enable DLP payload logging for this rule.
              returned: when Cloudflare returns it
              type: bool
        quarantine:
          description:
            - Configure settings that apply to quarantine rules. Settable only for V(http) rules.
          returned: when Cloudflare returns it
          type: dict
          contains:
            file_types:
              description:
                - Specify the types of files to sandbox.
              returned: when Cloudflare returns it
              type: list
              elements: str
        redirect:
          description:
            - Apply settings to redirect rules. Settable only for V(http) rules with the action set to
              V(redirect).
          returned: when Cloudflare returns it
          type: dict
          contains:
            include_context:
              description:
                - Specify whether to pass the context information as query parameters.
              returned: when Cloudflare returns it
              type: bool
            preserve_path_and_query:
              description:
                - Specify whether to append the path and query parameters from the original request to
                  target_uri.
              returned: when Cloudflare returns it
              type: bool
            target_uri:
              description:
                - Specify the URI to which the user is redirected.
              returned: when Cloudflare returns it
              type: str
        resolve_dns_internally:
          description:
            - Configure to forward the query to the internal DNS service, passing the specified 'view_id' as
              input. Not used when 'dns_resolvers' is specified or 'resolve_dns_through_cloudflare' is set.
              Only valid when a rule's action set to 'resolve'. Settable only for V(dns_resolver) rules.
          returned: when Cloudflare returns it
          type: dict
          contains:
            fallback:
              description:
                - Specify the fallback behavior to apply when the internal DNS response code differs from
                  'NOERROR' or when the response data contains only CNAME records for 'A' or 'AAAA' queries.
              returned: when Cloudflare returns it
              type: str
            view_id:
              description:
                - Specify the internal DNS view identifier to pass to the internal DNS service.
              returned: when Cloudflare returns it
              type: str
        resolve_dns_through_cloudflare:
          description:
            - Enable to send queries that match the policy to Cloudflare's default 1.1.1.1 DNS resolver.
              Cannot set when 'dns_resolvers' specified or 'resolve_dns_internally' is set. Only valid when a
              rule's action set to 'resolve'. Settable only for V(dns_resolver) rules.
          returned: when Cloudflare returns it
          type: bool
        set_headers:
          description:
            - Replace existing headers on allowed requests with the specified key-value pairs. If a header
              does not exist, it is added. Header values may contain V(@{selector.name}) variable references
              that are interpolated at the edge. Use V(@@{) to escape a literal V(@{). A maximum of 20 header
              operations (add + set + delete) is allowed per policy. Each header name may not exceed 256 bytes
              and each header value may not exceed 4 KB. Settable only for V(http) rules with the action set
              to V(allow).
          returned: when Cloudflare returns it
          type: dict
        untrusted_cert:
          description:
            - Configure behavior when an upstream certificate is invalid or an SSL error occurs. Settable only
              for V(http) rules with the action set to V(allow).
          returned: when Cloudflare returns it
          type: dict
          contains:
            action:
              description:
                - Defines the action performed when an untrusted certificate seen. The default action an error
                  with HTTP code 526.
              returned: when Cloudflare returns it
              type: str
    schedule:
      description:
        - Defines the schedule for activating DNS policies. Settable only for V(dns) and V(dns_resolver)
          rules.
      returned: when Cloudflare returns it
      type: dict
      contains:
        fri:
          description:
            - Specify the time intervals when the rule is active on Fridays, in the increasing order from
              00:00-24:00. If this parameter omitted, the rule is deactivated on Fridays.
          returned: when Cloudflare returns it
          type: str
        mon:
          description:
            - Specify the time intervals when the rule is active on Mondays, in the increasing order from
              00:00-24:00(capped at maximum of 6 time splits). If this parameter omitted, the rule is
              deactivated on Mondays.
          returned: when Cloudflare returns it
          type: str
        sat:
          description:
            - Specify the time intervals when the rule is active on Saturdays, in the increasing order from
              00:00-24:00. If this parameter omitted, the rule is deactivated on Saturdays.
          returned: when Cloudflare returns it
          type: str
        sun:
          description:
            - Specify the time intervals when the rule is active on Sundays, in the increasing order from
              00:00-24:00. If this parameter omitted, the rule is deactivated on Sundays.
          returned: when Cloudflare returns it
          type: str
        thu:
          description:
            - Specify the time intervals when the rule is active on Thursdays, in the increasing order from
              00:00-24:00. If this parameter omitted, the rule is deactivated on Thursdays.
          returned: when Cloudflare returns it
          type: str
        time_zone:
          description:
            - Specify the time zone for rule evaluation. When a L(valid time zone city name,
              https://en.wikipedia.org/wiki/List_of_tz_database_time_zones#List) is provided, Gateway always
              uses the current time for that time zone. When this parameter is omitted, Gateway uses the time
              zone determined from the user's IP address. Colo time zone is used when the user's IP address
              does not resolve to a location.
          returned: when Cloudflare returns it
          type: str
        tue:
          description:
            - Specify the time intervals when the rule is active on Tuesdays, in the increasing order from
              00:00-24:00. If this parameter omitted, the rule is deactivated on Tuesdays.
          returned: when Cloudflare returns it
          type: str
        wed:
          description:
            - Specify the time intervals when the rule is active on Wednesdays, in the increasing order from
              00:00-24:00. If this parameter omitted, the rule is deactivated on Wednesdays.
          returned: when Cloudflare returns it
          type: str
    sharable:
      description:
        - Indicate that this rule is sharable via the Orgs API.
      returned: when Cloudflare returns it
      type: bool
    source_account:
      description:
        - Provide the account tag of the account that created the rule.
      returned: when Cloudflare returns it
      type: str
    traffic:
      description:
        - The expression for the traffic, such as "any(dns.content_category[*] in {68 178})".
      returned: when Cloudflare returns it
      type: str
      sample: http.request.uri matches ".*a/partial/uri.*" and http.request.host in
        $01302951-49f9-47c9-a400-0297e60b6a10
    updated_at:
      description:
        - The updated at.
      returned: when Cloudflare returns it
      type: str
      sample: '2014-01-01T05:20:00.12345Z'
    version:
      description:
        - Indicate the version number of the rule(read-only).
      returned: when Cloudflare returns it
      type: int
      sample: 1
    warning_status:
      description:
        - Indicate a warning for a misconfigured rule, if any.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "zero_trust_gateway_policy",
    "fields": {
        "action": {"nocase": True},
        "description": {},
        "device_posture": {},
        "enabled": {},
        "expiration": {"fields": {"duration": {}, "expires_at": {}}},
        "filters": {"unordered": True, "nocase": True},
        "identity": {},
        "name": {},
        "precedence": {},
        "rule_settings": {
            "fields": {
                "add_headers": {"map": True},
                "allow_child_bypass": {},
                "biso_admin_controls": {
                    "fields": {
                        "copy": {"nocase": True},
                        "dcp": {},
                        "dd": {},
                        "dk": {},
                        "download": {"nocase": True},
                        "dp": {},
                        "du": {},
                        "keyboard": {"nocase": True},
                        "paste": {"nocase": True},
                        "printing": {"nocase": True},
                        "upload": {"nocase": True},
                        "version": {"nocase": True},
                        "wm_id": {},
                    }
                },
                "block_page": {"fields": {"include_context": {}, "target_uri": {}}},
                "block_page_enabled": {},
                "block_reason": {},
                "bypass_parent_rule": {},
                "check_session": {"fields": {"duration": {"duration": True}, "enforce": {}}},
                "delete_headers": {},
                "dns_resolvers": {
                    "fields": {
                        "ipv4": {
                            "fields": {
                                "ip": {},
                                "port": {},
                                "route_through_private_network": {},
                                "vnet_id": {"ref": "virtual_network"},
                            }
                        },
                        "ipv6": {
                            "fields": {
                                "ip": {},
                                "port": {},
                                "route_through_private_network": {},
                                "vnet_id": {"ref": "virtual_network"},
                            }
                        },
                    }
                },
                "egress": {"fields": {"ipv4": {}, "ipv4_fallback": {}, "ipv6": {}}},
                "forensic_copy": {"fields": {"enabled": {}}},
                "forward": {"fields": {"worker_id": {}}},
                "ignore_cname_category_matches": {},
                "insecure_disable_dnssec_validation": {},
                "ip_categories": {},
                "ip_indicator_feeds": {},
                "l4override": {"fields": {"ip": {}, "port": {}}},
                "notification_settings": {
                    "fields": {"enabled": {}, "include_context": {}, "msg": {}, "support_url": {}}
                },
                "override_host": {},
                "override_ips": {},
                "payload_log": {"fields": {"enabled": {}}},
                "quarantine": {"fields": {"file_types": {"unordered": True, "nocase": True}}},
                "redirect": {"fields": {"include_context": {}, "preserve_path_and_query": {}, "target_uri": {}}},
                "resolve_dns_internally": {"fields": {"fallback": {"nocase": True}, "view_id": {"ref": "dns_view"}}},
                "resolve_dns_through_cloudflare": {},
                "set_headers": {"map": True},
                "untrusted_cert": {"fields": {"action": {"nocase": True}}},
            }
        },
        "schedule": {
            "fields": {"fri": {}, "mon": {}, "sat": {}, "sun": {}, "thu": {}, "time_zone": {}, "tue": {}, "wed": {}}
        },
        "traffic": {},
    },
    "create": ["POST", "/accounts/{account_id}/gateway/rules"],
    "read": ["GET", "/accounts/{account_id}/gateway/rules/{id}"],
    "update": ["PUT", "/accounts/{account_id}/gateway/rules/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/gateway/rules/{id}"],
    "list": "/accounts/{account_id}/gateway/rules",
    "match": ["name"],
    "required": ["action", "name"],
    "defaults": {"enabled": False},
    "dead": {"deleted_at": ["*"]},
    "targets": {
        "dns_view": {
            "label": "internal DNS view",
            "list": "/accounts/{account_id}/dns_settings/views",
            "name": "name",
            "id": "id",
        },
        "virtual_network": {
            "label": "virtual network",
            "list": "/accounts/{account_id}/teamnet/virtual_networks",
            "name": "name",
            "id": "id",
            "list_query": {"is_deleted": False},
            "dead": {"deleted_at": ["*"]},
        },
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "action": dict(
        type="str",
        choices=[
            "on",
            "off",
            "allow",
            "block",
            "scan",
            "noscan",
            "safesearch",
            "ytrestricted",
            "isolate",
            "noisolate",
            "override",
            "l4_override",
            "egress",
            "resolve",
            "quarantine",
            "redirect",
            "forward",
        ],
    ),
    "description": dict(type="str"),
    "device_posture": dict(type="str"),
    "enabled": dict(type="bool"),
    "expiration": dict(
        type="dict",
        options={
            "duration": dict(type="int"),
            "expires_at": dict(type="str", required=True),
        },
    ),
    "filters": dict(type="list", elements="str", choices=["http", "dns", "l4", "egress", "dns_resolver"]),
    "identity": dict(type="str"),
    "name": dict(type="str"),
    "precedence": dict(type="int"),
    "rule_settings": dict(
        type="dict",
        options={
            "add_headers": dict(type="dict"),
            "allow_child_bypass": dict(type="bool"),
            "biso_admin_controls": dict(
                type="dict",
                options={
                    "copy": dict(type="str", choices=["enabled", "disabled", "remote_only"]),
                    "dcp": dict(type="bool"),
                    "dd": dict(type="bool"),
                    "dk": dict(type="bool"),
                    "download": dict(type="str", choices=["enabled", "disabled", "remote_only"]),
                    "dp": dict(type="bool"),
                    "du": dict(type="bool"),
                    "keyboard": dict(type="str", choices=["enabled", "disabled", "enable_read_only_actions"]),
                    "paste": dict(type="str", choices=["enabled", "disabled", "remote_only"]),
                    "printing": dict(type="str", choices=["enabled", "disabled"]),
                    "upload": dict(type="str", choices=["enabled", "disabled"]),
                    "version": dict(type="str", choices=["v1", "v2"]),
                    "wm_id": dict(type="str"),
                },
            ),
            "block_page": dict(
                type="dict",
                options={
                    "include_context": dict(type="bool"),
                    "target_uri": dict(type="str", required=True),
                },
            ),
            "block_page_enabled": dict(type="bool"),
            "block_reason": dict(type="str"),
            "bypass_parent_rule": dict(type="bool"),
            "check_session": dict(
                type="dict",
                options={
                    "duration": dict(type="str"),
                    "enforce": dict(type="bool"),
                },
            ),
            "delete_headers": dict(type="list", elements="str"),
            "dns_resolvers": dict(
                type="dict",
                options={
                    "ipv4": dict(
                        type="list",
                        elements="dict",
                        options={
                            "ip": dict(type="str", required=True),
                            "port": dict(type="int"),
                            "route_through_private_network": dict(type="bool"),
                            "vnet_id": dict(type="str"),
                        },
                    ),
                    "ipv6": dict(
                        type="list",
                        elements="dict",
                        options={
                            "ip": dict(type="str", required=True),
                            "port": dict(type="int"),
                            "route_through_private_network": dict(type="bool"),
                            "vnet_id": dict(type="str"),
                        },
                    ),
                },
            ),
            "egress": dict(
                type="dict",
                options={
                    "ipv4": dict(type="str"),
                    "ipv4_fallback": dict(type="str"),
                    "ipv6": dict(type="str"),
                },
            ),
            "forensic_copy": dict(
                type="dict",
                options={
                    "enabled": dict(type="bool"),
                },
            ),
            "forward": dict(
                type="dict",
                options={
                    "worker_id": dict(type="str", required=True),
                },
            ),
            "ignore_cname_category_matches": dict(type="bool"),
            "insecure_disable_dnssec_validation": dict(type="bool"),
            "ip_categories": dict(type="bool"),
            "ip_indicator_feeds": dict(type="bool"),
            "l4override": dict(
                type="dict",
                options={
                    "ip": dict(type="str"),
                    "port": dict(type="int"),
                },
            ),
            "notification_settings": dict(
                type="dict",
                options={
                    "enabled": dict(type="bool"),
                    "include_context": dict(type="bool"),
                    "msg": dict(type="str"),
                    "support_url": dict(type="str"),
                },
            ),
            "override_host": dict(type="str"),
            "override_ips": dict(type="list", elements="str"),
            "payload_log": dict(
                type="dict",
                options={
                    "enabled": dict(type="bool"),
                },
            ),
            "quarantine": dict(
                type="dict",
                options={
                    "file_types": dict(
                        type="list",
                        elements="str",
                        choices=[
                            "exe",
                            "pdf",
                            "doc",
                            "docm",
                            "docx",
                            "rtf",
                            "ppt",
                            "pptx",
                            "xls",
                            "xlsm",
                            "xlsx",
                            "zip",
                            "rar",
                        ],
                    ),
                },
            ),
            "redirect": dict(
                type="dict",
                options={
                    "include_context": dict(type="bool"),
                    "preserve_path_and_query": dict(type="bool"),
                    "target_uri": dict(type="str", required=True),
                },
            ),
            "resolve_dns_internally": dict(
                type="dict",
                options={
                    "fallback": dict(type="str", choices=["none", "public_dns"]),
                    "view_id": dict(type="str"),
                },
            ),
            "resolve_dns_through_cloudflare": dict(type="bool"),
            "set_headers": dict(type="dict"),
            "untrusted_cert": dict(
                type="dict",
                options={
                    "action": dict(type="str", choices=["pass_through", "block", "error"]),
                },
            ),
        },
    ),
    "schedule": dict(
        type="dict",
        options={
            "fri": dict(type="str"),
            "mon": dict(type="str"),
            "sat": dict(type="str"),
            "sun": dict(type="str"),
            "thu": dict(type="str"),
            "time_zone": dict(type="str"),
            "tue": dict(type="str"),
            "wed": dict(type="str"),
        },
    ),
    "traffic": dict(type="str"),
    "match_on": dict(
        type="list",
        elements="str",
        choices=["action", "device_posture", "identity", "name", "precedence", "traffic"],
        default=["name"],
    ),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
