# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Manage rulesets: WAF rules, redirects, cache rules and everything else that runs on the Ruleset Engine."""

from __future__ import annotations

from ansible_collections.talorh.cloudflare.plugins.module_utils.fields import same, writable
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import Resource, ResourceError

ENTRY_POINTS = {"zone_id": "zone", "account_id": "root"}


class Ruleset(Resource):
    """A ruleset and its rules.

    A zone has one ruleset of kind zone for each phase, and an account has one of kind root. Cloudflare may have
    created it already, so those are found by phase alone. Other kinds are found by name.
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.dry_run = False

    def prepare(self):
        if not self.params.get("kind"):
            self.params["kind"] = next(kind for option, kind in ENTRY_POINTS.items() if self.params.get(option))
        if self.params.get("keep_other_rules") and not all(r.get("ref") for r in self.params.get("rules") or []):
            raise ResourceError("With keep_other_rules, every rule needs a ref so the module can find it again.")

    @property
    def is_entry_point(self):
        return self.params["kind"] in ENTRY_POINTS.values()

    def matches(self):
        given = ("kind", "phase") if self.is_entry_point else ("kind", "phase", "name")
        missing = [n for n in given if not self.params.get(n)]
        if missing:
            raise ResourceError("Set id, or %s, so the module can tell which ruleset you mean." % " and ".join(missing))
        return [i for i in self.all() if all(i.get(n) == self.params[n] for n in given)]

    def tidy(self, body):
        """Return query string lists the way they are sent."""
        for rule in body.get("rules") or []:
            key = ((rule.get("action_parameters") or {}).get("cache_key") or {}).get("custom_key") or {}
            query = key.get("query_string") or {}
            for part in ("include", "exclude"):
                if query.get(part) == "*" or (part == "include" and query.get(part) == ["*"]):
                    query[part] = {"all": True}
                elif isinstance(query.get(part), list):
                    query[part] = {"list": query[part]}
        return body

    def query(self, reading=False):
        return dict(super().query(reading), **({"dry_run": "true"} if self.dry_run else {}))

    def wanted(self, current):
        desired = super().wanted(current)
        if self.is_entry_point:
            if current:
                # Cloudflare names these itself, and the name can't be changed.
                desired.pop("name", None)
            else:
                desired.setdefault("name", "default")
        there = (current or {}).get("rules") or []
        if "rules" not in desired:
            if there:
                desired["rules"] = [self.sendable(rule) for rule in there]
            return desired
        rules = with_ids(self.fields["rules"], desired["rules"], there)
        desired["rules"] = self.merged(rules, there) if self.params.get("keep_other_rules") else rules
        return desired

    def sendable(self, rule):
        """Return an existing rule with the ID that lets it keep its history."""
        return dict(writable(self.fields["rules"]["fields"], rule), id=rule["id"])

    def merged(self, rules, there):
        """Put the user's rules over the ones with the same ref, and any new ones at the end."""
        by_ref = dict((rule["ref"], rule) for rule in rules)
        known = [rule.get("ref") for rule in there]
        return [by_ref.get(rule.get("ref")) or self.sendable(rule) for rule in there] + [
            rule for rule in rules if rule["ref"] not in known
        ]

    def preview(self, action, object_id, body):
        if not self.params.get("validate_rules"):
            return
        self.dry_run = True
        try:
            self.call(action, object_id, body)
        finally:
            self.dry_run = False

    def absent(self):
        if not self.params.get("keep_other_rules"):
            return super().absent()
        current = self.existing()
        there = (current or {}).get("rules") or []
        going = [rule["ref"] for rule in self.params.get("rules") or []]
        left = [self.sendable(rule) for rule in there if rule.get("ref") not in going]
        if len(left) == len(there):
            return False, current, current
        return self.update(current, self.identify(current), {"rules": left}, ["rules"])


def with_ids(field, rules, there):
    """Give each rule the ID of the existing rule it replaces, so its ID and analytics carry on."""
    member = dict((k, v) for k, v in field.items() if k != "unordered")
    tests = (
        lambda new, old: new.get("ref") and new["ref"] == old.get("ref"),
        lambda new, old: same(member, new, old, True),
        lambda new, old: new.get("description") and new["description"] == old.get("description"),
        lambda new, old: new.get("expression") == old.get("expression") and new.get("action") == old.get("action"),
    )
    left, found = list(there), {}
    for test in tests:
        for index, rule in enumerate(rules):
            old = next((o for o in left if index not in found and test(rule, o)), None)
            if old is not None:
                found[index] = old["id"]
                left.remove(old)
    return [dict(rule, id=found[i]) if i in found else rule for i, rule in enumerate(rules)]
