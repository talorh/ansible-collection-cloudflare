# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Zero Trust data protection: DLP, CASB integrations and risk scoring."""

from __future__ import annotations

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import HOLE, Resource, ResourceError

SCOPE_NAMES = ("scope", "account_id", "zone_id")


class BuiltIn(Resource):
    """Something Cloudflare provides, which can be changed but not created. Its name works as well as its ID."""

    def as_named(self, body):
        return {"name": body.get("name")}

    def prepare(self):
        option = next(name for name in HOLE.findall(self.definition["read"][1]) if name not in SCOPE_NAMES)
        name = self.params.get("name")
        if self.params.get(option):
            return
        if not name:
            raise ResourceError("Set name or %s to say which %s you mean." % (option, self.label))
        found = [item for item in self.all() if item.get("name") == name]
        if len(found) != 1:
            raise ResourceError(
                "%s called %r. Set %s instead."
                % ("There is no %s" % self.label if not found else "%d of them are" % len(found), name, option)
            )
        self.params[option] = self.identify(found[0])


class PredefinedProfile(BuiltIn):
    """A DLP profile that Cloudflare provides, with the detections to turn on given by name or ID."""

    def tidy(self, body):
        if "confidence_threshold" in body and not body["confidence_threshold"]:
            return dict(body, confidence_threshold="low")  # what DLP uses until somebody chooses
        return body

    def wanted(self, current):
        desired = super().wanted(current)
        if desired.get("enabled_entries"):
            entries = (current or {}).get("entries") or []
            ids = dict((entry["name"], entry["id"]) for entry in entries)
            known = set(ids.values())
            unknown = [e for e in desired["enabled_entries"] if e not in ids and e not in known]
            if unknown:
                raise ResourceError(
                    "This profile has no detection called %s. It has: %s."
                    % (", ".join(unknown), ", ".join(sorted(ids)) or "none")
                )
            desired["enabled_entries"] = [ids.get(entry, entry) for entry in desired["enabled_entries"]]
        return desired


class CustomProfile(Resource):
    """A DLP profile of your own. Cloudflare returns its detections in full."""

    def tidy(self, body):
        if not body.get("shared_entries"):
            return body
        entries = [
            dict(entry_id=e.get("id") or e.get("entry_id"), enabled=e.get("enabled"), entry_type=e.get("type"))
            for e in body["shared_entries"]
        ]
        return dict(body, shared_entries=entries)


class RiskBehaviors(Resource):
    """The behaviours that raise a user's risk score. Only the ones that are given are compared and sent."""

    def wanted(self, current):
        desired = super().wanted(current)
        there = (current or {}).get("behaviors") or {}
        unknown = sorted(set(desired.get("behaviors") or {}) - set(there))
        if unknown:
            # Cloudflare ignores these without saying so.
            raise ResourceError(
                "Your account has no risk behaviour called %s. It has: %s."
                % (", ".join(unknown), ", ".join(sorted(there)) or "none")
            )
        return desired

    def changes(self, desired, current):
        there = current.get("behaviors") or {}
        given = dict((name, there[name]) for name in desired.get("behaviors") or {})
        return super().changes(desired, dict(current, behaviors=given))


class CasbIntegration(Resource):
    """A connection to a SaaS service. The options name the service and the way to sign in, as Terraform does."""

    VENDORS = ("anthropic", "aws", "box", "google_cloud_platform", "google_workspace", "openai")

    def prepare(self):
        chosen = self.chosen(self.params)
        if len(chosen) > 1:
            raise ResourceError(
                "Set one service with one way to sign in, not %d: %s."
                % (len(chosen), ", ".join("%s.%s" % pair[:2] for pair in chosen))
            )

    def chosen(self, options):
        return [
            (vendor, method, values)
            for vendor in self.VENDORS
            for method, values in (options.get(vendor) or {}).items()
            if values is not None
        ]

    def tidy(self, body):
        use_cases = [u.get("id") or u.get("name") if isinstance(u, dict) else u for u in body.get("use_cases") or []]
        return dict(body, paused=body.get("is_paused"), use_cases=use_cases)

    def create(self, desired):
        if not self.chosen(desired):
            raise ResourceError("This integration doesn't exist yet. Set %s to create it." % " or ".join(self.VENDORS))
        return super().create(desired)

    def call(self, action, object_id=None, body=None):
        if action not in ("create", "update"):
            return super().call(action, object_id, body)
        paused = body.get("paused")
        sent = dict((k, v) for k, v in body.items() if k != "paused" and k not in self.VENDORS)
        for vendor, method, values in self.chosen(body):
            sent["credentials"] = dict((k, v) for k, v in values.items() if v is not None)
            if action == "create":
                sent.update(application=vendor.upper(), auth_method=method)
        reply = super().call(action, object_id, sent) if sent else None
        object_id = object_id or self.identify(reply)
        if paused is not None and (reply is None or reply.get("is_paused") != paused):
            path = self.path(self.definition["read"][1], object_id) + ("/pause" if paused else "/resume")
            reply = self.client.result("POST", path)
        return reply
