"""Test reading objects and turning them back into options."""

from __future__ import annotations

import pytest

from ansible_collections.talorh.cloudflare.plugins.module_utils import info
from ansible_collections.talorh.cloudflare.plugins.module_utils.client import CloudflareClient
from ansible_collections.talorh.cloudflare.plugins.module_utils.info import Reader
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import ResourceError
from ansible_collections.talorh.cloudflare.plugins.module_utils.zero_trust import GatewayList
from ansible_collections.talorh.cloudflare.tests.unit.plugins.module_utils.fake_api import BASE, FakeApi

ACCOUNT, ZONE = "a" * 32, "b" * 32
RECORDS = "/zones/%s/dns_records" % ZONE
LISTS = "/accounts/%s/lists" % ACCOUNT
POOL = {"label": "pool", "list": "/accounts/{account_id}/pools", "name": "name", "id": "id"}
REGISTRY = {
    "dns_record": {
        "definition": {
            "name": "dns_record",
            "fields": {"name": {}, "type": {}, "content": {}, "proxied": {}, "tags": {}},
            "read": ["GET", "/zones/{zone_id}/dns_records/{id}"],
            "list": "/zones/{zone_id}/dns_records",
            "match": ["name", "type"],
        }
    },
    "list_item": {
        "definition": {
            "name": "list_item",
            "fields": {"ip": {}},
            "list": "/accounts/{account_id}/lists/{list_id}/items",
            "path_refs": {"list_id": "list"},
            "targets": {"list": {"label": "list", "list": "/accounts/{account_id}/lists", "name": "name", "id": "id"}},
        }
    },
    "load_balancer": {
        "definition": {
            "name": "load_balancer",
            "fields": {
                "name": {},
                "default_pools": {"ref": "pool"},
                "region_pools": {"map": True, "ref": "pool"},
                "token": {"secret": True},
                "headers": {"map": True, "fields": {"key": {"secret": True}, "kind": {"wire": "type"}}},
                "rules": {"fields": {"pool": {"ref": "pool"}, "password": {"secret": True}}},
            },
            "list": "/zones/{zone_id}/load_balancers",
            "targets": {"pool": POOL},
        }
    },
    "bucket_cors": {
        "definition": {
            "name": "bucket_cors",
            "fields": {"rules": {}},
            "read": ["GET", "/accounts/{account_id}/buckets/{bucket_name}/cors"],
        },
        "every": {"bucket_name": {"label": "bucket", "list": "/accounts/{account_id}/buckets", "id": "name"}},
    },
    "tls_setting": {
        "definition": {
            "name": "tls_setting",
            "fields": {"value": {}},
            "read": ["GET", "/zones/{zone_id}/settings/{setting_id}"],
        },
        "every": {"setting_id": {"values": ["ciphers", "http2"]}},
    },
    "discovery": {
        "definition": {"name": "discovery", "fields": {}, "read": ["GET", "/zones/{zone_id}/found/{found_id}"]}
    },
    "mail_rule": {
        "builtin": {"matchers.type": ["all"]},
        "definition": {
            "name": "mail_rule",
            "fields": {
                "name": {},
                "matchers": {"fields": {"type": {}}},
                "limits": {"fields": {"when": {}}},
                "tags": {},
            },
            "read": ["GET", "/zones/{zone_id}/mail/{id}"],
            "list": "/zones/{zone_id}/mail",
        },
    },
    "challenge": {"definition": {"name": "challenge", "fields": {}, "create": ["POST", "/zones/{zone_id}/c"]}},
    "page": {"definition": {"name": "page", "fields": {}, "list": "/{scope}/pages"}},
}


@pytest.fixture(name="api")
def fixture_api(monkeypatch):
    monkeypatch.setattr(info, "REGISTRY", REGISTRY)
    return FakeApi()


def reader(api, name, **given):
    if not given.keys() & {"account_id", "zone_id"}:
        given["account_id"] = ACCOUNT
    client = CloudflareClient(api_token="t", base_url=BASE, opener=api, sleep=lambda s: None)
    return Reader(client, name, **given)


def read(found, *args, **kwargs):
    return [found.as_result(resource, body) for resource, body in found.read(*args, **kwargs)]


def test_every_object_or_only_the_ones_that_match(api):
    for name, kind in (("www", "A"), ("www", "AAAA"), ("mail", "A")):
        api.add(RECORDS, name=name, type=kind, proxied=False)
    records = reader(api, "dns_record", zone_id=ZONE)
    assert len(read(records)) == 3
    assert [r["name"] for r in read(records, match={"type": "A"})] == ["www", "mail"]
    assert read(records, match={"type": "A", "name": "mail", "proxied": "no"}) == []
    assert len(read(records, match={"proxied": False})) == 3


