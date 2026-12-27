"""HTTP client for the Cloudflare API, built only on ansible-core and the standard library."""

from __future__ import annotations

import json
import random
import time
from http.client import HTTPException
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode, urlsplit

from ansible.module_utils.basic import env_fallback
from ansible.module_utils.common.text.converters import to_bytes, to_native, to_text
from ansible.module_utils.urls import Request

DEFAULT_BASE_URL = "https://api.cloudflare.com/client/v4"
USER_AGENT = "ansible-collection-cloudflare"
MAX_WAIT = 120
MAX_REPLY = 256 << 20
PAGE_SIZE = 50
RETRY_ALWAYS = (429,)
RETRY_SAFE = (500, 502, 503, 504, 520, 521, 522, 523, 524)
SAFE_METHODS = ("GET", "PUT", "DELETE")
UNREACHABLE_RETRIES = 2
LOCAL_HOSTS = ("localhost", "127.0.0.1", "::1")


def auth_argument_spec():
    """Return the connection options every module shares."""
    return dict(
        api_token=dict(type="str", no_log=True, fallback=(env_fallback, ["CLOUDFLARE_API_TOKEN"])),
        api_key=dict(type="str", no_log=True, fallback=(env_fallback, ["CLOUDFLARE_API_KEY"])),
        api_email=dict(type="str", fallback=(env_fallback, ["CLOUDFLARE_EMAIL"])),
        api_base_url=dict(type="str", default=DEFAULT_BASE_URL, fallback=(env_fallback, ["CLOUDFLARE_BASE_URL"])),
        api_timeout=dict(type="int", default=60),
        api_retries=dict(type="int", default=5),
        ca_path=dict(type="path"),
        validate_certs=dict(type="bool", default=True),
    )


class CloudflareError(Exception):
    """An API call that failed, with what is needed to explain it."""

    def __init__(self, message, status=None, errors=None, method=None, path=None, ray_id=None):
        super().__init__(message)
        self.message = message
        self.status = status
        self.errors = errors or []
        self.method = method
        self.path = path
        self.ray_id = ray_id

    @property
    def codes(self):
        return [e.get("code") for e in self.errors if isinstance(e, dict)]

    def as_result(self):
        """Return the fields a module adds to fail_json."""
        request = "%s %s" % (self.method, self.path) if self.method else None
        found = dict(status=self.status, errors=self.errors, request=request, ray_id=self.ray_id)
        return dict((k, v) for k, v in found.items() if v)


def describe_errors(errors):
    """Join Cloudflare's error list, including nested causes, into one line."""
    parts = []
    for error in errors or []:
        if not isinstance(error, dict):
            parts.append(to_native(error))
            continue
        text = to_native(error.get("message") or "unknown error")
        if error.get("code"):
            text = "%s (code %s)" % (text, error["code"])
        pointer = (error.get("source") or {}).get("pointer") if isinstance(error.get("source"), dict) else None
        if pointer:
            text = "%s at %s" % (text, pointer)
        chain = describe_errors(error.get("error_chain"))
        parts.append("%s: %s" % (text, chain) if chain else text)
    return "; ".join(parts)


def hint(status, codes, message=""):
    """Suggest the usual fix for a failed call."""
    if status == 403 or "not_enabled" in message:
        return (
            "The token may lack a permission listed in the module's documentation, "
            "or your plan may not include this feature."
        )
    if status == 401 or 10000 in codes:
        return "Check that the API token is correct, active and allowed from this address."
    return ""


