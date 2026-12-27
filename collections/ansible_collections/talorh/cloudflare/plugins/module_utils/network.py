# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Address maps, tunnels and static routes, whose requests don't follow the usual pattern."""

from __future__ import annotations

from ansible_collections.talorh.cloudflare.plugins.module_utils.client import CloudflareError, quote_segment
from ansible_collections.talorh.cloudflare.plugins.module_utils.fields import as_address
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import Resource, ResourceError


class MagicResource(Resource):
    """A tunnel or route. Reads and updates wrap the object in a key of its own, such as modified_route."""

    def usable(self, found):
        if isinstance(found, dict) and self.id_field not in found:
            inner = [v for k, v in found.items() if isinstance(v, dict) and k.endswith(("_tunnel", "route"))]
            found = inner[0] if inner else found
        return super().usable(found)


class Appliance(Resource):
    """A Cloudflare One Appliance, known by its hardware, or by its note when it is virtual and has none."""

    def matches(self):
        device = dict((k, v) for k, v in (self.params.get("device") or {}).items() if k != "provision_license" and v)
        if device:
            return [i for i in self.all() if all((i.get("device") or {}).get(k) == v for k, v in device.items())]
        if self.params.get("notes"):
            return [i for i in self.all() if i.get("notes") == self.params["notes"]]
        raise ResourceError(
            "Set device.serial_number, device.id, or notes so the module can tell which appliance you mean."
        )

    def wanted(self, current):
        desired = super().wanted(current)
        if current is not None:
            # The hardware can't change, and asking for a licence again would stop the old one working.
            desired.pop("device", None)
        return desired


class AddressMap(Resource):
    """An address map. Its addresses and members can only be changed one at a time once it exists."""

    PATHS = {"zone": "zones", "account": "accounts"}

    def tidy(self, body):
        addresses = [i["ip"] if isinstance(i, dict) else i for i in body.get("ips") or []]
        members = [{"kind": m.get("kind"), "identifier": m.get("identifier")} for m in body.get("memberships") or []]
        return dict(body, ips=addresses, memberships=members)

    def update(self, current, object_id, desired, changed):
        if self.check_mode:
            return super().update(current, object_id, desired, changed)
        plain = [name for name in changed if name not in ("ips", "memberships")]
        if plain:
            self.call("update", object_id, dict((name, desired[name]) for name in plain))
        # A map needs an address before it can have members, and keeps its last one until they are gone.
        added, removed = self.compare("ips", current, desired, same_address)
        joined, left = self.compare("memberships", current, desired, same_member)
        for address in added:
            self.change("PUT", object_id, "ips", address)
        for member in joined:
            self.change("PUT", object_id, self.PATHS[member["kind"]], member["identifier"])
        for member in left:
            self.change("DELETE", object_id, self.PATHS[member["kind"]], member["identifier"])
        for address in removed:
            self.change("DELETE", object_id, "ips", address)
        return True, current, self.get(object_id)

    @staticmethod
    def compare(name, current, desired, key):
        """Return the items to add and the items to remove."""
        if name not in desired:
            return [], []
        old = dict((key(i), i) for i in current.get(name) or [])
        new = dict((key(i), i) for i in desired[name] or [])
        return [new[k] for k in new if k not in old], [old[k] for k in old if k not in new]

    def change(self, method, object_id, kind, name):
        path = "%s/%s/%s" % (self.path(self.definition["read"][1], object_id), kind, quote_segment(name))
        try:
            self.client.result(method, path)
        except CloudflareError as error:
            if not (method == "DELETE" and error.status == 404):
                raise


def same_address(text):
    return str(as_address(text) or text)


def same_member(member):
    return member["kind"], member["identifier"].lower()