def test_one_object_by_id(api):
    wanted = api.add(RECORDS, name="www")["id"]
    api.add(RECORDS, name="mail")
    assert [r["name"] for r in read(reader(api, "dns_record", zone_id=ZONE), wanted)] == ["www"]
    assert read(reader(api, "dns_record", zone_id=ZONE), "c" * 32) == []


def test_details_reads_each_object(api):
    api.add(RECORDS, name="www")
    read(reader(api, "dns_record", zone_id=ZONE), details=True)
    assert api.requests[-1][1].startswith(RECORDS + "/")


def test_looks_inside_every_parent_or_the_one_with_a_name(api):
    first, second = api.add(LISTS, name="offices")["id"], api.add(LISTS, name="partners")["id"]
    api.add("%s/%s/items" % (LISTS, first), ip="192.0.2.1")
    api.add("%s/%s/items" % (LISTS, second), ip="198.51.100.1")
    assert [(i["list_id"], i["ip"]) for i in read(reader(api, "list_item"))] == [
        (first, "192.0.2.1"),
        (second, "198.51.100.1"),
    ]
    assert [i["ip"] for i in read(reader(api, "list_item", inside={"list_id": "partners"}))] == ["198.51.100.1"]
    with pytest.raises(ResourceError, match="There is no list called 'other'"):
        read(reader(api, "list_item", inside={"list_id": "other"}))


def test_settings_of_every_bucket(api):
    api.store["/accounts/%s/buckets" % ACCOUNT] = {"1": {"name": "logs"}, "2": {"name": "media"}}
    api.singletons["/accounts/%s/buckets/logs/cors" % ACCOUNT] = {"rules": [1]}
    assert read(reader(api, "bucket_cors")) == [{"bucket_name": "logs", "rules": [1]}]


def test_an_option_with_known_values(api):
    api.singletons["/zones/%s/settings/http2" % ZONE] = {"value": "on"}
    assert read(reader(api, "tls_setting", zone_id=ZONE)) == [{"setting_id": "http2", "value": "on"}]


@pytest.mark.parametrize(
    "name, given, message",
    [
        ("dns_recrod", {}, "Did you mean dns_record"),
        ("zzz", {}, "Use the name of a module"),
        ("dns_record", {"account_id": ACCOUNT}, "Set zone_id"),
        ("page", {"account_id": ACCOUNT, "zone_id": ZONE}, "but not both"),
        ("challenge", {"zone_id": ZONE}, "can't read"),
        ("list_item", {"inside": {"list": "x"}}, "Use list_id"),
        ("dns_record", {"zone_id": ZONE, "inside": {"list": "x"}}, "Leave inside out"),
        ("discovery", {"zone_id": ZONE}, "Set found_id under inside"),
    ],
)
def test_mistakes_get_a_useful_message(api, name, given, message):
    with pytest.raises(ResourceError, match=message):
        read(reader(api, name, **given))


def test_matching_an_unknown_option_is_an_error(api):
    with pytest.raises(ResourceError, match="no option called colour"):
        read(reader(api, "dns_record", zone_id=ZONE), match={"colour": "red"})


def test_an_object_becomes_options_with_names_and_without_secrets(api):
    api.singletons["/zones/" + ZONE] = {"id": ZONE, "account": {"id": ACCOUNT}}
    pools = "/accounts/%s/pools" % ACCOUNT
    one, two, three = (api.add(pools, name=n)["id"] for n in ("one", "same", "same"))
    api.add(
        "/zones/%s/load_balancers" % ZONE,
        name="www",
        created_on="2026-01-01",
        default_pools=[one, two],
        region_pools={"OC": [one]},
        token="hunter2",
        headers={"x": {"key": "k", "type": "plain"}},
        rules=[{"pool": three, "password": "p"}, {"pool": "f" * 32}],
    )
    found = reader(api, "load_balancer", zone_id=ZONE)
    (options, secrets) = [found.as_options(resource, body) for resource, body in found.read()][0]
    assert options == {
        "name": "www",
        "default_pools": ["one", two],
        "region_pools": {"OC": ["one"]},
        "headers": {"x": {"kind": "plain"}},
        "rules": [{"pool": three}, {"pool": "f" * 32}],
    }
    assert secrets == ["token", "headers.x.key", "rules[0].password"]


