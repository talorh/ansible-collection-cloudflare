from __future__ import annotations

import io
import json
from urllib.error import URLError

import pytest

from ansible_collections.talorh.cloudflare.plugins.module_utils import client as client_module
from ansible_collections.talorh.cloudflare.plugins.module_utils.client import (
    CloudflareClient,
    CloudflareError,
    quote_segment,
)
from ansible_collections.talorh.cloudflare.tests.unit.plugins.module_utils.fake_api import BASE, FakeApi, error


@pytest.fixture
def api():
    return FakeApi()


@pytest.fixture
def naps():
    return []


@pytest.fixture
def client(api, naps):
    return CloudflareClient(api_token="test", base_url=BASE, opener=api, sleep=naps.append, jitter=lambda: 0)


def test_missing_credentials_are_explained():
    with pytest.raises(CloudflareError, match="CLOUDFLARE_API_TOKEN"):
        CloudflareClient()


def test_an_api_key_needs_an_email():
    with pytest.raises(CloudflareError, match="No Cloudflare credentials"):
        CloudflareClient(api_key="test")


def test_a_token_wins_over_a_key():
    both = CloudflareClient(api_token="test", api_key="other", api_email="ops@example.com")
    assert both.auth == {"Authorization": "Bearer test"}


@pytest.mark.parametrize("count", [0, 1, 2, 3, 4, 5])
def test_paging_returns_every_item_once(api, client, count):
    api.store["/zones"] = {}
    for number in range(count):
        api.add("/zones", name="zone%d.example" % number)
    assert [i["name"] for i in client.paginate("/zones")] == ["zone%d.example" % n for n in range(count)]


def test_paging_follows_cursors_and_stops_when_one_repeats(api, client):
    api.failures = [
        api.reply([{"id": "a"}], result_info={"cursors": {"after": "next"}}),
        api.reply([{"id": "b"}], result_info={"cursors": {"after": "next"}}),
    ]
    assert [i["id"] for i in client.paginate("/zones")] == ["a", "b"]
    assert api.requests[1][2]["cursor"] == "next"


def test_a_list_that_refuses_a_page_size_is_read_without_one(api, client):
    api.add("/zones", name="example.com")
    api.failures = [error(400, 1001, "per_page is invalid")]
    assert [i["name"] for i in client.paginate("/zones")] == ["example.com"]
    assert "per_page" not in api.requests[1][2]


def test_rate_limits_wait_for_as_long_as_cloudflare_asks(api, client, naps):
    api.add("/zones", id="z1", name="example.com")
    api.failures = [error(429, 971, "slow down", {"retry-after": "7"})]
    assert client.result("GET", "/zones/z1")["name"] == "example.com"
    assert naps == [7.0]


def test_a_create_is_not_retried_after_a_server_error(api, client, naps):
    api.failures = [error(502, 0, "bad gateway")]
    with pytest.raises(CloudflareError):
        client.result("POST", "/zones", body={"name": "example.com"})
    assert len(api.requests) == 1
    assert naps == []


def test_a_create_is_retried_when_rate_limited(api, client):
    api.failures = [error(429, 971, "slow down")]
    assert client.result("POST", "/zones", body={"name": "example.com"})["name"] == "example.com"


def test_a_conflict_is_only_retried_when_the_api_asks_for_it(api, client):
    api.failures = [error(409, 7104, "modified_concurrently_please_retry")]
    assert client.result("POST", "/zones", body={"name": "example.com"})["name"] == "example.com"
    api.failures = [error(409, 81057, "An identical record already exists.")]
    with pytest.raises(CloudflareError):
        client.result("POST", "/zones", body={"name": "example.org"})


def test_retries_stop_at_the_limit(api, naps):
    client = CloudflareClient(api_token="test", base_url=BASE, opener=api, retries=2, sleep=naps.append)
    api.failures = [error(503, 0, "down")] * 5
    with pytest.raises(CloudflareError, match="503"):
        client.result("GET", "/zones")
    assert len(api.requests) == 3


def test_an_unreachable_api_is_reported_after_retrying(api, naps):
    client = CloudflareClient(api_token="test", base_url=BASE, opener=api, retries=1, sleep=naps.append)
    api.failures = [URLError("no route to host"), URLError("no route to host")]
    with pytest.raises(CloudflareError, match="Could not reach the Cloudflare API: no route to host"):
        client.result("GET", "/zones")


def test_an_error_keeps_the_code_pointer_and_cause(api, client):
    body = {
        "success": False,
        "errors": [
            {
                "code": 1004,
                "message": "DNS Validation Error",
                "source": {"pointer": "/content"},
                "error_chain": [{"code": 9005, "message": "Content must be a valid IPv4 address"}],
            }
        ],
    }
    api.failures = [(400, {"cf-ray": "abc-SYD"}, json.dumps(body).encode())]
    with pytest.raises(CloudflareError) as caught:
        client.result("POST", "/zones/z1/dns_records", body={})
    text = caught.value.message
    assert "DNS Validation Error (code 1004) at /content: Content must be a valid IPv4 address (code 9005)" in text
    assert caught.value.as_result()["ray_id"] == "abc-SYD"


@pytest.mark.parametrize(
    "status, advice", [(403, "your plan may not include this feature"), (401, "Check that the API token is correct")]
)
def test_a_refusal_suggests_what_to_check(api, client, status, advice):
    api.failures = [error(status, 10000, "Authentication error")]
    with pytest.raises(CloudflareError, match=advice):
        client.result("GET", "/zones")


