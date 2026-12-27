"""Find DNS records by short or full name, and apply many of them at once."""

from __future__ import annotations

import json
import traceback

from ansible.module_utils.basic import AnsibleModule

from ansible_collections.talorh.cloudflare.plugins.module_utils.client import (
    CloudflareClient,
    CloudflareError,
    auth_argument_spec,
)
from ansible_collections.talorh.cloudflare.plugins.module_utils.fields import from_wire, to_wire
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    CLOUDFLARE_ID,
    Resource,
    ResourceError,
    unexpected,
)

RECORDS = "/zones/%s/dns_records"
PAGE = 5000
CHUNK = 200  # the most changes a Free zone takes in one request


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
            zone = (self.client.result("GET", self.path("/zones/{zone_id}")) or {}).get("name")
        except CloudflareError as error:
            if error.status != 403:
                raise
            return None
        name = full_name(self.params["name"], zone or "")
        if not zone or name == self.params["name"]:
            return None
        self.params["name"] = name
        return super().find()


class Book:
    """The records a zone has now, and the changes that are planned for it."""

    def __init__(self, records):
        self.by_id = dict((record["id"], record) for record in records)
        self.by_name = {}
        for record in self.by_id.values():
            self.by_name.setdefault(record.get("name", "").lower(), []).append(record)
        self.changes = []

    def listed(self, query):
        name, kind = query.get("name"), query.get("type")
        found = list(self.by_id.values()) if name is None else self.by_name.get(name.lower(), [])
        return [record for record in found if kind is None or record.get("type") == kind]

    def note(self, action, object_id, body):
        """Keep a change for later, and return what the record will look like."""
        if action == "delete":
            self.changes.append(("deletes", {"id": object_id}))
            return {}
        if action == "update":
            body = dict(body, id=object_id)
        self.changes.append(("puts" if action == "update" else "posts", body))
        return body

    def count(self, kind):
        return len([change for change in self.changes if change[0] == kind])

    def chunks(self):
        """Yield request bodies of at most CHUNK changes: deletions first, then updates, then new records."""
        ordered = [c for kind in ("deletes", "puts", "posts") for c in self.changes if c[0] == kind]
        for start in range(0, len(ordered), CHUNK):
            body = {}
            for kind, change in ordered[start : start + CHUNK]:
                body.setdefault(kind, []).append(change)
            yield body


class PlannedRecord(Resource):
    """One record of a list. It reads from the zone's records, and notes its change instead of sending it."""

    def __init__(self, client, definition, params, book):
        super().__init__(client, definition, params)
        self.book = book

    def all(self, query=None):
        return self.book.listed(query or {})

    def get(self, object_id):
        return self.book.by_id.get(object_id)

    def call(self, action, object_id=None, body=None):
        return self.book.note(action, object_id, body)


def zone_name(client, zone_id, given):
    """Return the zone's name, or None when the token can't read the zone."""
    if not CLOUDFLARE_ID.match(given):
        return given
    try:
        return (client.result("GET", "/zones/%s" % zone_id) or {}).get("name")
    except CloudflareError as error:
        if error.status != 403:
            raise
        return None


def refuse_repeats(definition, records):
    """Stop when two items describe the same record, because the second would undo or repeat the first."""
    seen = {}
    for index, record in enumerate(records):
        names = record.get("match_on") or definition["match"]
        if record.get("id"):
            key = json.dumps(["id", record["id"]])
        else:
            wire = to_wire(definition["fields"], dict((n, record.get(n)) for n in names))
            key = json.dumps(dict(wire, name=str(wire.get("name", "")).lower()), sort_keys=True, default=str)
        if key in seen:
            raise ResourceError(
                "records[%d] and records[%d] are the same record (%s)." % (seen[key], index, describe(record))
            )
        seen[key] = index


def describe(record):
    return " ".join(str(record[n]) for n in ("name", "type", "content", "id") if record.get(n) is not None)


