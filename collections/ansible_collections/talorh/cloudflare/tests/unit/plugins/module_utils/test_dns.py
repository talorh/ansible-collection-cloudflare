from __future__ import annotations

import pytest

from ansible_collections.talorh.cloudflare.plugins.module_utils.client import CloudflareClient
from ansible_collections.talorh.cloudflare.plugins.module_utils import dns
from ansible_collections.talorh.cloudflare.plugins.module_utils.dns import DnsRecord, full_name
from ansible_collections.talorh.cloudflare.tests.unit.plugins.module_utils.fake_api import BASE, FakeApi, error

ZONE = "b" * 32
RECORDS = "/zones/%s/dns_records" % ZONE
RECORD = {
    "name": "dns_record",
    "fields": {"name": {"nocase": True}, "type": {}, "content": {"txt": True}, "ttl": {}},
    "create": ["POST", "/zones/{zone_id}/dns_records"],
    "read": ["GET", "/zones/{zone_id}/dns_records/{id}"],
    "update": ["PUT", "/zones/{zone_id}/dns_records/{id}"],
    "delete": ["DELETE", "/zones/{zone_id}/dns_records/{id}"],
    "list": "/zones/{zone_id}/dns_records",
    "match": ["name", "type", "content"],
    "query": {"name": "name", "type": "type"},
}


@pytest.fixture
def api():
    fake = FakeApi()
    fake.add("/zones", id=ZONE, name="example.com")
    fake.store[RECORDS] = {}
    return fake


@pytest.fixture
def record(api):
    client = CloudflareClient(api_token="test", base_url=BASE, opener=api, sleep=lambda s: None)
    return lambda **params: DnsRecord(client, RECORD, dict(params, zone_id=ZONE))


@pytest.mark.parametrize(
    "name, expected",
    [
        ("www", "www.example.com"),
        ("@", "example.com"),
        ("a.b", "a.b.example.com"),
        ("example.com", "example.com"),
        ("www.example.com", "www.example.com"),
        ("www.example.com.", "www.example.com"),
        ("WWW.Example.COM", "WWW.Example.COM"),
        ("notexample.com", "notexample.com.example.com"),
    ],
)
def test_full_name(name, expected):
    assert full_name(name, "example.com") == expected


def test_a_short_name_finds_the_record_the_second_time(api, record):
    options = dict(name="www", type="A", content="192.0.2.1", ttl=1)
    assert record(**options).present()[0] is True
    assert api.writes()[0][3]["name"] == "www.example.com"
    assert record(**options).present()[0] is False


def test_two_addresses_on_one_name_are_two_records(api, record):
    record(name="www.example.com", type="A", content="192.0.2.1").present()
    record(name="www.example.com", type="A", content="192.0.2.2").present()
    assert len(api.store[RECORDS]) == 2


def test_match_on_changes_an_address_in_place(api, record):
    record(name="www.example.com", type="A", content="192.0.2.1").present()
    changed = record(name="www.example.com", type="A", content="192.0.2.2", match_on=["name", "type"]).present()[0]
    assert changed is True
    assert [r["content"] for r in api.store[RECORDS].values()] == ["192.0.2.2"]


def test_a_token_that_cannot_read_the_zone_still_works(api, record):
    api.failures = [None, error(403, 9109, "Unauthorized")]
    assert record(name="www.example.com", type="A", content="192.0.2.1").present()[0] is True


# Many records at once


class BatchApi(FakeApi):
    """A fake that also applies a batch of changes, all or nothing, like Cloudflare."""

    def answer(self, method, path, query, sent):
        if not path.endswith("/batch"):
            return super().answer(method, path, query, sent)
        folder = path[: -len("/batch")]
        records = self.store[folder]
        if any(c["id"] not in records for kind in ("deletes", "puts") for c in sent.get(kind, [])):
            return error(404, 81044, "Record does not exist.")
        done = {"deletes": [records.pop(c["id"]) for c in sent.get("deletes", [])], "puts": [], "posts": []}
        for change in sent.get("puts", []):
            records[change["id"]] = change
            done["puts"].append(change)
        done["posts"] = [self.add(folder, **change) for change in sent.get("posts", [])]
        return self.reply(done)


BULK = dict(RECORD, match=["name", "type", "content"], defaults={"proxied": False, "ttl": 1}, required=["name", "type"])


