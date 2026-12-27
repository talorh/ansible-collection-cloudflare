# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Zones, members and API tokens, whose requests need more than the shared engine does."""

from __future__ import annotations

import uuid

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import Resource, ResourceError


class Account(Resource):
    """An account. Creating a standalone one needs a key that stops a retry from making two."""

    def headers(self):
        extra = {"Idempotency-Key": str(uuid.uuid4())} if self.params.get("standalone") else {}
        return dict(super().headers(), **extra)


class Zone(Resource):
    """A zone, which names its account in the request body."""

    def create(self, desired):
        return super().create(dict(desired, account={"id": self.params["account_id"]}))


class ZoneHold(Resource):
    """A zone hold, which takes include_subdomains in the query when it is created."""

    def create(self, desired):
        if not self.check_mode:
            include = str(bool(desired.get("include_subdomains"))).lower()
            path = self.path(self.definition["create"][1])
            created = self.client.result("POST", path, query={"include_subdomains": include})
            if not desired.get("hold_after"):
                return True, None, created
            self.call("update", body={"hold_after": desired["hold_after"]})
        return True, None, self.settle(None, desired)


class PolicyHolder(Resource):
    """An object whose policies can name their groups, because the IDs mean nothing to a reader."""

    GROUPS = {}

    def prepare(self):
        known = {}
        for policy in self.params.get("policies") or []:
            for option, path in self.GROUPS.items():
                for group in policy.get(option) or []:
                    if not group.get("id"):
                        group["id"] = self.look_up(known, path, option, group.get("name"))

    def look_up(self, known, path, option, name):
        """Return the ID of the group with this name."""
        label = option.replace("_", " ").rstrip("s")
        if not name:
            raise ResourceError("Every %s in policies needs an id or a name." % label)
        if path not in known:
            known[path] = [i for i in self.client.paginate(self.path(path)) if isinstance(i, dict)]
        found = [i["id"] for i in known[path] if (i.get("name") or "").lower() == name.lower()]
        if len(found) != 1:
            raise ResourceError(
                "Found %d %ss named %r. Check the spelling, or give the id." % (len(found), label, name)
            )
        return found[0]


class Member(PolicyHolder):
    """A person in an account. Roles can be names, and an update sends them as objects."""

    GROUPS = {
        "permission_groups": "/accounts/{account_id}/iam/permission_groups",
        "resource_groups": "/accounts/{account_id}/iam/resource_groups",
    }

    def prepare(self):
        super().prepare()
        known = {}
        self.params["roles"] = self.params.get("roles") and [
            r if _is_id(r) else self.look_up(known, "/accounts/{account_id}/roles", "roles", r)
            for r in self.params["roles"]
        ]

    def call(self, action, object_id=None, body=None):
        if action == "update" and body:
            body = dict(body)
            if self.params.get("policies") is not None:
                body.pop("roles", None)
            else:
                body.pop("policies", None)
                body["roles"] = [{"id": r} for r in body.get("roles") or []]
        return super().call(action, object_id, body)


class UserGroup(PolicyHolder):
    """A group of members that share policies."""

    GROUPS = Member.GROUPS


class AccountToken(PolicyHolder):
    """An API token that belongs to an account."""

    GROUPS = {"permission_groups": "/accounts/{account_id}/tokens/permission_groups"}


class UserToken(PolicyHolder):
    """An API token that belongs to the user who creates it."""

    GROUPS = {"permission_groups": "/user/tokens/permission_groups"}


def _is_id(text):
    return len(text) == 32 and all(c in "0123456789abcdef" for c in text)
