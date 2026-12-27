#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: notification_policy
short_description: Manage Cloudflare notification policies
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Sends an alert by email, PagerDuty or webhook when something happens in your account.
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
      - The ID of an existing notification policy.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  alert_interval:
    description:
      - Optional specification of how often to re-alert from the same incident, not support on all alert
        types.
    type: str
  alert_type:
    description:
      - The event to be told about. Each type accepts different O(filters).
      - Required when the object doesn't exist yet.
    type: str
    choices:
      - abuse_report_alert
      - access_custom_certificate_expiration_type
      - advanced_ddos_attack_l4_alert
      - advanced_ddos_attack_l7_alert
      - advanced_http_alert_error
      - attack_lifecycle
      - bgp_advertisement_change
      - bgp_hijack_notification
      - billing_budget_alert
      - billing_usage_alert
      - block_notification_block_removed
      - block_notification_new_block
      - block_notification_review_rejected
      - bot_traffic_basic_alert
      - brand_protection_alert
      - brand_protection_digest
      - casb_weekly_digest
      - clickhouse_alert_fw_anomaly
      - clickhouse_alert_fw_ent_anomaly
      - closed_port_scan_alert
      - cloudforce_one_request_notification
      - cmd_managed_defense_notification
      - cni_maintenance_notification
      - containers_security_alert
      - custom_analytics
      - custom_bot_detection_alert
      - custom_ssl_certificate_event_type
      - dedicated_ssl_certificate_event_type
      - device_connectivity_anomaly_alert
      - dex_device_connectivity_alert
      - dex_synthetic_test_availability_alert
      - dex_synthetic_test_latency_alert
      - dos_attack_l4
      - dos_attack_l7
      - executive_communications
      - expiring_service_token_alert
      - failing_logpush_job_disabled_alert
      - fbm_auto_advertisement
      - fbm_dosd_attack
      - fbm_volumetric_attack
      - health_check_status_notification
      - hostname_aop_custom_certificate_expiration_type
      - http_alert_edge_error
      - http_alert_origin_error
      - image_notification
      - image_resizing_notification
      - incident_alert
      - leaked_service_token_alert
      - load_balancing_health_alert
      - load_balancing_pool_enablement_alert
      - log_explorer_ingest_rate_limit
      - log_explorer_scheduled_query_results_alert
      - logo_match_alert
      - magic_endpoint_healthcheck_alert
      - magic_tunnel_health_check_event
      - magic_wan_tunnel_health
      - maintenance_event_notification
      - mtls_certificate_store_certificate_expiration_type
      - open_port_scan_alert
      - pages_event_alert
      - radar_notification
      - real_origin_monitoring
      - scriptmonitor_alert_new_code_change_detections
      - scriptmonitor_alert_new_hosts
      - scriptmonitor_alert_new_malicious_hosts
      - scriptmonitor_alert_new_malicious_scripts
      - scriptmonitor_alert_new_malicious_url
      - scriptmonitor_alert_new_max_length_resource_url
      - scriptmonitor_alert_new_resources
      - secondary_dns_all_primaries_failing
      - secondary_dns_primaries_failing
      - secondary_dns_warning
      - secondary_dns_zone_successfully_updated
      - secondary_dns_zone_validation_warning
      - security_insights_alert
      - sentinel_alert
      - stakeout_credential_leak_alert
      - stakeout_saved_query_daily_digest_alert
      - stakeout_saved_query_immediate_alert
      - stream_live_notifications
      - synthetic_test_latency_alert
      - synthetic_test_low_availability_alert
      - traffic_anomalies_alert
      - tunnel_health_event
      - tunnel_update_event
      - universal_ssl_event_type
      - web_analytics_metrics_update
      - workers_for_platforms_security_alert
      - workers_observability_alert
      - workers_observability_real_time_issue
      - zone_aop_custom_certificate_expiration_type
  description:
    description:
      - Optional description for the Notification policy.
    type: str
  enabled:
    description:
      - Whether the policy sends alerts.
      - Cloudflare uses V(true) if you never set it.
    type: bool
  filters:
    description:
      - Limits which events send an alert. The filters you can use depend on O(alert_type).
    type: dict
    suboptions:
      actions:
        description:
          - Usage depends on specific alert type.
        type: list
        elements: str
      affected_asns:
        description:
          - Used for configuring radar_notification.
        type: list
        elements: str
      affected_components:
        description:
          - Used for configuring incident_alert.
        type: list
        elements: str
      affected_locations:
        description:
          - Used for configuring radar_notification.
        type: list
        elements: str
      airport_code:
        description:
          - Used for configuring maintenance_event_notification.
        type: list
        elements: str
      alert_trigger_preferences:
        description:
          - Usage depends on specific alert type.
        type: list
        elements: str
      alert_trigger_preferences_long_window:
        description:
          - Usage depends on specific alert type. Takes at most one value, a duration such as V(4h).
            custom_analytics requires it when alert_trigger_preferences is slo, zscore_spike, zscore_drop or
            zscore_spike_and_drop. There it must be at most 24h, and for the z-score types at least six times
            alert_trigger_preferences_short_window.
        type: list
        elements: str
      alert_trigger_preferences_minimum_threshold:
        description:
          - Usage depends on specific alert type. Takes at most one value, a number as a string.
        type: list
        elements: str
      alert_trigger_preferences_operator:
        description:
          - Used for configuring custom_analytics, which requires it. Takes exactly one value, the operator
            that compares the result with alert_trigger_preferences_value. It must be V(<) unless
            alert_trigger_preferences is threshold.
        type: list
        elements: str
        choices:
          - <
          - '>'
          - <=
          - '>='
          - ==
          - '!='
      alert_trigger_preferences_short_window:
        description:
          - Usage depends on specific alert type. Takes at most one value, a duration such as V(5m).
            custom_analytics requires it, and it must be at least 1m there. queues_lag_alert requires it, at
            least 5m.
        type: list
        elements: str
      alert_trigger_preferences_value:
        description:
          - Usage depends on specific alert type.
        type: list
        elements: str
      check_id:
        description:
          - Used for configuring magic_endpoint_healthcheck_alert. Takes one or more health check IDs, each a
            UUID. That alert type requires check_id together with alert_trigger_preferences set to slo, a
            numeric alert_trigger_preferences_value, and selectors set to failures.
        type: list
        elements: str
      enabled:
        description:
          - Used for configuring load_balancing_pool_enablement_alert.
        type: list
        elements: str
      environment:
        description:
          - Used for configuring pages_event_alert.
        type: list
        elements: str
      event:
        description:
          - Used for configuring pages_event_alert.
        type: list
        elements: str
      event_source:
        description:
          - Used for configuring load_balancing_health_alert.
        type: list
        elements: str
      event_type:
        description:
          - Usage depends on specific alert type.
        type: list
        elements: str
      execution_interval:
        description:
          - Used for configuring custom_analytics when source is sql_api. Other sources reject it. Takes at
            most one value, how often the query runs, as a duration in whole seconds such as V(5m). It can't
            be shorter than the minimum for the query, which is 1m, or 10m for Log Explorer datasets. If it's
            omitted, the API sets it to that minimum. Removing it from the configuration while nothing else
            changes keeps the stored value.
        type: list
        elements: str
      group_by:
        description:
          - Usage depends on specific alert type.
        type: list
        elements: str
      health_check_id:
        description:
          - Used for configuring health_check_status_notification.
        type: list
        elements: str
      incident_impact:
        description:
          - Used for configuring incident_alert.
        type: list
        elements: str
        choices:
          - INCIDENT_IMPACT_NONE
          - INCIDENT_IMPACT_MINOR
          - INCIDENT_IMPACT_MAJOR
          - INCIDENT_IMPACT_CRITICAL
      input_id:
        description:
          - Used for configuring stream_live_notifications.
        type: list
        elements: str
      insight_class:
        description:
          - Used for configuring security_insights_alert.
        type: list
        elements: str
      limit:
        description:
          - Used for configuring billing_usage_alert.
        type: list
        elements: str
      logo_tag:
        description:
          - Used for configuring logo_match_alert.
        type: list
        elements: str
      megabits_per_second:
        description:
          - Used for configuring advanced_ddos_attack_l4_alert.
        type: list
        elements: str
      new_health:
        description:
          - Used for configuring load_balancing_health_alert.
        type: list
        elements: str
      new_status:
        description:
          - Used for configuring tunnel_health_event.
        type: list
        elements: str
      packets_per_second:
        description:
          - Used for configuring advanced_ddos_attack_l4_alert.
        type: list
        elements: str
      pool_id:
        description:
          - Usage depends on specific alert type.
          - You can use a name in place of an ID.
        type: list
        elements: str
      pop_names:
        description:
          - Usage depends on specific alert type.
        type: list
        elements: str
      product:
        description:
          - Used for configuring billing_usage_alert.
        type: list
        elements: str
      project_id:
        description:
          - Used for configuring pages_event_alert.
        type: list
        elements: str
      protocol:
        description:
          - Used for configuring advanced_ddos_attack_l4_alert.
        type: list
        elements: str
      query_id:
        description:
          - Used for configuring stakeout_saved_query_daily_digest_alert and
            stakeout_saved_query_immediate_alert, which require it. Takes exactly one value, the saved query
            ID.
        type: list
        elements: str
      query_tag:
        description:
          - Usage depends on specific alert type.
        type: list
        elements: str
      requests_per_second:
        description:
          - Used for configuring advanced_ddos_attack_l7_alert.
        type: list
        elements: str
      selectors:
        description:
          - Usage depends on specific alert type.
        type: list
        elements: str
      services:
        description:
          - Used for configuring clickhouse_alert_fw_ent_anomaly.
        type: list
        elements: str
      slo:
        description:
          - Usage depends on specific alert type.
        type: list
        elements: str
      source:
        description:
          - Used for configuring custom_analytics, which requires it. Takes exactly one value, the dataset the
            alert queries.
        type: list
        elements: str
        choices:
          - workers_analytics_engine
          - sql_api
      status:
        description:
          - Used for configuring health_check_status_notification.
        type: list
        elements: str
      target_hostname:
        description:
          - Used for configuring advanced_ddos_attack_l7_alert.
        type: list
        elements: str
      target_ip:
        description:
          - Used for configuring advanced_ddos_attack_l4_alert.
        type: list
        elements: str
      target_zone_name:
        description:
          - Used for configuring advanced_ddos_attack_l7_alert.
        type: list
        elements: str
      token_id:
        description:
          - Access service token IDs to include for expiring_service_token_alert. Omit this property to
            include all current and future service tokens.
        type: list
        elements: str
      total_spend_dollars:
        description:
          - Used for configuring billing_budget_alert. Takes exactly one value, the budget threshold in US
            dollars, as a string greater than zero.
        type: list
        elements: str
      traffic_exclusions:
        description:
          - Used for configuring traffic_anomalies_alert.
        type: list
        elements: str
        choices:
          - security_events
      tunnel_id:
        description:
          - Used for configuring tunnel_health_event.
          - You can use a name in place of an ID.
        type: list
        elements: str
      tunnel_name:
        description:
          - Usage depends on specific alert type.
        type: list
        elements: str
      type:
        description:
          - Usage depends on specific alert type.
        type: list
        elements: str
      where:
        description:
          - Usage depends on specific alert type.
        type: list
        elements: str
      zones:
        description:
          - Usage depends on specific alert type.
        type: list
        elements: str
  mechanisms:
    description:
      - Where to send the alert. Set at least one.
      - Required when the object doesn't exist yet.
    type: dict
    suboptions:
      email:
        description:
          - Email addresses to tell.
        type: list
        elements: dict
        suboptions:
          id:
            description:
              - The email address.
            type: str
      pagerduty:
        description:
          - PagerDuty services to alert.
        type: list
        elements: dict
        suboptions:
          id:
            description:
              - The ID of the PagerDuty integration.
            type: str
      webhooks:
        description:
          - Webhook destinations to call.
        type: list
        elements: dict
        suboptions:
          id:
            description:
              - The ID or name of the webhook destination.
            type: str
  name:
    description:
      - Name of the policy.
      - Required when the object doesn't exist yet.
    type: str
  match_on:
    description:
      - The options that identify an existing notification policy when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - alert_interval
      - alert_type
      - name
    default:
      - name
  state:
    description:
      - Whether the notification policy should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Notifications Write) permission.