@pytest.fixture
def batch():
    fake = BatchApi(page_size=5000)
    fake.add("/zones", id=ZONE, name="example.com")
    fake.store[RECORDS] = {}
    return fake


def apply(fake, records, zone=ZONE, send=True):
    client = CloudflareClient(api_token="test", base_url=BASE, opener=fake, sleep=lambda s: None)
    plans, outcomes = dns.plan_records(client, BULK, {"zone_id": zone, "records": records})
    if send:
        dns.send_records(client, plans, outcomes)
    return dns.records_result(BULK, outcomes)


def a(name, content, **more):
    return dict(name=name, type="A", content=content, **more)


def test_many_records_take_three_requests_however_many_there_are(batch):
    wanted = [a("host%d" % n, "192.0.2.%d" % n) for n in range(150)]
    result = apply(batch, wanted)
    assert (result["changed"], result["created"], len(batch.store[RECORDS])) == (True, 150, 150)
    assert [r[1] for r in batch.requests] == ["/zones/" + ZONE, RECORDS, RECORDS + "/batch"]
    assert all(r["id"] and r["resource"]["name"].endswith(".example.com") for r in result["records"])


def test_a_second_run_changes_nothing_and_only_reads(batch):
    wanted = [a("www", "192.0.2.1"), a("api", "192.0.2.2")]
    apply(batch, wanted)
    result = apply(batch, wanted)
    assert result["changed"] is False and "diff" not in result
    assert [r["change"] for r in result["records"]] == ["none", "none"]
    assert len(batch.writes()) == 1


def test_one_request_creates_updates_and_deletes(batch):
    apply(batch, [a("www", "192.0.2.1"), a("old", "192.0.2.9"), a("same", "192.0.2.5")])
    result = apply(
        batch,
        [
            a("www", "192.0.2.2", match_on=["name", "type"]),
            a("old", "192.0.2.9", state="absent"),
            a("same", "192.0.2.5"),
            a("new", "192.0.2.3"),
        ],
    )
    assert [r["change"] for r in result["records"]] == ["updated", "deleted", "none", "created"]
    assert (result["created"], result["updated"], result["deleted"]) == (1, 1, 1)
    sent = batch.writes()[-1][3]
    assert sorted(sent) == ["deletes", "posts", "puts"]
    assert sorted(r["content"] for r in batch.store[RECORDS].values()) == ["192.0.2.2", "192.0.2.3", "192.0.2.5"]


def test_more_than_200_changes_go_in_order_deletions_first(batch):
    apply(batch, [a("old%d" % n, "192.0.2.1") for n in range(150)])
    wanted = [a("old%d" % n, "192.0.2.1", state="absent") for n in range(150)]
    wanted += [a("new%d" % n, "192.0.2.2") for n in range(150)]
    apply(batch, wanted)
    bodies = [r[3] for r in batch.writes()[1:]]
    assert [sorted(b) for b in bodies] == [["deletes", "posts"], ["posts"]]
    assert [sum(len(v) for v in b.values()) for b in bodies] == [200, 100]


def test_check_mode_plans_without_sending(batch):
    result = apply(batch, [a("www", "192.0.2.1")], send=False)
    assert result["changed"] is True and result["records"][0]["change"] == "created"
    assert result["diff"]["after"]["records"][0]["content"] == "192.0.2.1"
    assert batch.writes() == []


def test_a_zone_name_saves_the_request_for_it(batch):
    apply(batch, [a("www", "192.0.2.1")], zone="example.com")
    assert [r[1] for r in batch.requests] == ["/zones", RECORDS, RECORDS + "/batch"]
    assert next(iter(batch.store[RECORDS].values()))["name"] == "www.example.com"


def test_the_same_record_twice_is_refused_before_anything_is_sent(batch):
    with pytest.raises(dns.ResourceError, match=r"records\[0\] and records\[1\] are the same record"):
        apply(batch, [a("www", "192.0.2.1"), a("WWW.example.com", "192.0.2.1", ttl=300)])
    assert batch.writes() == []


def test_a_record_that_matches_two_is_named_in_the_error(batch):
    apply(batch, [a("www", "192.0.2.1"), a("www", "192.0.2.2")])
    with pytest.raises(dns.ResourceError, match=r"records\[0\] \(www.example.com A 192.0.2.3\): 2 dns record"):
        apply(batch, [a("www", "192.0.2.3", match_on=["name", "type"])])


