# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Find DNS records by short or full name."""

from __future__ import annotations

from ansible_collections.talorh.cloudflare.plugins.module_utils.client import CloudflareError
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import Resource


def full_name(name, zone):
    """Return a record's full name: www and @ in example.com become www.example.com and example.com."""
    name = name.rstrip(".")
    if name == "@":
        return zone
    lower, end = name.lower(), zone.lower()
    return name if lower == end or lower.endswith("." + end) else "%s.%s" % (name, zone)


class DnsRecord(Resource):
    """A DNS record, which Cloudflare always returns with its full name."""

    def find(self):
        found = super().find()
        if found is not None or self.params.get("id") or not self.params.get("name"):
            return found
        try:
            zone = self.client.result("GET", self.path("/zones/{zone_id}")).get("name")
        except CloudflareError as error:
            if error.status != 403:
                raise
            return None
        name = full_name(self.params["name"], zone or "")
        if not zone or name == self.params["name"]:
            return None
        self.params["name"] = name
        return super().find()