seealso:
  - name: Cloudflare documentation for notification policies
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/notifications/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Email the network team when a tunnel changes health
  talorh.cloudflare.notification_policy:
    account_id: Example Bank
    name: Tunnel health
    alert_type: tunnel_health_event
    enabled: true
    mechanisms:
      email:
        - id: netops@example.com
    state: present
- name: Alert the on-call team about large HTTP DDoS attacks
  talorh.cloudflare.notification_policy:
    account_id: Example Bank
    name: HTTP DDoS attack
    alert_type: advanced_ddos_attack_l7_alert
    enabled: true
    mechanisms:
      webhooks:
        - id: b115d5ec15c641ee8b7692c449b5227b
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
        - The account id.
      returned: when Cloudflare returns it
      type: str
    alert_interval:
      description:
        - Optional specification of how often to re-alert from the same incident, not support on all alert
          types.
      returned: when Cloudflare returns it
      type: str
    alert_type:
      description:
        - The event to be told about. Each type accepts different V(filters).
      returned: when Cloudflare returns it
      type: str
    created:
      description:
        - The created.
      returned: when Cloudflare returns it
      type: str
    description:
      description:
        - Optional description for the Notification policy.
      returned: when Cloudflare returns it
      type: str
    enabled:
      description:
        - Whether the policy sends alerts.
      returned: when Cloudflare returns it
      type: bool
    filters:
      description:
        - Limits which events send an alert. The filters you can use depend on V(alert_type).
      returned: when Cloudflare returns it
      type: dict
      contains:
        actions:
          description:
            - Usage depends on specific alert type.
          returned: when Cloudflare returns it
          type: list
          elements: str
        affected_asns:
          description:
            - Used for configuring radar_notification.
          returned: when Cloudflare returns it
          type: list
          elements: str
        affected_components:
          description:
            - Used for configuring incident_alert.
          returned: when Cloudflare returns it
          type: list
          elements: str
        affected_locations:
          description:
            - Used for configuring radar_notification.
          returned: when Cloudflare returns it
          type: list
          elements: str
        airport_code:
          description:
            - Used for configuring maintenance_event_notification.
          returned: when Cloudflare returns it
          type: list
          elements: str
        alert_trigger_preferences:
          description:
            - Usage depends on specific alert type.
          returned: when Cloudflare returns it
          type: list
          elements: str
        alert_trigger_preferences_long_window:
          description:
            - Usage depends on specific alert type. Takes at most one value, a duration such as V(4h).
              custom_analytics requires it when alert_trigger_preferences is slo, zscore_spike, zscore_drop or
              zscore_spike_and_drop. There it must be at most 24h, and for the z-score types at least six
              times alert_trigger_preferences_short_window.
          returned: when Cloudflare returns it
          type: list
          elements: str
        alert_trigger_preferences_minimum_threshold:
          description:
            - Usage depends on specific alert type. Takes at most one value, a number as a string.
          returned: when Cloudflare returns it
          type: list
          elements: str
        alert_trigger_preferences_operator:
          description:
            - Used for configuring custom_analytics, which requires it. Takes exactly one value, the operator
              that compares the result with alert_trigger_preferences_value. It must be V(<) unless
              alert_trigger_preferences is threshold.
          returned: when Cloudflare returns it
          type: list
          elements: str
        alert_trigger_preferences_short_window:
          description:
            - Usage depends on specific alert type. Takes at most one value, a duration such as V(5m).
              custom_analytics requires it, and it must be at least 1m there. queues_lag_alert requires it, at
              least 5m.
          returned: when Cloudflare returns it
          type: list
          elements: str
        alert_trigger_preferences_value:
          description:
            - Usage depends on specific alert type.
          returned: when Cloudflare returns it
          type: list
          elements: str
        check_id:
          description:
            - Used for configuring magic_endpoint_healthcheck_alert. Takes one or more health check IDs, each
              a UUID. That alert type requires check_id together with alert_trigger_preferences set to slo, a
              numeric alert_trigger_preferences_value, and selectors set to failures.
          returned: when Cloudflare returns it
          type: list
          elements: str
        enabled:
          description:
            - Used for configuring load_balancing_pool_enablement_alert.
          returned: when Cloudflare returns it
          type: list
          elements: str
        environment:
          description:
            - Used for configuring pages_event_alert.
          returned: when Cloudflare returns it
          type: list
          elements: str
        event:
          description:
            - Used for configuring pages_event_alert.
          returned: when Cloudflare returns it
          type: list
          elements: str
        event_source:
          description:
            - Used for configuring load_balancing_health_alert.
          returned: when Cloudflare returns it
          type: list
          elements: str
        event_type:
          description:
            - Usage depends on specific alert type.
          returned: when Cloudflare returns it
          type: list
          elements: str
        execution_interval:
          description:
            - Used for configuring custom_analytics when source is sql_api. Other sources reject it. Takes at
              most one value, how often the query runs, as a duration in whole seconds such as V(5m). It can't
              be shorter than the minimum for the query, which is 1m, or 10m for Log Explorer datasets. If
              it's omitted, the API sets it to that minimum. Removing it from the configuration while nothing
              else changes keeps the stored value.
          returned: when Cloudflare returns it
          type: list
          elements: str
        group_by:
          description:
            - Usage depends on specific alert type.
          returned: when Cloudflare returns it
          type: list
          elements: str
        health_check_id:
          description:
            - Used for configuring health_check_status_notification.
          returned: when Cloudflare returns it
          type: list
          elements: str
        incident_impact:
          description:
            - Used for configuring incident_alert.
          returned: when Cloudflare returns it
          type: list
          elements: str
        input_id:
          description:
            - Used for configuring stream_live_notifications.
          returned: when Cloudflare returns it
          type: list
          elements: str
        insight_class:
          description:
            - Used for configuring security_insights_alert.
          returned: when Cloudflare returns it
          type: list
          elements: str
        limit:
          description:
            - Used for configuring billing_usage_alert.
          returned: when Cloudflare returns it
          type: list
          elements: str
        logo_tag:
          description:
            - Used for configuring logo_match_alert.
          returned: when Cloudflare returns it
          type: list
          elements: str
        megabits_per_second:
          description:
            - Used for configuring advanced_ddos_attack_l4_alert.
          returned: when Cloudflare returns it
          type: list
          elements: str
        new_health:
          description:
            - Used for configuring load_balancing_health_alert.
          returned: when Cloudflare returns it
          type: list
          elements: str
        new_status:
          description:
            - Used for configuring tunnel_health_event.
          returned: when Cloudflare returns it
          type: list
          elements: str
        packets_per_second:
          description:
            - Used for configuring advanced_ddos_attack_l4_alert.
          returned: when Cloudflare returns it
          type: list
          elements: str
        pool_id:
          description:
            - Usage depends on specific alert type.
          returned: when Cloudflare returns it
          type: list
          elements: str
        pop_names:
          description:
            - Usage depends on specific alert type.
          returned: when Cloudflare returns it
          type: list
          elements: str
        product:
          description:
            - Used for configuring billing_usage_alert.
          returned: when Cloudflare returns it
          type: list
          elements: str
        project_id:
          description:
            - Used for configuring pages_event_alert.
          returned: when Cloudflare returns it
          type: list
          elements: str
        protocol:
          description:
            - Used for configuring advanced_ddos_attack_l4_alert.
          returned: when Cloudflare returns it
          type: list
          elements: str
        query_id:
          description:
            - Used for configuring stakeout_saved_query_daily_digest_alert and
              stakeout_saved_query_immediate_alert, which require it. Takes exactly one value, the saved query
              ID.
          returned: when Cloudflare returns it
          type: list
          elements: str
        query_tag:
          description:
            - Usage depends on specific alert type.
          returned: when Cloudflare returns it
          type: list
          elements: str
        requests_per_second:
          description:
            - Used for configuring advanced_ddos_attack_l7_alert.
          returned: when Cloudflare returns it
          type: list
          elements: str
        selectors:
          description:
            - Usage depends on specific alert type.
          returned: when Cloudflare returns it
          type: list
          elements: str
        services:
          description:
            - Used for configuring clickhouse_alert_fw_ent_anomaly.
          returned: when Cloudflare returns it
          type: list
          elements: str
        slo:
          description:
            - Usage depends on specific alert type.
          returned: when Cloudflare returns it
          type: list
          elements: str
        source:
          description:
            - Used for configuring custom_analytics, which requires it. Takes exactly one value, the dataset
              the alert queries.
          returned: when Cloudflare returns it
          type: list
          elements: str
        status:
          description:
            - Used for configuring health_check_status_notification.
          returned: when Cloudflare returns it
          type: list
          elements: str
        target_hostname:
          description:
            - Used for configuring advanced_ddos_attack_l7_alert.
          returned: when Cloudflare returns it
          type: list
          elements: str
        target_ip:
          description:
            - Used for configuring advanced_ddos_attack_l4_alert.
          returned: when Cloudflare returns it
          type: list
          elements: str
        target_zone_name:
          description:
            - Used for configuring advanced_ddos_attack_l7_alert.
          returned: when Cloudflare returns it
          type: list
          elements: str
        token_id:
          description:
            - Access service token IDs to include for expiring_service_token_alert. Omit this property to
              include all current and future service tokens.
          returned: when Cloudflare returns it
          type: list
          elements: str
        total_spend_dollars:
          description:
            - Used for configuring billing_budget_alert. Takes exactly one value, the budget threshold in US
              dollars, as a string greater than zero.
          returned: when Cloudflare returns it
          type: list
          elements: str
        traffic_exclusions:
          description:
            - Used for configuring traffic_anomalies_alert.
          returned: when Cloudflare returns it
          type: list
          elements: str
        tunnel_id:
          description:
            - Used for configuring tunnel_health_event.
          returned: when Cloudflare returns it
          type: list
          elements: str
        tunnel_name:
          description:
            - Usage depends on specific alert type.
          returned: when Cloudflare returns it
          type: list
          elements: str
        type:
          description:
            - Usage depends on specific alert type.
          returned: when Cloudflare returns it
          type: list
          elements: str
        where:
          description:
            - Usage depends on specific alert type.
          returned: when Cloudflare returns it
          type: list
          elements: str
        zones:
          description:
            - Usage depends on specific alert type.
          returned: when Cloudflare returns it
          type: list
          elements: str
    id:
      description:
        - UUID.
      returned: when Cloudflare returns it
      type: str
      sample: f174e90afafe4643bbbc4a0ed4fc8415
    mechanisms:
      description:
        - Where to send the alert. Set at least one.
      returned: when Cloudflare returns it
      type: dict
      contains:
        email:
          description:
            - Email addresses to tell.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            id:
              description:
                - The email address.
              returned: when Cloudflare returns it
              type: str
        pagerduty:
          description:
            - PagerDuty services to alert.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            id:
              description:
                - The ID of the PagerDuty integration.
              returned: when Cloudflare returns it
              type: str
        webhooks:
          description:
            - Webhook destinations to call.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            id:
              description:
                - The ID of the webhook destination.
              returned: when Cloudflare returns it
              type: str
    modified:
      description:
        - The modified.
      returned: when Cloudflare returns it
      type: str
    name:
      description:
        - Name of the policy.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
    "name": "notification_policy",
    "fields": {
        "alert_interval": {"duration": True},
        "alert_type": {"nocase": True},
        "description": {},
        "enabled": {},
        "filters": {
            "fields": {
                "actions": {},
                "affected_asns": {},
                "affected_components": {},
                "affected_locations": {},
                "airport_code": {},
                "alert_trigger_preferences": {},
                "alert_trigger_preferences_long_window": {},
                "alert_trigger_preferences_minimum_threshold": {},
                "alert_trigger_preferences_operator": {"nocase": True},
                "alert_trigger_preferences_short_window": {},
                "alert_trigger_preferences_value": {},
                "check_id": {},
                "enabled": {},
                "environment": {},
                "event": {},
                "event_source": {},
                "event_type": {},
                "execution_interval": {},
                "group_by": {},
                "health_check_id": {},
                "incident_impact": {"nocase": True},
                "input_id": {},
                "insight_class": {},
                "limit": {},
                "logo_tag": {},
                "megabits_per_second": {},
                "new_health": {},
                "new_status": {},
                "packets_per_second": {},
                "pool_id": {"ref": "pool"},
                "pop_names": {},
                "product": {},
                "project_id": {},
                "protocol": {},
                "query_id": {},
                "query_tag": {},
                "requests_per_second": {},
                "selectors": {},
                "services": {},
                "slo": {},
                "source": {"nocase": True},
                "status": {},
                "target_hostname": {},
                "target_ip": {},
                "target_zone_name": {},
                "token_id": {},
                "total_spend_dollars": {},
                "traffic_exclusions": {"nocase": True},
                "tunnel_id": {"ref": "tunnel"},
                "tunnel_name": {},
                "type": {},
                "where": {},
                "zones": {},
            }
        },
        "mechanisms": {
            "fields": {
                "email": {"unordered": True, "fields": {"id": {}}},
                "pagerduty": {"unordered": True, "fields": {"id": {}}},
                "webhooks": {"unordered": True, "fields": {"id": {"ref": "notification_webhook"}}},
            }
        },
        "name": {},
    },
    "create": ["POST", "/accounts/{account_id}/alerting/v3/policies"],
    "read": ["GET", "/accounts/{account_id}/alerting/v3/policies/{id}"],
    "update": ["PUT", "/accounts/{account_id}/alerting/v3/policies/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/alerting/v3/policies/{id}"],
    "list": "/accounts/{account_id}/alerting/v3/policies",
    "match": ["name"],
    "required": ["alert_type", "mechanisms", "name"],
    "defaults": {"enabled": True},
    "targets": {
        "notification_webhook": {
            "label": "notification webhook",
            "list": "/accounts/{account_id}/alerting/v3/destinations/webhooks",
            "name": "name",
            "id": "id",
        },
        "pool": {
            "label": "load balancing pool",
            "list": "/accounts/{account_id}/load_balancers/pools",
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
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "alert_interval": dict(type="str"),
    "alert_type": dict(
        type="str",
        choices=[
            "abuse_report_alert",
            "access_custom_certificate_expiration_type",
            "advanced_ddos_attack_l4_alert",
            "advanced_ddos_attack_l7_alert",
            "advanced_http_alert_error",
            "attack_lifecycle",
            "bgp_advertisement_change",
            "bgp_hijack_notification",
            "billing_budget_alert",
            "billing_usage_alert",
            "block_notification_block_removed",
            "block_notification_new_block",
            "block_notification_review_rejected",
            "bot_traffic_basic_alert",
            "brand_protection_alert",
            "brand_protection_digest",
            "casb_weekly_digest",
            "clickhouse_alert_fw_anomaly",
            "clickhouse_alert_fw_ent_anomaly",
            "closed_port_scan_alert",
            "cloudforce_one_request_notification",
            "cmd_managed_defense_notification",
            "cni_maintenance_notification",
            "containers_security_alert",
            "custom_analytics",
            "custom_bot_detection_alert",
            "custom_ssl_certificate_event_type",
            "dedicated_ssl_certificate_event_type",
            "device_connectivity_anomaly_alert",
            "dex_device_connectivity_alert",
            "dex_synthetic_test_availability_alert",
            "dex_synthetic_test_latency_alert",
            "dos_attack_l4",
            "dos_attack_l7",
            "executive_communications",
            "expiring_service_token_alert",
            "failing_logpush_job_disabled_alert",
            "fbm_auto_advertisement",
            "fbm_dosd_attack",
            "fbm_volumetric_attack",
            "health_check_status_notification",
            "hostname_aop_custom_certificate_expiration_type",
            "http_alert_edge_error",
            "http_alert_origin_error",
            "image_notification",
            "image_resizing_notification",
            "incident_alert",
            "leaked_service_token_alert",
            "load_balancing_health_alert",
            "load_balancing_pool_enablement_alert",
            "log_explorer_ingest_rate_limit",
            "log_explorer_scheduled_query_results_alert",
            "logo_match_alert",
            "magic_endpoint_healthcheck_alert",
            "magic_tunnel_health_check_event",
            "magic_wan_tunnel_health",
            "maintenance_event_notification",
            "mtls_certificate_store_certificate_expiration_type",
            "open_port_scan_alert",
            "pages_event_alert",
            "radar_notification",
            "real_origin_monitoring",
            "scriptmonitor_alert_new_code_change_detections",
            "scriptmonitor_alert_new_hosts",
            "scriptmonitor_alert_new_malicious_hosts",
            "scriptmonitor_alert_new_malicious_scripts",
            "scriptmonitor_alert_new_malicious_url",
            "scriptmonitor_alert_new_max_length_resource_url",
            "scriptmonitor_alert_new_resources",
            "secondary_dns_all_primaries_failing",
            "secondary_dns_primaries_failing",
            "secondary_dns_warning",
            "secondary_dns_zone_successfully_updated",
            "secondary_dns_zone_validation_warning",
            "security_insights_alert",
            "sentinel_alert",
            "stakeout_credential_leak_alert",
            "stakeout_saved_query_daily_digest_alert",
            "stakeout_saved_query_immediate_alert",
            "stream_live_notifications",
            "synthetic_test_latency_alert",
            "synthetic_test_low_availability_alert",
            "traffic_anomalies_alert",
            "tunnel_health_event",
            "tunnel_update_event",
            "universal_ssl_event_type",
            "web_analytics_metrics_update",
            "workers_for_platforms_security_alert",
            "workers_observability_alert",
            "workers_observability_real_time_issue",
            "zone_aop_custom_certificate_expiration_type",
        ],
    ),
    "description": dict(type="str"),
    "enabled": dict(type="bool"),
    "filters": dict(
        type="dict",
        options={
            "actions": dict(type="list", elements="str"),
            "affected_asns": dict(type="list", elements="str"),
            "affected_components": dict(type="list", elements="str"),
            "affected_locations": dict(type="list", elements="str"),
            "airport_code": dict(type="list", elements="str"),
            "alert_trigger_preferences": dict(type="list", elements="str"),
            "alert_trigger_preferences_long_window": dict(type="list", elements="str"),
            "alert_trigger_preferences_minimum_threshold": dict(type="list", elements="str"),
            "alert_trigger_preferences_operator": dict(
                type="list", elements="str", choices=["<", ">", "<=", ">=", "==", "!="]
            ),
            "alert_trigger_preferences_short_window": dict(type="list", elements="str"),
            "alert_trigger_preferences_value": dict(type="list", elements="str"),
            "check_id": dict(type="list", elements="str"),
            "enabled": dict(type="list", elements="str"),
            "environment": dict(type="list", elements="str"),
            "event": dict(type="list", elements="str"),
            "event_source": dict(type="list", elements="str"),
            "event_type": dict(type="list", elements="str"),
            "execution_interval": dict(type="list", elements="str"),
            "group_by": dict(type="list", elements="str"),
            "health_check_id": dict(type="list", elements="str"),
            "incident_impact": dict(
                type="list",
                elements="str",
                choices=[
                    "INCIDENT_IMPACT_NONE",
                    "INCIDENT_IMPACT_MINOR",
                    "INCIDENT_IMPACT_MAJOR",
                    "INCIDENT_IMPACT_CRITICAL",
                ],
            ),
            "input_id": dict(type="list", elements="str"),
            "insight_class": dict(type="list", elements="str"),
            "limit": dict(type="list", elements="str"),
            "logo_tag": dict(type="list", elements="str"),
            "megabits_per_second": dict(type="list", elements="str"),
            "new_health": dict(type="list", elements="str"),
            "new_status": dict(type="list", elements="str"),
            "packets_per_second": dict(type="list", elements="str"),
            "pool_id": dict(type="list", elements="str"),
            "pop_names": dict(type="list", elements="str"),
            "product": dict(type="list", elements="str"),
            "project_id": dict(type="list", elements="str"),
            "protocol": dict(type="list", elements="str"),
            "query_id": dict(type="list", elements="str"),
            "query_tag": dict(type="list", elements="str"),
            "requests_per_second": dict(type="list", elements="str"),
            "selectors": dict(type="list", elements="str"),
            "services": dict(type="list", elements="str"),
            "slo": dict(type="list", elements="str"),
            "source": dict(type="list", elements="str", choices=["workers_analytics_engine", "sql_api"]),
            "status": dict(type="list", elements="str"),
            "target_hostname": dict(type="list", elements="str"),
            "target_ip": dict(type="list", elements="str"),
            "target_zone_name": dict(type="list", elements="str"),
            "token_id": dict(type="list", elements="str", no_log=False),
            "total_spend_dollars": dict(type="list", elements="str"),
            "traffic_exclusions": dict(type="list", elements="str", choices=["security_events"]),
            "tunnel_id": dict(type="list", elements="str"),
            "tunnel_name": dict(type="list", elements="str"),
            "type": dict(type="list", elements="str"),
            "where": dict(type="list", elements="str"),
            "zones": dict(type="list", elements="str"),
        },
    ),
    "mechanisms": dict(
        type="dict",
        options={
            "email": dict(
                type="list",
                elements="dict",
                options={
                    "id": dict(type="str"),
                },
            ),
            "pagerduty": dict(
                type="list",
                elements="dict",
                options={
                    "id": dict(type="str"),
                },
            ),
            "webhooks": dict(
                type="list",
                elements="dict",
                options={
                    "id": dict(type="str"),
                },
            ),
        },
    ),
    "name": dict(type="str"),
    "match_on": dict(type="list", elements="str", choices=["alert_interval", "alert_type", "name"], default=["name"]),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