class CloudflareClient:
    """Send requests to the Cloudflare API with authentication, retries and paging."""

    def __init__(
        self,
        api_token=None,
        api_key=None,
        api_email=None,
        base_url=DEFAULT_BASE_URL,
        timeout=60,
        retries=5,
        validate_certs=True,
        ca_path=None,
        opener=None,
        sleep=time.sleep,
        jitter=random.random,
    ):
        if api_token:
            self.auth = {"Authorization": "Bearer %s" % api_token}
        elif api_key and api_email:
            self.auth = {"X-Auth-Key": api_key, "X-Auth-Email": api_email}
        else:
            raise CloudflareError(
                "No Cloudflare credentials. Set api_token or the CLOUDFLARE_API_TOKEN environment variable."
            )
        self.base_url = (base_url or DEFAULT_BASE_URL).rstrip("/")
        address = urlsplit(self.base_url)
        if address.scheme != "https" and address.hostname not in LOCAL_HOSTS:
            # Anything else would send the token where it can be read on the way.
            raise CloudflareError("api_base_url must start with https://. Plain http only works for localhost.")
        self.timeout = timeout
        self.retries = retries
        self.validate_certs = validate_certs
        self.ca_path = ca_path
        self.opener = opener or self._open
        self.sleep = sleep
        self.jitter = jitter

    @classmethod
    def from_params(cls, params, **kwargs):
        return cls(
            api_token=params.get("api_token"),
            api_key=params.get("api_key"),
            api_email=params.get("api_email"),
            base_url=params.get("api_base_url"),
            timeout=params.get("api_timeout") or 60,
            retries=params.get("api_retries") if params.get("api_retries") is not None else 5,
            validate_certs=params.get("validate_certs", True),
            ca_path=params.get("ca_path"),
            **kwargs,
        )

    def _open(self, method, url, headers, body):
        """Send one request and return (status, headers, bytes) whatever the status."""
        try:
            response = Request().open(
                method,
                url,
                data=body,
                headers=headers,
                timeout=self.timeout,
                validate_certs=self.validate_certs,
                ca_path=self.ca_path,
                http_agent=USER_AGENT,
                follow_redirects="none",
            )
        except HTTPError as error:
            return error.code, dict((k.lower(), v) for k, v in error.headers.items()), read_all(error)
        with response:
            return response.getcode(), dict((k.lower(), v) for k, v in response.headers.items()), read_all(response)

    def _wait(self, attempt, headers):
        asked = (headers or {}).get("retry-after")
        try:
            delay = float(asked)
        except (TypeError, ValueError):
            delay = min(2**attempt, 30) + self.jitter()
        self.sleep(max(0, min(delay, MAX_WAIT)))

    def send(self, method, path, query=None, body=None, headers=None, content_type="application/json"):
        """Send a request, retrying when it is safe, and return (status, headers, bytes)."""
        url = self.base_url + path
        if query:
            url += "?" + urlencode(
                [(k, _query_value(v)) for k, v in sorted(query.items()) if v is not None], doseq=True
            )
        sent = dict(self.auth)
        sent["Accept"] = "application/json"
        if body is not None:
            if not isinstance(body, bytes):
                body = to_bytes(json.dumps(body))
            sent["Content-Type"] = content_type
        sent.update(headers or {})

        attempt = 0
        while True:
            try:
                status, received, content = self.opener(method, url, sent, body)
            except (URLError, OSError, HTTPException) as error:
                # Nothing answered at all. Twice more is enough to get past a blip without a long wait for a typo.
                if method in SAFE_METHODS and attempt < min(self.retries, UNREACHABLE_RETRIES):
                    self._wait(attempt, None)
                    attempt += 1
                    continue
                reason = getattr(error, "reason", None) or error
                raise CloudflareError(
                    "Could not reach the Cloudflare API: %s" % to_native(reason), method=method, path=path
                )
            again = (
                status in RETRY_ALWAYS
                or (status in RETRY_SAFE and method in SAFE_METHODS)
                or (status == 409 and b"retry" in content.lower())  # another change is still being saved
            )
            if again and attempt < self.retries:
                self._wait(attempt, received)
                attempt += 1
                continue
            return status, received, content

    def request(self, method, path, query=None, body=None, **kwargs):
        """Return the whole decoded reply, or raise CloudflareError."""
        status, headers, content = self.send(method, path, query=query, body=body, **kwargs)
        text = to_text(content, errors="surrogate_or_replace")
        try:
            reply = json.loads(text) if text.strip() else {}
        except ValueError:
            reply = None
        envelope = isinstance(reply, dict) and "success" in reply
        if status < 500 and reply is None and "text/html" in (headers.get("content-type") or "").lower():
            # A proxy or a sign-in page answered, not Cloudflare's API.
            raise CloudflareError(
                "%s answered with a web page, not the Cloudflare API. Check api_base_url and any proxy."
                % self.base_url,
                status=status,
                method=method,
                path=path,
            )
        if 200 <= status < 300 and (not envelope or reply["success"]):
            return reply if reply is not None else {"result": text}
        raise self._failure(method, path, status, headers, reply, text)

    def download(self, path, query=None, headers=None):
        """Return a file's headers and bytes, or None when there is no such file."""
        status, received, content = self.send(
            "GET", path, query=query, headers=dict({"Accept": "*/*"}, **headers or {})
        )
        if status == 404:
            return None
        if not 200 <= status < 300:
            text = to_text(content, errors="surrogate_or_replace")
            try:
                reply = json.loads(text)
            except ValueError:
                reply = None
            raise self._failure("GET", path, status, received, reply, text)
        return received, content

    def _failure(self, method, path, status, headers, reply, text):
        """Return an error that says what went wrong and what to check."""
        errors = reply.get("errors") if isinstance(reply, dict) else None
        errors = errors if isinstance(errors, list) else ([errors] if errors else [])
        detail = describe_errors(errors)
        if not detail:
            detail = text.strip()[:300] if reply is None and "<html" not in text.lower() else "no details given"
        if 300 <= status < 400:
            # Redirects aren't followed, because the token would go along to an address the user didn't choose.
            detail = "%s redirects to %s. Check api_base_url" % (
                self.base_url,
                headers.get("location") or "another address",
            )
        failure = CloudflareError(detail, status, errors, method, path, headers.get("cf-ray"))
        advice = hint(status, failure.codes, failure.message)
        failure.message = "Cloudflare API error %s: %s" % (status, detail) + (". " + advice if advice else "")
        failure.args = (failure.message,)
        return failure

    def result(self, method, path, query=None, body=None, **kwargs):
        """Return the reply's result, for endpoints with or without the standard envelope."""
        reply = self.request(method, path, query=query, body=body, **kwargs)
        return reply["result"] if isinstance(reply, dict) and "result" in reply else reply

    def get_or_none(self, path, query=None, **kwargs):
        """Return an object, or None when Cloudflare says it doesn't exist."""
        try:
            return self.result("GET", path, query=query, **kwargs)
        except CloudflareError as error:
            if error.status == 404:
                return None
            raise

    def paginate(self, path, query=None, **kwargs):
        """Yield every item of a list, following page numbers or cursors."""
        query = dict(query or {})
        query.setdefault("per_page", PAGE_SIZE)
        seen_cursors = set()
        page = 1
        previous = None
        while True:
            reply = self._list_page(path, query, **kwargs)
            items = _items(reply)
            if page > 1 and items == previous:
                return  # the list ignores the page number and sent everything again
            previous = items
            yield from items
            info = reply.get("result_info") if isinstance(reply, dict) else None
            info = info if isinstance(info, dict) else {}
            token = info.get("next_page_token")
            cursor = info.get("cursor") or (info.get("cursors") or {}).get("after") or token
            if cursor:
                if cursor in seen_cursors or not items:
                    return
                seen_cursors.add(cursor)
                query["page_token" if token else "cursor"] = cursor
                continue
            page += 1
            total = _total_pages(info)
            if not items or (total is not None and page > total):
                return
            if total is None and len(items) != int(info.get("per_page") or query.get("per_page") or 0):
                return  # no totals, and this isn't one full page, so the list has no more or doesn't use pages
            query["page"] = page

    def _list_page(self, path, query, **kwargs):
        try:
            return self.request("GET", path, query=query, **kwargs)
        except CloudflareError as error:
            # Some lists take no paging options, or cap the page size below the usual 50.
            if error.status not in (400, 422) or "per_page" not in query or "page" in query or "cursor" in query:
                raise
            query.pop("per_page")
            return self.request("GET", path, query=query, **kwargs)


