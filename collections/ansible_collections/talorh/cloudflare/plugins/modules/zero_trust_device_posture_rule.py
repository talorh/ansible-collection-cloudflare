#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: zero_trust_device_posture_rule
short_description: Manage Cloudflare device posture checks
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Checks devices, for example for disk encryption or a recent operating system.
  - Use the checks in Access and Gateway policies.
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
      - The ID of an existing posture check.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  description:
    description:
      - The description of the device posture rule.
    type: str
  expiration:
    description:
      - How long a result stays valid, such as V(1h).
    type: str
  input:
    description:
      - The value to be checked against.
    type: dict
    suboptions:
      active_threats:
        description:
          - The Number of active threats.
        type: float
      auth_state:
        description:
          - The set of Kolide device authentication states that pass the posture check. Device must match one
            of the specified states.
        type: list
        elements: str
        choices:
          - Good
          - Notified
          - Will Block
          - Blocked
      certificate_id:
        description:
          - UUID of Cloudflare managed certificate.
        type: str
      check_disks:
        description:
          - List of volume names to be checked for encryption.
        type: list
        elements: str
      check_private_key:
        description:
          - Confirm the certificate was not imported from another device. We recommend keeping this enabled
            unless the certificate was deployed without a private key.
        type: bool
      cn:
        description:
          - Common Name that is protected by the certificate.
          - Certificate Common Name. This may include one or more variables in the ${ } notation. Only
            ${serial_number} and ${hostname} are valid variables.
        type: str
      compliance_status:
        description:
          - Compliance Status.
        type: str
        choices:
          - compliant
          - noncompliant
          - unknown
          - notapplicable
          - ingraceperiod
          - error
          - conflict
          - configmanager
      connection_id:
        description:
          - Posture Integration ID.
          - You can use a name in place of an ID.
        type: str
      count_operator:
        description:
          - Count Operator.
        type: str
        choices:
          - <
          - <=
          - '>'
          - '>='
          - ==
      domain:
        description:
          - Domain.
        type: str
      eid_last_seen:
        description:
          - For more details on eid last seen, refer to the Tanium documentation.
        type: str
      enabled:
        description:
          - Enabled.
        type: bool
      exists:
        description:
          - Whether or not file exists.
        type: bool
      extended_key_usage:
        description:
          - List of values indicating purposes for which the certificate public key can be used.
        type: list
        elements: str
        choices:
          - clientAuth
          - emailProtection
      id:
        description:
          - List ID.
          - UUID of Access List.
          - You can use a name in place of an ID.
        type: str
      infected:
        description:
          - Whether device is infected.
        type: bool
      is_active:
        description:
          - Whether device is active.
        type: bool
      issue_count:
        description:
          - The Number of Issues.
        type: str
      last_seen:
        description:
          - For more details on last seen, please refer to the Crowdstrike documentation.
        type: str
      locations:
        description:
          - The locations.
        type: dict
        suboptions:
          paths:
            description:
              - List of paths to check for client certificate on linux.
            type: list
            elements: str
          trust_stores:
            description:
              - List of trust stores to check for client certificate.
            type: list
            elements: str
            choices:
              - system
              - user
      network_status:
        description:
          - Network status of device.
        type: str
        choices:
          - connected
          - disconnected
          - disconnecting
          - connecting
      operating_system:
        description:
          - Operating system.
          - Operating System.
        type: str
        choices:
          - windows
          - linux
          - mac
          - android
          - ios
          - chromeos
      operational_state:
        description:
          - Agent operational state.
        type: str
        choices:
          - na
          - partially_disabled
          - auto_fully_disabled
          - fully_disabled
          - auto_partially_disabled
          - disabled_error
          - db_corruption
      operator:
        description:
          - Operator.
          - Operator to evaluate risk_level or eid_last_seen.
        type: str
        choices:
          - <
          - <=
          - '>'
          - '>='
          - ==
      os:
        description:
          - Os Version.
        type: str
      os_distro_name:
        description:
          - Operating System Distribution Name (linux only).
        type: str
      os_distro_revision:
        description:
          - Version of OS Distribution (linux only).
        type: str
      os_version_extra:
        description:
          - Additional operating system version details. For Windows, the UBR (Update Build Revision). For Mac
            or iOS, the Product Version Extra. For Linux, the distribution name and version.
        type: str
      overall:
        description:
          - Overall.
        type: str
      path:
        description:
          - File path.
          - Path for the application.
        type: str
      require_all:
        description:
          - Whether to check all disks for encryption.
        type: bool
      risk_level:
        description:
          - For more details on risk level, refer to the Tanium documentation.
        type: str
        choices:
          - low
          - medium
          - high
          - critical
      score:
        description:
          - A value between 0-100 assigned to devices set by the 3rd party posture provider.
        type: float
      score_operator:
        description:
          - Score Operator.
        type: str
        choices:
          - <
          - <=
          - '>'
          - '>='
          - ==
      sensor_config:
        description:
          - SensorConfig.
        type: str
      sha256:
        description:
          - SHA-256.
        type: str
      state:
        description:
          - For more details on state, please refer to the Crowdstrike documentation.
        type: str
        choices:
          - online
          - offline
          - unknown
      subject_alternative_names:
        description:
          - List of certificate Subject Alternative Names.
        type: list
        elements: str
      thumbprint:
        description:
          - Signing certificate thumbprint.
        type: str
      total_score:
        description:
          - For more details on total score, refer to the Tanium documentation.
        type: float
      update_window_days:
        description:
          - Number of days that the antivirus should be updated within.
        type: float
      version:
        description:
          - Version of OS.
          - Version.
        type: str
      version_operator:
        description:
          - Version Operator.
        type: str
        choices:
          - <
          - <=
          - '>'
          - '>='
          - ==
  match:
    description:
      - The operating systems to check.
    type: list
    elements: dict
    suboptions:
      platform:
        description:
          - The platform.
        type: str
        choices:
          - windows
          - mac
          - linux
          - android
          - ios
          - chromeos
  name:
    description:
      - The name of the check.
      - Required when the object doesn't exist yet.
    type: str
  schedule:
    description:
      - How often to check, such as V(5m).
    type: str
  type:
    description:
      - What to check. This decides the settings you need in O(input).
      - Required when the object doesn't exist yet.
    type: str
    choices:
      - file
      - application
      - tanium
      - gateway
      - warp
      - disk_encryption
      - serial_number
      - sentinelone
      - carbonblack
      - firewall
      - os_version
      - domain_joined
      - client_certificate
      - client_certificate_v2
      - antivirus
      - unique_client_id
      - kolide
      - tanium_s2s
      - crowdstrike_s2s
      - intune
      - workspace_one
      - sentinelone_s2s
      - custom_s2s
  match_on:
    description:
      - The options that identify an existing posture check when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - expiration
      - name
      - schedule
      - type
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
      - Whether the posture check should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - 'The API token needs the C(Access: Device Posture Write) permission.'