def test_success_false_with_a_200_is_an_error(api, client):
    api.failures = [error(200, 7003, "could not route")]
    with pytest.raises(CloudflareError, match="could not route"):
        client.result("GET", "/zones")


@pytest.mark.parametrize("content", [b"", b"   "])
def test_an_empty_reply_is_not_an_error(api, client, content):
    api.failures = [(204, {}, content)]
    assert client.result("DELETE", "/zones/z1") == {}


def test_an_html_error_page_is_not_echoed(api, client):
    api.failures = [(400, {}, b"<html><body>Bad</body></html>")]
    with pytest.raises(CloudflareError) as caught:
        client.result("GET", "/zones")
    assert "<html" not in caught.value.message


def test_plain_text_replies_are_returned_as_text(api, client):
    api.failures = [(200, {}, b"export default {}")]
    assert client.result("GET", "/script") == "export default {}"


def test_path_segments_cannot_escape_their_place():
    assert quote_segment("../../user/tokens?x=1") == "..%2F..%2Fuser%2Ftokens%3Fx%3D1"


def test_booleans_in_queries_use_lower_case(api, client):
    api.store["/zones"] = {}
    list(client.paginate("/zones", {"proxied": True}))
    assert api.requests[0][2]["proxied"] == "true"


def test_a_feature_that_is_off_is_not_blamed_on_the_token():
    refused = error(401, 1002, "unauthorized: address_maps_not_enabled_on_account")
    client = CloudflareClient(api_token="t", base_url=BASE, opener=lambda *a: refused, sleep=lambda s: None)
    with pytest.raises(CloudflareError, match="plan may not include") as caught:
        client.result("GET", "/x")
    assert "correct, active" not in caught.value.message


@pytest.mark.parametrize("segment", ["", ".", ".."])
def test_a_segment_that_would_change_the_path_is_refused(segment):
    with pytest.raises(CloudflareError, match="can't be used as part of an API path"):
        quote_segment(segment)


def test_a_slash_in_a_segment_is_escaped():
    assert quote_segment("a/../b?x=1") == "a%2F..%2Fb%3Fx%3D1"


@pytest.mark.parametrize("address", ["http://api.example.com/client/v4", "ftp://api.example.com", "api.example.com"])
def test_the_token_only_goes_over_https(address):
    with pytest.raises(CloudflareError, match="must start with https://"):
        CloudflareClient(api_token="test", base_url=address)


@pytest.mark.parametrize(
    "address", ["http://127.0.0.1:8787/client/v4", "http://localhost:8787", "https://proxy.example.com/cf"]
)
def test_localhost_and_https_addresses_are_accepted(address):
    assert CloudflareClient(api_token="test", base_url=address).base_url == address


def test_a_redirect_says_where_to_and_is_not_followed(api, client):
    api.failures = [(301, {"location": "https://elsewhere.example.com/"}, b"")]
    with pytest.raises(CloudflareError) as caught:
        client.result("GET", "/zones")
    assert "redirects to https://elsewhere.example.com/" in caught.value.message
    assert len(api.requests) == 1


def test_a_web_page_is_not_taken_for_an_answer(api, client):
    api.failures = [(200, {"content-type": "text/html; charset=utf-8"}, b"<html>Sign in</html>")]
    with pytest.raises(CloudflareError) as caught:
        client.result("GET", "/zones")
    assert "answered with a web page" in caught.value.message


def test_a_file_that_holds_html_is_still_a_file(api, client):
    api.failures = [(200, {"content-type": "application/javascript"}, b"return '<html></html>'")]
    assert client.result("GET", "/script") == "return '<html></html>'"


def test_a_web_page_for_an_outage_keeps_its_status(api, naps):
    client = CloudflareClient(api_token="t", base_url=BASE, opener=api, sleep=naps.append, retries=0)
    api.failures = [(502, {"content-type": "text/html"}, b"<html>Bad gateway</html>")]
    with pytest.raises(CloudflareError) as caught:
        client.result("GET", "/zones")
    assert caught.value.status == 502 and "502" in caught.value.message


def test_a_reply_has_a_largest_size(monkeypatch):
    monkeypatch.setattr(client_module, "MAX_REPLY", 10)
    assert client_module.read_all(io.BytesIO(b"x" * 10)) == b"x" * 10
    with pytest.raises(CloudflareError, match="isn't from the Cloudflare API"):
        client_module.read_all(io.BytesIO(b"x" * 11))


class Unpaged(FakeApi):
    """A list that refuses paging options and says nothing about its size."""

    def answer(self, method, path, query, sent):
        if query:
            return error(400, 7003, "unexpected parameter")
        return self.reply([{"id": n} for n in range(self.page_size)])


@pytest.mark.parametrize("size", [3, 50, 120])
def test_a_list_without_pages_is_read_once(size):
    api = Unpaged(page_size=size)
    client = CloudflareClient(api_token="t", base_url=BASE, opener=api, sleep=lambda s: None)
    assert len(list(client.paginate("/things"))) == size
    assert len(api.requests) == 2  # the second one leaves the page size out


def test_a_list_that_only_gives_pages_is_read_to_the_end():
    class Pages(FakeApi):
        def answer(self, method, path, query, sent):
            start = (int(query.get("page", 1)) - 1) * int(query["per_page"])
            return self.reply([{"id": n} for n in range(120)][start : start + int(query["per_page"])])

    client = CloudflareClient(api_token="t", base_url=BASE, opener=Pages(), sleep=lambda s: None)
    assert [item["id"] for item in client.paginate("/things")] == list(range(120))
