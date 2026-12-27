#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: logpush_job
short_description: Manage Cloudflare Logpush jobs
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Sends logs to storage or a security information and event management (SIEM) system, such as an S3 bucket,
    Splunk or Microsoft Sentinel.
  - Zone datasets need O(zone_id), and account datasets, such as Gateway and audit logs, need O(account_id).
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
      - The ID of an existing Logpush job.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  dataset:
    description:
      - Which logs to send.
      - Cloudflare uses V(http_requests) if you never set it.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - access_requests
      - account_abuse_protection_events
      - ai_gateway_events
      - audit_logs
      - audit_logs_v2
      - biso_user_actions
      - casb_findings
      - device_posture_results
      - dex_application_tests
      - dex_device_state_events
      - dlp_forensic_copies
      - dns_firewall_logs
      - dns_logs
      - email_security_alerts
      - email_security_post_delivery_events
      - firewall_events
      - gateway_dns
      - gateway_http
      - gateway_network
      - http_requests
      - ipsec_logs
      - magic_bgp_logs
      - magic_ids_detections
      - mcp_portal_logs
      - mnm_flow_logs
      - nel_reports
      - network_analytics_logs
      - page_shield_events
      - sinkhole_http_logs
      - spectrum_events
      - ssh_logs
      - turnstile_events
      - warp_config_changes
      - warp_toggle_changes
      - websocket_analytics
      - workers_trace_events
      - zaraz_events
      - zero_trust_network_sessions
  destination_conf:
    description:
      - Where to send the logs, as a URL that includes any credentials. For example
        V(r2://logs/http?account-id=...).
      - Needed to create or change this, because Cloudflare doesn't return it.
      - Required when the object doesn't exist yet.
    type: str
  enabled:
    description:
      - Whether the job runs.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  filter:
    description:
      - Which log lines to send, as a JSON string.
    type: str
  filter_attack_traffic:
    description:
      - When true, excludes DDoS attack traffic from logs. This option is supported for the V(http_requests),
        V(firewall_events), and V(network_analytics_logs) datasets.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  frequency:
    description:
      - This field is deprecated. Please use V(max_upload_*) parameters instead. . The frequency at which
        Cloudflare sends batches of logs to your destination. Setting frequency to high sends your logs in
        larger quantities of smaller files. Setting frequency to low sends logs in smaller quantities of
        larger files.
      - Deprecated by Cloudflare. This attribute is deprecated.
    type: str
    choices:
      - high
      - low
  kind:
    description:
      - The kind parameter (optional) is used to differentiate between Logpush and Edge Log Delivery jobs
        (when supported by the dataset).
    type: str
    choices:
      - ''
      - edge
  max_upload_bytes:
    description:
      - The maximum uncompressed file size of a batch of logs. This setting value must be between V(5 MB) and
        V(1 GB), or V(0) to disable it. Note that you cannot set a minimum file size; this means that log
        files may be much smaller than this batch size.
    type: int
  max_upload_interval_seconds:
    description:
      - The maximum interval in seconds for log batches. This setting must be between 30 and 300 seconds (5
        minutes), or V(0) to disable it. Note that you cannot specify a minimum interval for log batches; this
        means that log files may be sent in shorter intervals than this.
    type: int
  max_upload_records:
    description:
      - The maximum number of log lines per batch. This setting must be between 1000 and 1,000,000 lines, or
        V(0) to disable it. Note that you cannot specify a minimum number of log lines per batch; this means
        that log files may contain many fewer lines than this.
    type: int
  name:
    description:
      - A name for the job. The module uses it to find the job again.
    type: str
  output_options:
    description:
      - Which fields to send and how to format them.
    type: dict
    suboptions:
      batch_prefix:
        description:
          - String to be prepended before each batch.
        type: str
      batch_suffix:
        description:
          - String to be appended after each batch.
        type: str
      cve_2021_44228:
        description:
          - If set to true, will cause all occurrences of V(${) in the generated files to be replaced with
            V(x{).
          - Cloudflare uses V(false) if you never set it.
        type: bool
      field_delimiter:
        description:
          - String to join fields. This field be ignored when O(output_options.record_template) is set.
        type: str
      field_names:
        description:
          - The fields to send, in order.
        type: list
        elements: str
      merge_subrequests:
        description:
          - If set to true, subrequests will be merged into the parent request. Only supported for the
            V(http_requests) dataset.
        type: bool
      output_type:
        description:
          - Specifies the output type, such as V(ndjson) or V(csv). This sets default values for the rest of
            the settings, depending on the chosen output type. Some formatting rules, like string quoting, are
            different between output types.
        type: str
        choices:
          - ndjson
          - csv
      record_delimiter:
        description:
          - String to be inserted in-between the records as separator.
        type: str
      record_prefix:
        description:
          - String to be prepended before each record.
        type: str
      record_suffix:
        description:
          - String to be appended after each record.
        type: str
      record_template:
        description:
          - String to use as template for each record instead of the default json key value mapping. All
            fields used in the template must be present in O(output_options.field_names) as well, otherwise
            they will end up as null. Format as a Go V(text/template) without any standard functions, like
            conditionals, loops, sub-templates, etc.
        type: str
      sample_rate:
        description:
          - Specifies the sampling rate as a floating number greater than 0 and at most 1. Sampling is applied
            on top of filtering, and regardless of the current V(sample_interval) of the data.
        type: float
      timestamp_format:
        description:
          - String to specify the format for timestamps, such as V(unixnano), V(unix), V(rfc3339),
            V(rfc3339ms) or V(rfc3339ns).
        type: str
        choices:
          - unixnano
          - unix
          - rfc3339
          - rfc3339ms
          - rfc3339ns
  ownership_challenge:
    description:
      - The token that proves you own the destination. Some storage services need it when the job is created.
    type: str
  match_on:
    description:
      - The options that identify an existing Logpush job when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - dataset
      - filter
      - frequency
      - max_upload_bytes
      - max_upload_interval_seconds
      - max_upload_records
      - name
    default:
      - name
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
      - Whether the Logpush job should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Logs Write) permission.
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for Logpush jobs
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/logs/logpush/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Send HTTP request logs to an R2 bucket
  talorh.cloudflare.logpush_job:
    zone_id: example.com
    name: http-to-r2
    dataset: http_requests
    enabled: true
    destination_conf: '{{ vault_logpush_r2_destination }}'
    output_options:
      field_names:
        - ClientIP
        - ClientRequestHost
        - ClientRequestMethod
        - ClientRequestURI
        - EdgeResponseStatus
        - EdgeStartTimestamp
        - RayID
      timestamp_format: rfc3339
    state: present
- name: Send Gateway DNS logs to Splunk
  talorh.cloudflare.logpush_job:
    account_id: Example Bank
    name: gateway-dns-to-splunk
    dataset: gateway_dns
    enabled: true
    destination_conf: '{{ vault_logpush_splunk_destination }}'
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
        - The Account ID to use for this endpoint. Mutually exclusive with the Zone ID.
      returned: when Cloudflare returns it
      type: str
    dataset:
      description:
        - Which logs to send.
      returned: when Cloudflare returns it
      type: str
      sample: http_requests
    destination_conf:
      description:
        - Where to send the logs, as a URL that includes any credentials. For example
          V(r2://logs/http?account-id=...).
      returned: when Cloudflare returns it
      type: str
    destination_name:
      description:
        - Sanitized destination descriptor with credentials removed.
      returned: when Cloudflare returns it
      type: str
      sample: s3://mybucket?region=us-west-2
    enabled:
      description:
        - Whether the job runs.
      returned: when Cloudflare returns it
      type: bool
      sample: false
    error_message:
      description:
        - 'If not null, the job is currently failing. Failures are usually. repetitive (example: no
          permissions to write to destination bucket). Only the last failure is recorded. On successful
          execution of a job the error_message and last_error are set to null.'
      returned: when Cloudflare returns it
      type: str
    filter:
      description:
        - Which log lines to send, as a JSON string.
      returned: when Cloudflare returns it
      type: str
    filter_attack_traffic:
      description:
        - When true, excludes DDoS attack traffic from logs. This option is supported for the
          V(http_requests), V(firewall_events), and V(network_analytics_logs) datasets.
      returned: when Cloudflare returns it
      type: bool
    frequency:
      description:
        - This field is deprecated. Please use V(max_upload_*) parameters instead. . The frequency at which
          Cloudflare sends batches of logs to your destination. Setting frequency to high sends your logs in
          larger quantities of smaller files. Setting frequency to low sends logs in smaller quantities of
          larger files.
      returned: when Cloudflare returns it
      type: str
      sample: high
    id:
      description:
        - Unique id of the job.
      returned: when Cloudflare returns it
      type: int
    kind:
      description:
        - The kind parameter (optional) is used to differentiate between Logpush and Edge Log Delivery jobs
          (when supported by the dataset).
      returned: when Cloudflare returns it
      type: str
      sample: ''
    last_complete:
      description:
        - Records the last time for which logs have been successfully pushed. If the last successful push was
          for logs range 2018-07-23T10:00:00Z to 2018-07-23T10:01:00Z then the value of this field will be
          2018-07-23T10:01:00Z. If the job has never run or has just been enabled and hasn't run yet then the
          field will be empty.
      returned: when Cloudflare returns it
      type: str
    last_error:
      description:
        - Records the last time the job failed. If not null, the job is currently. failing. If null, the job
          has either never failed or has run successfully at least once since last failure. See also the
          error_message field.
      returned: when Cloudflare returns it
      type: str
    max_upload_bytes:
      description:
        - The maximum uncompressed file size of a batch of logs. This setting value must be between V(5 MB)
          and V(1 GB), or V(0) to disable it. Note that you cannot set a minimum file size; this means that
          log files may be much smaller than this batch size.
      returned: when Cloudflare returns it
      type: int
      sample: 5000000
    max_upload_interval_seconds:
      description:
        - The maximum interval in seconds for log batches. This setting must be between 30 and 300 seconds (5
          minutes), or V(0) to disable it. Note that you cannot specify a minimum interval for log batches;
          this means that log files may be sent in shorter intervals than this.
      returned: when Cloudflare returns it
      type: int
      sample: 30
    max_upload_records:
      description:
        - The maximum number of log lines per batch. This setting must be between 1000 and 1,000,000 lines, or
          V(0) to disable it. Note that you cannot specify a minimum number of log lines per batch; this means
          that log files may contain many fewer lines than this.
      returned: when Cloudflare returns it
      type: int
      sample: 1000
    name:
      description:
        - A name for the job. The module uses it to find the job again.
      returned: when Cloudflare returns it
      type: str
      sample: example.com
    output_options:
      description:
        - Which fields to send and how to format them.
      returned: when Cloudflare returns it
      type: dict
      contains:
        batch_prefix:
          description:
            - String to be prepended before each batch.
          returned: when Cloudflare returns it
          type: str
        batch_suffix:
          description:
            - String to be appended after each batch.
          returned: when Cloudflare returns it
          type: str
        cve_2021_44228:
          description:
            - If set to true, will cause all occurrences of V(${) in the generated files to be replaced with
              V(x{).
          returned: when Cloudflare returns it
          type: bool
        field_delimiter:
          description:
            - String to join fields. This field be ignored when V(record_template) is set.
          returned: when Cloudflare returns it
          type: str
        field_names:
          description:
            - The fields to send, in order.
          returned: when Cloudflare returns it
          type: list
          elements: str
        merge_subrequests:
          description:
            - If set to true, subrequests will be merged into the parent request. Only supported for the
              V(http_requests) dataset.
          returned: when Cloudflare returns it
          type: bool
        output_type:
          description:
            - Specifies the output type, such as V(ndjson) or V(csv). This sets default values for the rest of
              the settings, depending on the chosen output type. Some formatting rules, like string quoting,
              are different between output types.
          returned: when Cloudflare returns it
          type: str
        record_delimiter:
          description:
            - String to be inserted in-between the records as separator.
          returned: when Cloudflare returns it
          type: str
        record_prefix:
          description:
            - String to be prepended before each record.
          returned: when Cloudflare returns it
          type: str
        record_suffix:
          description:
            - String to be appended after each record.
          returned: when Cloudflare returns it
          type: str
        record_template:
          description:
            - String to use as template for each record instead of the default json key value mapping. All
              fields used in the template must be present in V(field_names) as well, otherwise they will end
              up as null. Format as a Go V(text/template) without any standard functions, like conditionals,
              loops, sub-templates, etc.
          returned: when Cloudflare returns it
          type: str
        sample_rate:
          description:
            - Specifies the sampling rate as a floating number greater than 0 and at most 1. Sampling is
              applied on top of filtering, and regardless of the current V(sample_interval) of the data.
          returned: when Cloudflare returns it
          type: float
        timestamp_format:
          description:
            - String to specify the format for timestamps, such as V(unixnano), V(unix), V(rfc3339),
              V(rfc3339ms) or V(rfc3339ns).
          returned: when Cloudflare returns it
          type: str
    ownership_challenge:
      description:
        - The token that proves you own the destination. Some storage services need it when the job is
          created.
      returned: when Cloudflare returns it
      type: str
    zone_id:
      description:
        - The Zone ID to use for this endpoint. Mutually exclusive with the Account ID.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module

DEFINITION = {
    "name": "logpush_job",
    "fields": {
        "dataset": {"nocase": True},
        "destination_conf": {"secret": True, "needed": True},
        "enabled": {},
        "filter": {},
        "filter_attack_traffic": {},
        "frequency": {"nocase": True},
        "kind": {"hidden": True, "nocase": True},
        "max_upload_bytes": {},
        "max_upload_interval_seconds": {},
        "max_upload_records": {},
        "name": {},
        "output_options": {
            "fields": {
                "batch_prefix": {},
                "batch_suffix": {},
                "cve_2021_44228": {"wire": "CVE-2021-44228"},
                "field_delimiter": {},
                "field_names": {},
                "merge_subrequests": {},
                "output_type": {"nocase": True},
                "record_delimiter": {},
                "record_prefix": {},
                "record_suffix": {},
                "record_template": {},
                "sample_rate": {},
                "timestamp_format": {"nocase": True},
            }
        },
        "ownership_challenge": {"secret": True},
    },
    "create": ["POST", "/{scope}/logpush/jobs"],
    "read": ["GET", "/{scope}/logpush/jobs/{id}"],
    "update": ["PUT", "/{scope}/logpush/jobs/{id}"],
    "delete": ["DELETE", "/{scope}/logpush/jobs/{id}"],
    "list": "/{scope}/logpush/jobs",
    "match": ["name"],
    "required": ["destination_conf"],
    "immutable": ["dataset"],
    "defaults": {
        "dataset": "http_requests",
        "enabled": False,
        "filter_attack_traffic": False,
        "frequency": "high",
        "max_upload_bytes": 0,
        "max_upload_interval_seconds": 0,
        "max_upload_records": 0,
    },
}

ARGUMENT_SPEC = {
    "account_id": dict(type="str"),
    "zone_id": dict(type="str"),
    "id": dict(type="str"),
    "dataset": dict(
        type="str",
        choices=[
            "access_requests",
            "account_abuse_protection_events",
            "ai_gateway_events",
            "audit_logs",
            "audit_logs_v2",
            "biso_user_actions",
            "casb_findings",
            "device_posture_results",
            "dex_application_tests",
            "dex_device_state_events",
            "dlp_forensic_copies",
            "dns_firewall_logs",
            "dns_logs",
            "email_security_alerts",
            "email_security_post_delivery_events",
            "firewall_events",
            "gateway_dns",
            "gateway_http",
            "gateway_network",
            "http_requests",
            "ipsec_logs",
            "magic_bgp_logs",
            "magic_ids_detections",
            "mcp_portal_logs",
            "mnm_flow_logs",
            "nel_reports",
            "network_analytics_logs",
            "page_shield_events",
            "sinkhole_http_logs",
            "spectrum_events",
            "ssh_logs",
            "turnstile_events",
            "warp_config_changes",
            "warp_toggle_changes",
            "websocket_analytics",
            "workers_trace_events",
            "zaraz_events",
            "zero_trust_network_sessions",
        ],
    ),
    "destination_conf": dict(type="str", no_log=True),
    "enabled": dict(type="bool"),
    "filter": dict(type="str"),
    "filter_attack_traffic": dict(type="bool"),
    "frequency": dict(type="str", choices=["high", "low"]),
    "kind": dict(type="str", choices=["", "edge"]),
    "max_upload_bytes": dict(type="int"),
    "max_upload_interval_seconds": dict(type="int"),
    "max_upload_records": dict(type="int"),
    "name": dict(type="str"),
    "output_options": dict(
        type="dict",
        options={
            "batch_prefix": dict(type="str"),
            "batch_suffix": dict(type="str"),
            "cve_2021_44228": dict(type="bool"),
            "field_delimiter": dict(type="str"),
            "field_names": dict(type="list", elements="str"),
            "merge_subrequests": dict(type="bool"),
            "output_type": dict(type="str", choices=["ndjson", "csv"]),
            "record_delimiter": dict(type="str"),
            "record_prefix": dict(type="str"),
            "record_suffix": dict(type="str"),
            "record_template": dict(type="str"),
            "sample_rate": dict(type="float"),
            "timestamp_format": dict(type="str", choices=["unixnano", "unix", "rfc3339", "rfc3339ms", "rfc3339ns"]),
        },
    ),
    "ownership_challenge": dict(type="str", no_log=True),
    "match_on": dict(
        type="list",
        elements="str",
        choices=[
            "dataset",
            "filter",
            "frequency",
            "max_upload_bytes",
            "max_upload_interval_seconds",
            "max_upload_records",
            "name",
        ],
        default=["name"],
    ),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(
        DEFINITION,
        ARGUMENT_SPEC,
        mutually_exclusive=[("account_id", "zone_id")],
        required_one_of=[("account_id", "zone_id")],
    )


if __name__ == "__main__":
    main()
