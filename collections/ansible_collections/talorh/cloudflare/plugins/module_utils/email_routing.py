# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
"""The DNS records that Email Routing needs."""

from __future__ import annotations

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import Resource


class RoutingDns(Resource):
    """The mail records of a zone or subdomain.

    The API lists the records Email Routing needs whether or not they exist, so this looks them up in the zone's DNS.
    """

    def find(self):
        name = self.params.get("name")
        needed = self.client.result("GET", self.path(self.definition["read"][1]), query={"subdomain": name}) or []
        needed = [r for r in needed if r.get("type") == "MX"]
        if not needed:
            return None
        query = {"type": "MX", "name": needed[0]["name"]}
        there = set(_mail_server(r) for r in self.client.paginate(self.path("/zones/{zone_id}/dns_records"), query))
        if not set(map(_mail_server, needed)) <= there:
            return None
        return {"name": name or needed[0]["name"], "records": needed}

    def get(self, object_id):
        return self.find()

    def call(self, action, object_id=None, body=None):
        given = self.params.get("name")
        super().call(action, object_id, {"name": given} if given else None)
        return self.find() if action == "create" else None


def _mail_server(record):
    return (record.get("content") or "").lower().rstrip(".")