def _total_pages(info):
    if info.get("total_pages") is not None:
        return info["total_pages"]
    size, total = info.get("per_page"), info.get("total_count")
    if size and total is not None:
        return -(-total // size)
    return None  # the reply doesn't say


def _items(reply):
    """Find the list in a reply. A few endpoints nest it one level down."""
    result = reply.get("result", reply.get("data", reply)) if isinstance(reply, dict) else reply
    if isinstance(result, list):
        return result
    if isinstance(result, dict):
        lists = [v for v in result.values() if isinstance(v, list)]
        if len(lists) == 1:
            return lists[0]
        only = list(result.values())[0] if len(result) == 1 else None
        if isinstance(only, dict) and only and all(isinstance(v, dict) for v in only.values()):
            return list(only.values())  # such as {"variants": {"hero": {"id": "hero"}}}
    return []


def _query_value(value):
    if isinstance(value, bool):
        return "true" if value else "false"
    return value


def read_all(response):
    """Read a reply, and stop at a size that nothing in the API comes near, so a wrong address can't fill the memory."""
    content = response.read(MAX_REPLY + 1) or b""
    if len(content) > MAX_REPLY:
        raise CloudflareError(
            "The reply is larger than %d MB, so it isn't from the Cloudflare API." % (MAX_REPLY >> 20)
        )
    return content


def quote_segment(value):
    """Escape a value for use as one URL path segment. A segment that would move to another path is refused."""
    text = to_text(value)
    if text in ("", ".", ".."):
        raise CloudflareError("%r can't be used as part of an API path." % text)
    return quote(text, safe="")