def test_ids_stay_when_the_names_cannot_be_read(api):
    api.add(
        "/zones/%s/load_balancers" % ZONE,
        name="www",
        default_pools=["c" * 32],
    )
    found = reader(api, "load_balancer", zone_id=ZONE)
    options = [found.as_options(resource, body) for resource, body in found.read()][0][0]
    assert options["default_pools"] == ["c" * 32]
    assert "Kept IDs because the pools can't be listed" in found.warnings[0]


def test_the_options_say_what_the_object_is_inside(api):
    offices = api.add(LISTS, name="offices")["id"]
    api.add("%s/%s/items" % (LISTS, offices), ip="192.0.2.1")
    found = reader(api, "list_item")
    assert [found.as_options(r, b)[0] for r, b in found.read()] == [{"list_id": "offices", "ip": "192.0.2.1"}]


def test_objects_cloudflare_makes_are_told_apart_and_never_read_on_their_own(api):
    path = "/zones/%s/mail" % ZONE
    api.add(path, name="catch-all", matchers=[{"type": "all"}])
    api.add(path, name="sales", matchers=[{"type": "literal"}])
    rules = reader(api, "mail_rule", zone_id=ZONE)
    found = [body for _resource, body in rules.read(details=True)]
    assert [rules.is_ours(body) for body in found] == [False, True]
    assert sum(1 for method, url in (r[:2] for r in api.requests) if url.startswith(path + "/")) == 1


def test_an_empty_setting_is_left_out_but_an_empty_part_of_one_stays(api):
    api.add("/zones/%s/mail" % ZONE, name="sales", tags=[], limits=[{"when": {}}])
    rules = reader(api, "mail_rule", zone_id=ZONE)
    [(resource, body)] = rules.read()
    options, _secrets = rules.as_options(resource, body)
    assert "tags" not in options and options["limits"] == [{"when": {}}]


@pytest.mark.parametrize(
    "body, path, expected",
    [
        ({"a": {"b": 1}}, ["a", "b"], [1]),
        ({"a": [{"b": 1}, {"b": 2}, {}]}, ["a", "b"], [1, 2, None]),
        ({"a": "text"}, ["a", "b"], []),
    ],
)
def test_reach(body, path, expected):
    assert info.reach(body, path) == expected


def test_only_the_objects_a_module_manages_count_as_its_own(api, monkeypatch):
    entry = {"only": {"type": ["custom"], "enabled": [True]}, "definition": REGISTRY["mail_rule"]["definition"]}
    monkeypatch.setitem(info.REGISTRY, "detection", entry)
    detections = reader(api, "detection", zone_id=ZONE)
    given = [("custom", True), ("custom", False), ("predefined", True)]
    assert [detections.is_ours({"type": kind, "enabled": on}) for kind, on in given] == [True, False, False]


def test_an_object_whose_own_path_needs_more_than_the_list_does(api, monkeypatch):
    definition = {
        "name": "namespace",
        "fields": {"name": {}, "notes": {}},
        "read": ["GET", "/accounts/{account_id}/namespaces/{name}"],
        "list": "/accounts/{account_id}/namespaces",
        "id": "uuid",
    }
    monkeypatch.setitem(info.REGISTRY, "namespace", {"definition": definition})
    path = "/accounts/%s/namespaces" % ACCOUNT
    api.add(path, name="production", uuid="u1")
    api.singletons[path + "/production"] = {"name": "production", "uuid": "u1", "notes": "all of it"}
    assert [n["notes"] for n in read(reader(api, "namespace"), details=True)] == ["all of it"]


def test_objects_with_the_same_name_get_their_ids(api):
    ids = [api.add(RECORDS, name=name, type="A")["id"] for name in ("www", "www", "mail")]
    records = reader(api, "dns_record", zone_id=ZONE)
    options = [given for given, _secrets in records.every_as_options(list(records.read()))]
    assert [o.get("id") for o in options] == [ids[0], ids[1], None]


def test_an_object_that_only_has_an_id_keeps_it(api):
    made = api.add("/zones/%s/mail" % ZONE, name="sales")
    rules = reader(api, "mail_rule", zone_id=ZONE)
    [(options, _secrets)] = rules.every_as_options(list(rules.read()))
    assert options == {"id": made["id"], "name": "sales"}


def test_a_secret_cloudflare_never_returns_is_listed(api, monkeypatch):
    fields = {"origin": {"fields": {"host": {}, "password": {"secret": True, "needed": True}}}}
    definition = {"name": "database", "fields": fields, "list": "/accounts/{account_id}/databases"}
    monkeypatch.setitem(info.REGISTRY, "database", {"definition": definition})
    api.add("/accounts/%s/databases" % ACCOUNT, origin={"host": "db.example.com"})
    databases = reader(api, "database")
    [(options, secrets)] = databases.every_as_options(list(databases.read()))
    assert options == {"origin": {"host": "db.example.com"}} and secrets == ["origin.password"]