def plan_records(client, definition, params):
    """Return the zone's ID, the planned changes and what happens to each record."""
    scope = Resource(client, definition, {"zone_id": params["zone_id"]})
    scope.resolve_scopes()
    zone_id = scope.params["zone_id"]
    zone = zone_name(client, zone_id, params["zone_id"])
    wanted = []
    for index, record in enumerate(params["records"]):
        record = dict(record, zone_id=zone_id)
        if zone and record.get("name"):
            record["name"] = full_name(record["name"], zone)
        elif record.get("name") and (record["name"] == "@" or "." not in record["name"]):
            # Without the zone's name a short one is never found again, and would be created on every run.
            raise ResourceError(
                "records[%d] (%s): the token can't read the zone's name. Use the record's full name, "
                "or give zone_id as the zone's name." % (index, describe(record))
            )
        wanted.append(record)
    refuse_repeats(definition, wanted)
    book = Book(client.paginate(RECORDS % zone_id, {"per_page": PAGE}))
    outcomes, claimed = [], {}
    for index, record in enumerate(wanted):
        before = dict((kind, book.count(kind)) for kind in ("deletes", "puts", "posts"))
        one = PlannedRecord(client, definition, record, book)
        try:
            _changed, old, new = one.absent() if record.get("state") == "absent" else one.present()
        except ResourceError as error:
            raise ResourceError("records[%d] (%s): %s" % (index, describe(record), error))
        existing = (old or {}).get("id")
        if existing is not None and existing in claimed:
            # Two items for one record would undo each other, or leave a different result on every run.
            raise ResourceError(
                "records[%d] and records[%d] are the same record in Cloudflare (%s, id %s)."
                % (claimed[existing], index, describe(record), existing)
            )
        if existing is not None:
            claimed[existing] = index
        made = dict((kind, book.count(kind) - before[kind]) for kind in before)
        change = "none"
        if made["deletes"] and made["posts"]:
            change = "recreated"
        elif made["deletes"]:
            change = "deleted"
        elif made["puts"]:
            change = "updated"
        elif made["posts"]:
            change = "created"
        outcomes.append(dict(change=change, before=old, after=new))
    return zone_id, book, outcomes


def send_records(client, zone_id, book, outcomes):
    """Send the planned changes, and give each new record the ID that Cloudflare made for it."""
    created, done = [], 0
    for body in book.chunks():
        try:
            reply = client.result("POST", (RECORDS % zone_id) + "/batch", body=body) or {}
        except CloudflareError as error:
            if done:
                # Each request is all or nothing, but an earlier one has already been applied.
                error.message = (
                    "%d of %d changes were applied before this failed. Run again to see what is left. %s"
                    % (
                        done,
                        len(book.changes),
                        error.message,
                    )
                )
            raise
        done += sum(len(changes) for changes in body.values())
        created += reply.get("posts") or []
    new = [outcome for outcome in outcomes if outcome["change"] in ("created", "recreated")]
    if len(created) == len(new):
        for outcome, record in zip(new, created):
            outcome["after"] = record


def records_result(definition, outcomes):
    """Build the values the module returns."""
    tree = definition["fields"]
    records, old, new = [], [], []
    for outcome in outcomes:
        before, after = outcome["before"], outcome["after"]
        resource = from_wire(tree, after) if after is not None else {}
        shown = after if after is not None else before
        records.append(dict(change=outcome["change"], id=(shown or {}).get("id"), resource=resource))
        if outcome["change"] != "none":
            old += [from_wire(tree, before)] if before is not None else []
            new += [resource] if after is not None else []
    result = dict(changed=bool(old or new), records=records)
    for name, kinds in (("created", ("created", "recreated")), ("updated", ("updated",)), ("deleted", ("deleted",))):
        result[name] = len([o for o in outcomes if o["change"] in kinds])
    if result["changed"]:
        result["diff"] = dict(before=dict(records=old), after=dict(records=new))
    return result


def run_records(definition, argument_spec):
    """Run the module that applies a list of records."""
    spec = auth_argument_spec()
    spec.update(argument_spec)
    module = AnsibleModule(argument_spec=spec, supports_check_mode=True)
    try:
        client = CloudflareClient.from_params(module.params)
        zone_id, book, outcomes = plan_records(client, definition, module.params)
        if book.changes and not module.check_mode:
            send_records(client, zone_id, book, outcomes)
    except ResourceError as error:
        module.fail_json(msg=str(error))
    except CloudflareError as error:
        module.fail_json(msg=error.message, **error.as_result())
    except Exception as error:  # a reply in a shape nobody expected
        module.fail_json(msg=unexpected(error), exception=traceback.format_exc())
    module.exit_json(**records_result(definition, outcomes))