seealso:
  - name: Cloudflare documentation for device posture checks
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-one/reusable-components/posture-checks/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Check that disks are encrypted
  talorh.cloudflare.zero_trust_device_posture_rule:
    account_id: Example Bank
    name: Disk encryption
    type: disk_encryption
    schedule: 15m
    match:
      - platform: windows
      - platform: mac
    input:
      require_all: true
    state: present
  register: disk_encryption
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
    description:
      description:
        - The description of the device posture rule.
      returned: when Cloudflare returns it
      type: str
      sample: The rule for admin serial numbers
    enabled:
      description:
        - Whether the rule is enabled. This is a computed, read-only value. It is false for deprecated Kolide
          posture rules that still use the issue_count input, and true otherwise.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    expiration:
      description:
        - How long a result stays valid, such as V(1h).
      returned: when Cloudflare returns it
      type: str
      sample: 1h
    id:
      description:
        - API UUID.
      returned: when Cloudflare returns it
      type: str
      sample: f174e90a-fafe-4643-bbbc-4a0ed4fc8415
    input:
      description:
        - The value to be checked against.
      returned: when Cloudflare returns it
      type: dict
      contains:
        active_threats:
          description:
            - The Number of active threats.
          returned: when Cloudflare returns it
          type: float
        auth_state:
          description:
            - The set of Kolide device authentication states that pass the posture check. Device must match
              one of the specified states.
          returned: when Cloudflare returns it
          type: list
          elements: str
        certificate_id:
          description:
            - UUID of Cloudflare managed certificate.
          returned: when Cloudflare returns it
          type: str
        check_disks:
          description:
            - List of volume names to be checked for encryption.
          returned: when Cloudflare returns it
          type: list
          elements: str
        check_private_key:
          description:
            - Confirm the certificate was not imported from another device. We recommend keeping this enabled
              unless the certificate was deployed without a private key.
          returned: when Cloudflare returns it
          type: bool
        cn:
          description:
            - Common Name that is protected by the certificate.
            - Certificate Common Name. This may include one or more variables in the ${ } notation. Only
              ${serial_number} and ${hostname} are valid variables.
          returned: when Cloudflare returns it
          type: str
        compliance_status:
          description:
            - Compliance Status.
          returned: when Cloudflare returns it
          type: str
        connection_id:
          description:
            - Posture Integration ID.
          returned: when Cloudflare returns it
          type: str
        count_operator:
          description:
            - Count Operator.
          returned: when Cloudflare returns it
          type: str
        domain:
          description:
            - Domain.
          returned: when Cloudflare returns it
          type: str
        eid_last_seen:
          description:
            - For more details on eid last seen, refer to the Tanium documentation.
          returned: when Cloudflare returns it
          type: str
        enabled:
          description:
            - Enabled.
          returned: when Cloudflare returns it
          type: bool
        exists:
          description:
            - Whether or not file exists.
          returned: when Cloudflare returns it
          type: bool
        extended_key_usage:
          description:
            - List of values indicating purposes for which the certificate public key can be used.
          returned: when Cloudflare returns it
          type: list
          elements: str
        id:
          description:
            - List ID.
            - UUID of Access List.
          returned: when Cloudflare returns it
          type: str
        infected:
          description:
            - Whether device is infected.
          returned: when Cloudflare returns it
          type: bool
        is_active:
          description:
            - Whether device is active.
          returned: when Cloudflare returns it
          type: bool
        issue_count:
          description:
            - The Number of Issues.
          returned: when Cloudflare returns it
          type: str
        last_seen:
          description:
            - For more details on last seen, please refer to the Crowdstrike documentation.
          returned: when Cloudflare returns it
          type: str
        locations:
          description:
            - The locations.
          returned: when Cloudflare returns it
          type: dict
          contains:
            paths:
              description:
                - List of paths to check for client certificate on linux.
              returned: when Cloudflare returns it
              type: list
              elements: str
            trust_stores:
              description:
                - List of trust stores to check for client certificate.
              returned: when Cloudflare returns it
              type: list
              elements: str
        network_status:
          description:
            - Network status of device.
          returned: when Cloudflare returns it
          type: str
        operating_system:
          description:
            - Operating system.
            - Operating System.
          returned: when Cloudflare returns it
          type: str
        operational_state:
          description:
            - Agent operational state.
          returned: when Cloudflare returns it
          type: str
        operator:
          description:
            - Operator.
            - Operator to evaluate risk_level or eid_last_seen.
          returned: when Cloudflare returns it
          type: str
        os:
          description:
            - Os Version.
          returned: when Cloudflare returns it
          type: str
        os_distro_name:
          description:
            - Operating System Distribution Name (linux only).
          returned: when Cloudflare returns it
          type: str
        os_distro_revision:
          description:
            - Version of OS Distribution (linux only).
          returned: when Cloudflare returns it
          type: str
        os_version_extra:
          description:
            - Additional operating system version details. For Windows, the UBR (Update Build Revision). For
              Mac or iOS, the Product Version Extra. For Linux, the distribution name and version.
          returned: when Cloudflare returns it
          type: str
        overall:
          description:
            - Overall.
          returned: when Cloudflare returns it
          type: str
        path:
          description:
            - File path.
            - Path for the application.
          returned: when Cloudflare returns it
          type: str
        require_all:
          description:
            - Whether to check all disks for encryption.
          returned: when Cloudflare returns it
          type: bool
        risk_level:
          description:
            - For more details on risk level, refer to the Tanium documentation.
          returned: when Cloudflare returns it
          type: str
        score:
          description:
            - A value between 0-100 assigned to devices set by the 3rd party posture provider.
          returned: when Cloudflare returns it
          type: float
        score_operator:
          description:
            - Score Operator.
          returned: when Cloudflare returns it
          type: str
        sensor_config:
          description:
            - SensorConfig.
          returned: when Cloudflare returns it
          type: str
        sha256:
          description:
            - SHA-256.
          returned: when Cloudflare returns it
          type: str
        state:
          description:
            - For more details on state, please refer to the Crowdstrike documentation.
          returned: when Cloudflare returns it
          type: str
        subject_alternative_names:
          description:
            - List of certificate Subject Alternative Names.
          returned: when Cloudflare returns it
          type: list
          elements: str
        thumbprint:
          description:
            - Signing certificate thumbprint.
          returned: when Cloudflare returns it
          type: str
        total_score:
          description:
            - For more details on total score, refer to the Tanium documentation.
          returned: when Cloudflare returns it
          type: float
        update_window_days:
          description:
            - Number of days that the antivirus should be updated within.
          returned: when Cloudflare returns it
          type: float
        version:
          description:
            - Version of OS.
            - Version.
          returned: when Cloudflare returns it
          type: str
        version_operator:
          description:
            - Version Operator.
          returned: when Cloudflare returns it
          type: str
    match:
      description:
        - The operating systems to check.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        platform:
          description:
            - The platform.
          returned: when Cloudflare returns it
          type: str
    name:
      description:
        - The name of the check.
      returned: when Cloudflare returns it
      type: str
      sample: Admin Serial Numbers
    schedule:
      description:
        - How often to check, such as V(5m).
      returned: when Cloudflare returns it
      type: str
      sample: 1h
    type:
      description:
        - What to check. This decides the settings you need in V(input).
      returned: when Cloudflare returns it
      type: str
      sample: file
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.zero_trust import PostureRule
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "zero_trust_device_posture_rule",
    "fields": {
        "description": {},
        "expiration": {},
        "input": {
            "fields": {
                "active_threats": {},
                "auth_state": {"nocase": True},
                "certificate_id": {},
                "check_disks": {"wire": "checkDisks", "unordered": True},
                "check_private_key": {},
                "cn": {},
                "compliance_status": {"nocase": True},
                "connection_id": {"ref": "posture_integration"},
                "count_operator": {"wire": "countOperator", "nocase": True},
                "domain": {},
                "eid_last_seen": {},
                "enabled": {},
                "exists": {},
                "extended_key_usage": {"unordered": True, "nocase": True},
                "id": {"ref": "gateway_list"},
                "infected": {},
                "is_active": {},
                "issue_count": {},
                "last_seen": {},
                "locations": {"fields": {"paths": {}, "trust_stores": {"nocase": True}}},
                "network_status": {"nocase": True},
                "operating_system": {"hidden": True, "nocase": True},
                "operational_state": {"nocase": True},
                "operator": {"nocase": True},
                "os": {},
                "os_distro_name": {},
                "os_distro_revision": {},
                "os_version_extra": {},
                "overall": {},
                "path": {},
                "require_all": {"wire": "requireAll"},
                "risk_level": {"nocase": True},
                "score": {},
                "score_operator": {"wire": "scoreOperator", "nocase": True},
                "sensor_config": {},
                "sha256": {},
                "state": {"nocase": True},
                "subject_alternative_names": {},
                "thumbprint": {},
                "total_score": {},
                "update_window_days": {},
                "version": {},
                "version_operator": {"wire": "versionOperator", "hidden": True, "nocase": True},
            }
        },
        "match": {"unordered": True, "fields": {"platform": {"nocase": True}}},
        "name": {},
        "schedule": {},
        "type": {"nocase": True},
    },
    "create": ["POST", "/accounts/{account_id}/devices/posture"],
    "read": ["GET", "/accounts/{account_id}/devices/posture/{id}"],
    "update": ["PUT", "/accounts/{account_id}/devices/posture/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/devices/posture/{id}"],
    "list": "/accounts/{account_id}/devices/posture",
    "match": ["name"],
    "required": ["name", "type"],
    "targets": {
        "gateway_list": {"label": "list", "list": "/accounts/{account_id}/gateway/lists", "name": "name", "id": "id"},
        "posture_integration": {
            "label": "posture integration",
            "list": "/accounts/{account_id}/devices/posture/integration",
            "name": "name",
            "id": "id",
        },
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "description": dict(type="str"),
    "expiration": dict(type="str"),
    "input": dict(
        type="dict",
        options={
            "active_threats": dict(type="float"),
            "auth_state": dict(type="list", elements="str", choices=["Good", "Notified", "Will Block", "Blocked"]),
            "certificate_id": dict(type="str"),
            "check_disks": dict(type="list", elements="str"),
            "check_private_key": dict(type="bool"),
            "cn": dict(type="str"),
            "compliance_status": dict(
                type="str",
                choices=[
                    "compliant",
                    "noncompliant",
                    "unknown",
                    "notapplicable",
                    "ingraceperiod",
                    "error",
                    "conflict",
                    "configmanager",
                ],
            ),
            "connection_id": dict(type="str"),
            "count_operator": dict(type="str", choices=["<", "<=", ">", ">=", "=="]),
            "domain": dict(type="str"),
            "eid_last_seen": dict(type="str"),
            "enabled": dict(type="bool"),
            "exists": dict(type="bool"),
            "extended_key_usage": dict(type="list", elements="str", choices=["clientAuth", "emailProtection"]),
            "id": dict(type="str"),
            "infected": dict(type="bool"),
            "is_active": dict(type="bool"),
            "issue_count": dict(type="str"),
            "last_seen": dict(type="str"),
            "locations": dict(
                type="dict",
                options={
                    "paths": dict(type="list", elements="str"),
                    "trust_stores": dict(type="list", elements="str", choices=["system", "user"]),
                },
            ),
            "network_status": dict(type="str", choices=["connected", "disconnected", "disconnecting", "connecting"]),
            "operating_system": dict(type="str", choices=["windows", "linux", "mac", "android", "ios", "chromeos"]),
            "operational_state": dict(
                type="str",
                choices=[
                    "na",
                    "partially_disabled",
                    "auto_fully_disabled",
                    "fully_disabled",
                    "auto_partially_disabled",
                    "disabled_error",
                    "db_corruption",
                ],
            ),
            "operator": dict(type="str", choices=["<", "<=", ">", ">=", "=="]),
            "os": dict(type="str"),
            "os_distro_name": dict(type="str"),
            "os_distro_revision": dict(type="str"),
            "os_version_extra": dict(type="str"),
            "overall": dict(type="str"),
            "path": dict(type="str"),
            "require_all": dict(type="bool"),
            "risk_level": dict(type="str", choices=["low", "medium", "high", "critical"]),
            "score": dict(type="float"),
            "score_operator": dict(type="str", choices=["<", "<=", ">", ">=", "=="]),
            "sensor_config": dict(type="str"),
            "sha256": dict(type="str"),
            "state": dict(type="str", choices=["online", "offline", "unknown"]),
            "subject_alternative_names": dict(type="list", elements="str"),
            "thumbprint": dict(type="str"),
            "total_score": dict(type="float"),
            "update_window_days": dict(type="float"),
            "version": dict(type="str"),
            "version_operator": dict(type="str", choices=["<", "<=", ">", ">=", "=="]),
        },
    ),
    "match": dict(
        type="list",
        elements="dict",
        options={
            "platform": dict(type="str", choices=["windows", "mac", "linux", "android", "ios", "chromeos"]),
        },
    ),
    "name": dict(type="str"),
    "schedule": dict(type="str"),
    "type": dict(
        type="str",
        choices=[
            "file",
            "application",
            "tanium",
            "gateway",
            "warp",
            "disk_encryption",
            "serial_number",
            "sentinelone",
            "carbonblack",
            "firewall",
            "os_version",
            "domain_joined",
            "client_certificate",
            "client_certificate_v2",
            "antivirus",
            "unique_client_id",
            "kolide",
            "tanium_s2s",
            "crowdstrike_s2s",
            "intune",
            "workspace_one",
            "sentinelone_s2s",
            "custom_s2s",
        ],
    ),
    "match_on": dict(type="list", elements="str", choices=["expiration", "name", "schedule", "type"], default=["name"]),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=PostureRule)


if __name__ == "__main__":
    main()