def test_a_list_comes_with_its_items(api, monkeypatch):
    kept = "/accounts/%s/gateway/lists" % ACCOUNT
    definition = {
        "name": "zero_trust_list",
        "fields": {"name": {}, "items": {"unordered": True, "fields": {"value": {}}}},
        "read": ["GET", "/accounts/{account_id}/gateway/lists/{id}"],
        "list": "/accounts/{account_id}/gateway/lists",
        "match": ["name"],
    }
    monkeypatch.setitem(info.REGISTRY, "zero_trust_list", {"definition": definition, "handler": GatewayList})
    api.add(kept, id="l1", name="Partners")
    api.add(kept + "/l1/items", value="partner.example.com")
    client = CloudflareClient(api_token="t", base_url=BASE, opener=api, sleep=lambda s: None)
    reader = Reader(client, "zero_trust_list", account_id=ACCOUNT)
    ((options, _secrets),) = reader.every_as_options(list(reader.read(details=True)))
    assert options == {"name": "Partners", "items": [{"value": "partner.example.com"}]}


def test_a_complete_list_is_not_read_again_one_by_one(api, monkeypatch):
    definition = dict(REGISTRY["dns_record"]["definition"], complete_list=True)
    monkeypatch.setitem(info.REGISTRY, "dns_record", {"definition": definition})
    for number in range(30):
        api.add(RECORDS, name="host%d.example.com" % number, type="A", content="192.0.2.1")
    client = CloudflareClient(api_token="t", base_url=BASE, opener=api, sleep=lambda s: None)
    before = len(api.requests)
    found = list(Reader(client, "dns_record", zone_id=ZONE).read(details=True))
    assert len(found) >= 30
    assert not [r for r in api.requests[before:] if r[1].startswith(RECORDS + "/")]


def test_names_that_cannot_be_listed_are_asked_for_once(api):
    refused = "/accounts/%s/pools" % ACCOUNT
    tries = []

    def opener(method, url, headers, body):
        if refused in url:
            tries.append(url)
            return 403, {}, b'{"success": false, "errors": [{"code": 10000, "message": "Authentication error"}]}'
        return api(method, url, headers, body)

    api.store["/zones/%s/load_balancers" % ZONE] = {}
    for number in range(5):
        api.add("/zones/%s/load_balancers" % ZONE, name="lb%d" % number, default_pools=["p1"])
    client = CloudflareClient(api_token="t", base_url=BASE, opener=opener, sleep=lambda s: None)
    reader = Reader(client, "load_balancer", account_id=ACCOUNT, zone_id=ZONE)
    options = reader.every_as_options(list(reader.read()))
    assert [o["default_pools"] for o, _secrets in options] == [["p1"]] * 5
    assert len(tries) == 1 and len(reader.warnings) == 1


def test_the_settings_of_a_zone_take_one_request(monkeypatch):
    settings = "/zones/%s/settings" % ZONE
    entry = {
        "definition": {
            "name": "zone_setting",
            "fields": {"value": {}},
            "read": ["GET", "/zones/{zone_id}/settings/{setting_id}"],
            "complete_list": True,
        },
        "every": {"setting_id": {"label": "setting", "list": "/zones/{zone_id}/settings", "id": "id"}},
    }
    monkeypatch.setitem(info.REGISTRY, "zone_setting", entry)
    api = FakeApi(page_size=50)
    for name, value in (("min_tls_version", "1.3"), ("ciphers", []), ("http2", "on")):
        api.add(settings, id=name, value=value)
    client = CloudflareClient(api_token="t", base_url=BASE, opener=api, sleep=lambda s: None)
    reader = Reader(client, "zone_setting", zone_id=ZONE)
    options = [given for given, _secrets in reader.every_as_options(list(reader.read(details=True)))]
    # One without a value, such as an empty list of ciphers, has nothing to set.
    assert options == [
        {"setting_id": "min_tls_version", "value": "1.3"},
        {"setting_id": "ciphers"},
        {"setting_id": "http2", "value": "on"},
    ]
    assert [r[1] for r in api.requests] == [settings]
    one = Reader(client, "zone_setting", zone_id=ZONE, inside={"setting_id": "http2"})
    assert [body["value"] for _resource, body in one.read()] == ["on"]
