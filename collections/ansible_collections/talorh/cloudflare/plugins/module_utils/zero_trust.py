"""Zero Trust: tunnels, Gateway lists and certificates, and device posture rules."""

from __future__ import annotations

from ansible_collections.talorh.cloudflare.plugins.module_utils.fields import as_seconds
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import Resource, ResourceError

NAME_ONLY_RULES = ("gateway", "warp", "tanium")


class TunnelRoute(Resource):
    """A route to a private network. The same network can have a route in each virtual network."""

    NETWORKS = "/accounts/{account_id}/teamnet/virtual_networks"

    def prepare(self):
        """Name the default virtual network when the user leaves it out, as Cloudflare does for a new route.

        Without it the module would take a route for the same network in any other virtual network for the user's,
        and change or delete it.
        """
        given = self.params.get("id") or self.params.get("virtual_network_id")
        if given or "virtual_network_id" not in self.match_options():
            return
        found = self.client.paginate(self.path(self.NETWORKS), {"is_default": True, "is_deleted": False})
        ids = [n["id"] for n in found if n.get("is_default_network") and not n.get("deleted_at")]
        if len(ids) != 1:
            raise ResourceError("Set virtual_network_id. The account's default virtual network can't be found.")
        self.params["virtual_network_id"] = ids[0]


class Tunnel(Resource):
    """A tunnel, and the token that its connector starts with."""

    def tidy(self, body):
        metadata = body.get("metadata")
        if isinstance(metadata, dict) and "ha" in metadata:
            return dict(body, ha=metadata["ha"])
        return body

    def present(self):
        changed, before, after = super().present()
        tunnel_id = self.identify(after) if after else None
        if self.params.get("include_token") and tunnel_id:
            path = self.path(self.definition["read"][1], tunnel_id) + "/token"
            after = dict(after, token=self.client.result("GET", path))
        return changed, before, after


class GatewayList(Resource):
    """A list of values. An update replaces every item, so all of them have to be read first."""

    def find(self):
        current = super().find()
        return None if current is None else self.complete(current)

    def complete(self, body):
        path = self.path(self.definition["read"][1], self.identify(body)) + "/items"
        return dict(body, items=list(self.client.paginate(path)))


class GatewayCertificate(Resource):
    """A certificate that Gateway makes to inspect traffic. It has no name, so without an ID the newest one counts."""

    IN_USE = ("available", "pending_deployment")

    def find(self):
        if self.params.get("id"):
            return self.get(self.params["id"])
        if self.params["state"] == "absent":
            raise ResourceError("Set id to say which certificate to delete.")
        made = [
            c
            for c in self.client.paginate(self.path(self.definition["list"]))
            if c.get("type") == "gateway_managed" and c.get("binding_status") != "pending_deletion"
        ]
        return max(made, key=lambda c: c.get("created_at") or "") if made else None

    def present(self):
        current = self.existing()
        if current is None:
            if self.params.get("id"):
                raise ResourceError("There is no certificate with the ID %s." % self.params["id"])
            _changed, _before, after = self.create(self.wanted(None))
            changed = True
        else:
            after, changed = current, False
        activate = self.params.get("activate")
        active = after.get("binding_status") in self.IN_USE
        if activate is None or activate == active:
            return changed, current, after
        if self.check_mode:
            return True, current, dict(after, binding_status="available" if activate else "inactive")
        path = self.path(self.definition["read"][1], self.identify(after))
        self.client.result("POST", path + ("/activate" if activate else "/deactivate"), body={})
        return True, current, self.get(self.identify(after))


class DexTest(Resource):
    """A Digital Experience Monitoring test. Its interval must have hours, minutes and seconds, as in 0h30m0s."""

    def wanted(self, current):
        desired = super().wanted(current)
        seconds = as_seconds(desired.get("interval") or "")
        if seconds is not None:
            minutes, seconds = divmod(int(seconds), 60)
            desired["interval"] = "%dh%dm%ds" % (minutes // 60, minutes % 60, seconds)
        return desired


class PostureRule(Resource):
    """A device posture rule. Cloudflare only returns the name and type of a few kinds."""

    def tidy(self, body):
        if body.get("type") not in NAME_ONLY_RULES:
            return body
        return dict((k, v) for k, v in body.items() if k in ("id", "type", "name"))

    def wanted(self, current):
        desired = super().wanted(current)
        if current is not None and current.get("type") in NAME_ONLY_RULES:
            return dict((k, v) for k, v in desired.items() if k in ("type", "name"))
        return desired