def test_removing_a_record_that_is_not_there_changes_nothing(batch):
    result = apply(batch, [a("gone", "192.0.2.1", state="absent")])
    assert result["changed"] is False and batch.writes() == []


def test_records_nobody_listed_are_left_alone(batch):
    batch.add(RECORDS, name="theirs.example.com", type="A", content="192.0.2.50")
    apply(batch, [a("www", "192.0.2.1")])
    assert "theirs.example.com" in [r["name"] for r in batch.store[RECORDS].values()]
    assert "deletes" not in batch.writes()[0][3]


def test_a_refused_batch_fails_and_changes_nothing(batch):
    apply(batch, [a("www", "192.0.2.1")])
    batch.failures = [None, None, error(400, 81058, "An identical record already exists.")]
    with pytest.raises(dns.CloudflareError, match="identical record"):
        apply(batch, [a("www", "192.0.2.1", ttl=300), a("new", "192.0.2.2")])
    assert len(batch.store[RECORDS]) == 1


def test_two_items_that_find_the_same_record_are_refused(batch):
    apply(batch, [a("www", "192.0.2.1")])
    with pytest.raises(dns.ResourceError, match=r"records\[0\] and records\[1\] are the same record in Cloudflare"):
        apply(batch, [a("www", "192.0.2.1", state="absent"), a("www", "192.0.2.9", match_on=["name", "type"])])
    assert len(batch.writes()) == 1


def test_a_short_name_needs_the_zone_name(batch):
    batch.failures = [error(403, 9109, "Unauthorized to access requested resource")]
    with pytest.raises(dns.ResourceError, match="the token can't read the zone's name"):
        apply(batch, [a("www", "192.0.2.1")])
    batch.failures = [error(403, 9109, "Unauthorized to access requested resource")]
    assert apply(batch, [a("www.example.com", "192.0.2.1")])["created"] == 1


def test_a_failure_after_the_first_200_changes_says_what_was_applied(batch):
    wanted = [a("host%d" % n, "192.0.2.1") for n in range(250)]
    batch.failures = [None, None, None, error(400, 9005, "Content for A record must be a valid IPv4 address.")]
    with pytest.raises(dns.CloudflareError) as caught:
        apply(batch, wanted)
    assert "200 of 250 changes were applied before this failed" in caught.value.message
    assert len(batch.store[RECORDS]) == 200


OTHER = "c" * 32


@pytest.fixture
def two_zones(batch):
    batch.add("/zones", id=OTHER, name="example.net")
    batch.store["/zones/%s/dns_records" % OTHER] = {}
    return batch


def test_a_record_can_name_its_own_zone(two_zones):
    result = apply(
        two_zones, [a("www", "192.0.2.1"), a("www", "192.0.2.2", zone_id="example.net"), a("api", "192.0.2.3")]
    )
    assert [r["resource"]["name"] for r in result["records"]] == [
        "www.example.com",
        "www.example.net",
        "api.example.com",
    ]
    assert all(r["id"] for r in result["records"])
    assert [w[1] for w in two_zones.writes()] == [RECORDS + "/batch", "/zones/%s/dns_records/batch" % OTHER]


def test_a_zone_given_by_name_and_by_id_is_one_zone(two_zones):
    apply(two_zones, [a("www", "192.0.2.1"), a("api", "192.0.2.2", zone_id="example.com")])
    assert len(two_zones.writes()) == 1
    with pytest.raises(dns.ResourceError, match="are the same record"):
        apply(two_zones, [a("new", "192.0.2.1"), a("new", "192.0.2.1", zone_id="example.com")])


def test_a_record_without_a_zone_is_named_in_the_error(two_zones):
    with pytest.raises(dns.ResourceError, match=r"records\[1\] \(www A 192.0.2.1\) has no zone"):
        apply(two_zones, [a("www", "192.0.2.1", zone_id=ZONE), a("www", "192.0.2.1")], zone=None)


def test_a_failure_in_the_second_zone_says_what_was_applied(two_zones):
    wanted = [a("www", "192.0.2.1"), a("www", "192.0.2.2", zone_id=OTHER)]
    refused = error(400, 9005, "Content for A record is invalid.")
    two_zones.failures = [None, None, None, None, None, refused]
    with pytest.raises(dns.CloudflareError) as caught:
        apply(two_zones, wanted)
    assert "1 of 2 changes were applied before this failed" in caught.value.message
