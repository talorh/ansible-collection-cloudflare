# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Security resources whose requests need more than the shared engine does."""

from __future__ import annotations

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import Resource

ALL = "*"
CACHE_KEY = {
    "cookie": {"include": [], "check_presence": []},
    "header": {"include": [], "exclude": [], "check_presence": []},
    "host": {"resolved": False},
    "query_string": {"include": [], "exclude": []},
    "user": {"geo": False, "device_type": False, "lang": False},
}


class AccessRule(Resource):
    """An IP Access rule. A zone's list also has the rules it inherits from its account, which it can't change."""

    def usable(self, found):
        scope = found.get("scope") if isinstance(found, dict) else None
        if self.params.get("zone_id") and (scope or {}).get("type", "zone") != "zone":
            return None
        return super().usable(found)


class PageRule(Resource):
    """A Page Rule. The API takes its target and actions as lists of tagged objects."""

    def tidy(self, body):
        targets = body.pop("targets", None) or []
        actions = body.get("actions") or []
        body["target"] = targets[0]["constraint"]["value"] if targets else None
        body["actions"] = dict((a["id"], _decode(a.get("value", True))) for a in actions)
        return body

    def call(self, action, object_id=None, body=None):
        if body and "target" in body:
            body = dict(body)
            constraint = {"operator": "matches", "value": body.pop("target")}
            body["targets"] = [{"target": "url", "constraint": constraint}]
        if body and "actions" in body:
            body["actions"] = [_encode(n, v) for n, v in body["actions"].items() if v is not False]
        return super().call(action, object_id, body)


def _encode(name, value):
    if value is True:
        return {"id": name}
    if name == "cache_key_fields":
        value = dict((part, dict(default, **value.get(part) or {})) for part, default in CACHE_KEY.items())
        value["query_string"] = dict((k, ALL if v == [ALL] else v) for k, v in value["query_string"].items())
    return {"id": name, "value": value}


def _decode(value):
    query = value.get("query_string") if isinstance(value, dict) else None
    if isinstance(query, dict):
        value["query_string"] = dict((k, [ALL] if v == ALL else v) for k, v in query.items())
    return value


class ListedByPost(Resource):
    """A Cloudforce One object. Its API lists objects with a POST that says which page to return."""

    PAGE_SIZE = 50

    def all(self, query=None):
        path, page, out = self.path(self.definition["list"]), 1, []
        while True:
            found = self.client.result("POST", path, body={"page": page, "per_page": self.PAGE_SIZE})
            found = found if isinstance(found, list) else []
            out += [item for item in map(self.usable, found) if item is not None]
            if len(found) < self.PAGE_SIZE:
                return out
            page += 1
