# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Cloudflare Access: applications, certificates, service tokens and MCP portals."""

from __future__ import annotations

from ansible_collections.talorh.cloudflare.plugins.module_utils.client import CloudflareError
from ansible_collections.talorh.cloudflare.plugins.module_utils.fields import merge, writable
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import Resource

ADDRESS_OPTIONS = ("domain", "self_hosted_domains", "destinations")
DELETE_TRIES = 6


class Application(Resource):
    """An Access application."""

    def tidy(self, body):
        """Reduce a reusable policy to its ID, because Cloudflare returns all of it and it is managed on its own."""
        policies = body.get("policies")
        if not isinstance(policies, list):
            return body
        self.inline = [p for p in policies if not p.get("reusable")]
        short = []
        for policy in policies:
            if policy.get("reusable"):
                short.append({"id": policy.get("id"), "precedence": policy.get("precedence")})
            else:
                short.append(dict((k, v) for k, v in policy.items() if k != "id"))
        return dict(body, policies=short)

    def wanted(self, current):
        desired = super().wanted(current)
        for number, policy in enumerate(desired.get("policies") or [], start=1):
            policy.setdefault("precedence", number)
        return desired

    def update(self, current, object_id, desired, changed):
        if self.check_mode:
            return super().update(current, object_id, desired, changed)
        body = merge(self.fields, writable(self.fields, current), desired)
        if any(name in desired for name in ADDRESS_OPTIONS):
            # These describe the same thing. One that is left out still has the old address, and would win.
            body = dict((k, v) for k, v in body.items() if k not in ADDRESS_OPTIONS or k in desired)
        if "policies" not in desired and body.get("policies"):
            # Send an application's own policies back with their IDs, or Cloudflare replaces them with copies.
            own = dict((p.get("precedence"), p.get("id")) for p in getattr(self, "inline", []))
            body["policies"] = [
                dict(p, id=own[p.get("precedence")]) if p.get("precedence") in own else p for p in body["policies"]
            ]
        return True, current, self.settle(self.call("update", object_id, body), body, object_id)


class CustomPage(Resource):
    """A page that Access shows. Cloudflare returns contract_version 0 for a page without one, and won't take it back."""

    def tidy(self, body):
        return dict((k, v) for k, v in body.items() if k != "contract_version" or v)


class MtlsCertificate(Resource):
    """A CA certificate. Cloudflare only deletes one that no hostname uses, and takes a moment to notice."""

    def call(self, action, object_id=None, body=None):
        if action != "delete":
            return super().call(action, object_id, body)
        current = self.get(object_id) or {}
        if current.get("associated_hostnames"):
            super().call("update", object_id, {"name": current.get("name"), "associated_hostnames": []})
        for attempt in range(DELETE_TRIES):
            try:
                return super().call(action, object_id, body)
            except CloudflareError as error:
                if attempt == DELETE_TRIES - 1 or error.status not in (400, 409):
                    raise
                self.client.sleep(2**attempt)


class HostnameSettings(Resource):
    """The mTLS settings of every hostname, which the API returns as a bare list."""

    def usable(self, found):
        return {"settings": found or []} if isinstance(found, list) or found is None else super().usable(found)


class ServiceToken(Resource):
    """A service token, whose secret can be replaced."""

    def present(self):
        changed, before, after = super().present()
        if not self.params.get("rotate") or before is None:
            return changed, before, after
        if self.check_mode:
            return True, before, after
        until = self.params.get("previous_client_secret_expires_at")
        body = {"previous_client_secret_expires_at": until} if until else {}
        path = self.path(self.definition["read"][1], self.identify(before)) + "/rotate"
        return True, before, dict(after, **self.client.result("POST", path, body=body))


class McpPortal(Resource):
    """A portal for MCP servers. Cloudflare mixes each server's own settings into the portal's when it returns them."""

    def tidy(self, body):
        servers = []
        for server in body.get("servers") or []:
            servers.append(
                {
                    "server_id": server.get("server_id") or server.get("id"),
                    "default_disabled": server.get("default_disabled"),
                    "on_behalf": server.get("on_behalf"),
                    "updated_tools": self.overrides(server.get("updated_tools")),
                    "updated_prompts": self.overrides(server.get("updated_prompts")),
                }
            )
        return dict(body, servers=servers)

    @staticmethod
    def overrides(items):
        """Return the changes that belong to the portal, under the names they are written with."""
        out = []
        for item in items or []:
            own = {"name": item["name"]}
            for name in ("enabled", "alias", "description"):
                if item.get("portal_" + name) is not None:
                    own[name] = item["portal_" + name]
            if len(own) > 1:
                out.append(own)
        return out
