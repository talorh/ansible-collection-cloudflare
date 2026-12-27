# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Manage custom lists, whose items Cloudflare changes in the background."""

from __future__ import annotations

import ipaddress
import json
import time

from ansible.module_utils.common.text.converters import to_text

from ansible_collections.talorh.cloudflare.plugins.module_utils.client import CloudflareError
from ansible_collections.talorh.cloudflare.plugins.module_utils.fields import is_empty, to_wire
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import Resource, ResourceError

ITEMS = "/accounts/{account_id}/rules/lists/{id}/items"
OPERATION = "/accounts/{account_id}/rules/lists/bulk_operations/{id}"
KINDS = ("ip", "asn", "hostname", "redirect")
ITEM_FIELDS = KINDS + ("comment",)
PENDING = "pending"


def network(text):
    """Return an address or range the way Cloudflare stores it."""
    try:
        found = ipaddress.ip_network(to_text(text), strict=False)
    except ValueError:
        return text
    return str(found.network_address) if found.num_addresses == 1 else str(found)


def tidy_item(item):
    """Return the parts of an item that a user can set, without empty ones and defaults."""
    out = dict((k, item[k]) for k in ITEM_FIELDS if not is_empty(item.get(k)))
    if "ip" in out:
        out["ip"] = network(out["ip"])
    for kind in ("hostname", "redirect"):
        if kind in out:
            out[kind] = dict((k, v) for k, v in out[kind].items() if not is_empty(v))
    if "redirect" in out:
        out["redirect"].setdefault("status_code", 301)
    return out


def item_key(item):
    """Return what makes an item unique in its list."""
    for kind, inner in (("ip", None), ("asn", None), ("hostname", "url_hostname"), ("redirect", "source_url")):
        if item.get(kind):
            return kind, to_text(item[kind] if inner is None else item[kind].get(inner))
    raise ResourceError("Every list item needs one of ip, asn, hostname or redirect.")


def frozen(items):
    return sorted(json.dumps(tidy_item(i), sort_keys=True) for i in items)


class BulkItems(Resource):
    """Requests that change list items, which Cloudflare finishes in the background."""

    ATTEMPTS = 60

    def change_items(self, method, list_id, body):
        """Send a change and wait for it to finish. An account can only run one at a time."""
        for attempt in range(self.ATTEMPTS):
            try:
                reply = self.client.result(method, self.path(ITEMS, list_id), body=body)
                break
            except CloudflareError as error:
                if PENDING not in error.message.lower() or attempt == self.ATTEMPTS - 1:
                    raise
                self.pause(attempt)
        operation = self.path(OPERATION, reply["operation_id"])
        for attempt in range(self.ATTEMPTS):
            state = self.client.result("GET", operation)
            if state.get("status") == "completed":
                return
            if state.get("status") == "failed":
                raise ResourceError("Cloudflare couldn't change the list items: %s" % state.get("error"))
            self.pause(attempt)
        raise ResourceError("Cloudflare is still changing the list items. Run the task again later to check.")

    def pause(self, attempt):
        getattr(self.client, "sleep", time.sleep)(min(1 + attempt, 10))

    def items(self, list_id):
        return self.client.paginate(self.path(ITEMS, list_id), {"per_page": 500})


class List(BulkItems):
    """A list and, when the user gives them, all of its items."""

    def wanted(self, current):
        desired = super().wanted(current)
        if "items" in desired and current is not None:
            current["items"] = [tidy_item(i) for i in self.items(current["id"])]
            if frozen(desired["items"]) == frozen(current["items"]):
                desired["items"] = current["items"]
        return desired

    def create(self, desired):
        changed, before, after = super().create(dict((k, v) for k, v in desired.items() if k != "items"))
        if desired.get("items"):
            if not self.check_mode:
                self.change_items("PUT", after["id"], desired["items"])
            after = dict(after, items=desired["items"])
        return changed, before, after

    def update(self, current, object_id, desired, changed):
        rest = [n for n in changed if n != "items"]
        plain = dict((k, v) for k, v in desired.items() if k != "items")
        after = current
        if rest:
            after = super().update(current, object_id, plain, rest)[2]
        if "items" in changed:
            if not self.check_mode:
                self.change_items("PUT", object_id, desired["items"])
            after = dict(after, items=desired["items"])
        return True, current, after


class ListItem(BulkItems):
    """One item of a list that other people or tools also change."""

    def prepare(self):
        if self.params.get("ip"):
            self.params["ip"] = network(self.params["ip"])

    def find(self):
        wanted = item_key(to_wire(self.fields, self.params))
        found = self.client.paginate(self.path(ITEMS, self.params["list_id"]), {"per_page": 500, "search": wanted[1]})
        return next((dict(tidy_item(i), id=i["id"]) for i in found if item_key(tidy_item(i)) == wanted), None)

    def present(self):
        current = self.existing()
        desired = tidy_item(to_wire(self.fields, self.params))
        if current is not None:
            if self.params.get("comment") is None and "comment" in current:
                desired["comment"] = current["comment"]
            if desired == tidy_item(current):
                return False, current, current
        if self.check_mode:
            return True, current, desired
        # Adding an item that is already there replaces it.
        self.change_items("POST", self.params["list_id"], [desired])
        return True, current, self.find() or desired

    def absent(self):
        current = self.existing()
        if current is None:
            return False, None, None
        if not self.check_mode:
            self.change_items("DELETE", self.params["list_id"], {"items": [{"id": current["id"]}]})
        return True, current, None
