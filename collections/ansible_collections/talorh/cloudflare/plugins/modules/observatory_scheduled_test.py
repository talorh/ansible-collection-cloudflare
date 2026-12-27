#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: observatory_scheduled_test
short_description: Manage Cloudflare scheduled speed tests
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Tests the speed of a page every day or every week.
extends_documentation_fragment:
  - talorh.cloudflare.auth
  - talorh.cloudflare.attributes
options:
  zone_id:
    description:
      - The ID or name of the zone.
      - If you leave it out, the module uses the E(CLOUDFLARE_ZONE_ID) environment variable.
    type: str
    required: true
  url:
    description:
      - The page to test, without V(https://).
    type: str
    required: true
  frequency:
    description:
      - How often to run the test. The plan decides which you can use.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - DAILY
      - WEEKLY
  region:
    description:
      - Where to run the test from.
      - Cloudflare uses V(us-central1) if you never set it.
    type: str
    choices:
      - asia-east1
      - asia-northeast1
      - asia-northeast2
      - asia-south1
      - asia-southeast1
      - australia-southeast1
      - europe-north1
      - europe-southwest1
      - europe-west1
      - europe-west2
      - europe-west3
      - europe-west4
      - europe-west8
      - europe-west9
      - me-west1
      - southamerica-east1
      - us-central1
      - us-east1
      - us-east4
      - us-south1
      - us-west1
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
  state:
    description:
      - Whether the scheduled speed test should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Zone Settings Write) permission.
seealso:
  - name: Cloudflare documentation for scheduled speed tests
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/speed/observatory/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Test the home page every week from Sydney
  talorh.cloudflare.observatory_scheduled_test:
    zone_id: example.com
    url: www.example.com/
    region: australia-southeast1
    frequency: WEEKLY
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
    frequency:
      description:
        - How often to run the test. The plan decides which you can use.
      returned: when Cloudflare returns it
      type: str
    schedule:
      description:
        - The test schedule.
      returned: when Cloudflare returns it
      type: dict
      contains:
        frequency:
          description:
            - The frequency of the test.
          returned: when Cloudflare returns it
          type: str
        region:
          description:
            - A test region.
          returned: when Cloudflare returns it
          type: str
        url:
          description:
            - A URL.
          returned: when Cloudflare returns it
          type: str
    test:
      description:
        - The test.
      returned: when Cloudflare returns it
      type: dict
      contains:
        date:
          description:
            - The date.
          returned: when Cloudflare returns it
          type: str
        desktop_report:
          description:
            - The Lighthouse report.
          returned: when Cloudflare returns it
          type: dict
          contains:
            cls:
              description:
                - Cumulative Layout Shift.
              returned: when Cloudflare returns it
              type: float
            device_type:
              description:
                - The type of device.
              returned: when Cloudflare returns it
              type: str
            error:
              description:
                - The error.
              returned: when Cloudflare returns it
              type: dict
              contains:
                code:
                  description:
                    - The error code of the Lighthouse result.
                  returned: when Cloudflare returns it
                  type: str
                detail:
                  description:
                    - Detailed error message.
                  returned: when Cloudflare returns it
                  type: str
                final_displayed_url:
                  description:
                    - The final URL displayed to the user.
                  returned: when Cloudflare returns it
                  type: str
            fcp:
              description:
                - First Contentful Paint.
              returned: when Cloudflare returns it
              type: float
            json_report_url:
              description:
                - The URL to the full Lighthouse JSON report.
              returned: when Cloudflare returns it
              type: str
            lcp:
              description:
                - Largest Contentful Paint.
              returned: when Cloudflare returns it
              type: float
            performance_score:
              description:
                - The Lighthouse performance score.
              returned: when Cloudflare returns it
              type: float
            si:
              description:
                - Speed Index.
              returned: when Cloudflare returns it
              type: float
            state:
              description:
                - The state of the Lighthouse report.
              returned: when Cloudflare returns it
              type: str
            tbt:
              description:
                - Total Blocking Time.
              returned: when Cloudflare returns it
              type: float
            ttfb:
              description:
                - Time To First Byte.
              returned: when Cloudflare returns it
              type: float
            tti:
              description:
                - Time To Interactive.
              returned: when Cloudflare returns it
              type: float
        id:
          description:
            - UUID.
          returned: when Cloudflare returns it
          type: str
        mobile_report:
          description:
            - The Lighthouse report.
          returned: when Cloudflare returns it
          type: dict
          contains:
            cls:
              description:
                - Cumulative Layout Shift.
              returned: when Cloudflare returns it
              type: float
            device_type:
              description:
                - The type of device.
              returned: when Cloudflare returns it
              type: str
            error:
              description:
                - The error.
              returned: when Cloudflare returns it
              type: dict
              contains:
                code:
                  description:
                    - The error code of the Lighthouse result.
                  returned: when Cloudflare returns it
                  type: str
                detail:
                  description:
                    - Detailed error message.
                  returned: when Cloudflare returns it
                  type: str
                final_displayed_url:
                  description:
                    - The final URL displayed to the user.
                  returned: when Cloudflare returns it
                  type: str
            fcp:
              description:
                - First Contentful Paint.
              returned: when Cloudflare returns it
              type: float
            json_report_url:
              description:
                - The URL to the full Lighthouse JSON report.
              returned: when Cloudflare returns it
              type: str
            lcp:
              description:
                - Largest Contentful Paint.
              returned: when Cloudflare returns it
              type: float
            performance_score:
              description:
                - The Lighthouse performance score.
              returned: when Cloudflare returns it
              type: float
            si:
              description:
                - Speed Index.
              returned: when Cloudflare returns it
              type: float
            state:
              description:
                - The state of the Lighthouse report.
              returned: when Cloudflare returns it
              type: str
            tbt:
              description:
                - Total Blocking Time.
              returned: when Cloudflare returns it
              type: float
            ttfb:
              description:
                - Time To First Byte.
              returned: when Cloudflare returns it
              type: float
            tti:
              description:
                - Time To Interactive.
              returned: when Cloudflare returns it
              type: float
        region:
          description:
            - A test region with a label.
          returned: when Cloudflare returns it
          type: dict
          contains:
            label:
              description:
                - The label.
              returned: when Cloudflare returns it
              type: str
            value:
              description:
                - A test region.
              returned: when Cloudflare returns it
              type: str
        schedule_frequency:
          description:
            - The frequency of the test.
          returned: when Cloudflare returns it
          type: str
        url:
          description:
            - A URL.
          returned: when Cloudflare returns it
          type: str
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.delivery import SpeedTest
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "observatory_scheduled_test",
    "fields": {"frequency": {"nocase": True}},
    "create": ["POST", "/zones/{zone_id}/speed_api/schedule/{url}"],
    "read": ["GET", "/zones/{zone_id}/speed_api/schedule/{url}"],
    "delete": ["DELETE", "/zones/{zone_id}/speed_api/schedule/{url}"],
    "immutable": ["frequency"],
    "path_query": {"region": "region"},
}

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "url": dict(type="str", required=True),
    "frequency": dict(type="str", choices=["DAILY", "WEEKLY"]),
    "region": dict(
        type="str",
        choices=[
            "asia-east1",
            "asia-northeast1",
            "asia-northeast2",
            "asia-south1",
            "asia-southeast1",
            "australia-southeast1",
            "europe-north1",
            "europe-southwest1",
            "europe-west1",
            "europe-west2",
            "europe-west3",
            "europe-west4",
            "europe-west8",
            "europe-west9",
            "me-west1",
            "southamerica-east1",
            "us-central1",
            "us-east1",
            "us-east4",
            "us-south1",
            "us-west1",
        ],
    ),
    "recreate": dict(type="bool", default=False),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=SpeedTest)


if __name__ == "__main__":
    main()
