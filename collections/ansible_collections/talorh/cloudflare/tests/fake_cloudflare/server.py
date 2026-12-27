"""A stand-in for the Cloudflare API that keeps objects in memory, so roles can be tested without an account.

    python3 tests/fake_cloudflare/server.py [port] [file.json]

It learns every path from the collection's own registry. It stores what it is sent and returns it, so it shows whether
a role sends the right requests and settles, but not whether Cloudflare accepts the values.

The file holds objects that should already be there, as [{"list": path, "body": {...}}, ...]. A GET on /requests
returns every write so far.
"""

from __future__ import annotations

import email
import json
import re
import sys
import traceback
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qsl, unquote, urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parents[5]))

from ansible_collections.talorh.cloudflare.plugins.module_utils.registry import REGISTRY

BASE = "/client/v4"
HOLE = re.compile(r"\{(\w+)\}")
ACCOUNT = {"id": "a" * 32, "name": "Example Company"}
ZONE = {"id": "b" * 32, "name": "example.com", "account": ACCOUNT, "status": "active", "plan": {"id": "enterprise"}}


def pattern(path):
    """Turn a path with placeholders into a regular expression."""
    text = (
        re.escape(path)
        .replace(r"\{", "{")
        .replace(r"\}", "}")
        .replace("{scope}", r"(?P<scope>(?:accounts|zones)/[^/]+)")
    )
    return re.compile("^" + HOLE.sub(lambda m: "(?P<%s>[^/]+)" % m.group(1), text) + "$")


MAIL_RECORDS = [{"type": "MX", "name": "example.com", "content": "route%d.mx.cloudflare.net" % n} for n in (1, 2)]
# Made from the same key as examples/files/origin.csr.
CERTIFICATE = """-----BEGIN CERTIFICATE-----
MIIBoTCCAUigAwIBAgIUM2x4WsmnkoXzPaXciNhnHZORnXEwCgYIKoZIzj0EAwIw
NzEYMBYGA1UECgwPRXhhbXBsZSBDb21wYW55MRswGQYDVQQDDBJvcmlnaW4uZXhh
bXBsZS5jb20wHhcNMjYxMjI3MDgwNzI4WhcNMzYxMjI0MDgwNzI4WjA3MRgwFgYD
VQQKDA9FeGFtcGxlIENvbXBhbnkxGzAZBgNVBAMMEm9yaWdpbi5leGFtcGxlLmNv
bTBZMBMGByqGSM49AgEGCCqGSM49AwEHA0IABP92wG+e5nrAvsnxUg/tbzkdH91B
2aUoj5nM9UWLCC2y23N/R7vEDwrNTO07kp92T6mZ48XCUB/Pes6Prcc/AzOjMjAw
MB0GA1UdDgQWBBRaBZ2bIIfm/HbMeV2+bgWxDFV3hjAPBgNVHRMBAf8EBTADAQH/
MAoGCCqGSM49BAMCA0cAMEQCIDJvxH3Op50E0L4R8J5gSDpFznY0i1oJ1GBlq2Yp
mluEAiA3zudCT3JeEyP3XkMa/060g59n9zMounrwBgrF0f9qpw==
-----END CERTIFICATE-----"""
# Settings of a zone that nobody has changed. Cloudflare lists them like the rest.
UNTOUCHED = [{"id": "ciphers", "value": [], "editable": True}, {"id": "http2", "value": "on", "editable": True}]
PERMISSIONS = ["DNS Write", "Zone Read", "Zone Versioning"]
# Things that exist in every account.
BUILT_IN = {
    "/accounts/%s/roles": ["Administrator Read Only", "DNS", "Firewall"],
    "/accounts/%s/tokens/permission_groups": PERMISSIONS,
    "/accounts/%s/iam/permission_groups": PERMISSIONS,
    "/accounts/%s/dlp/entries": ["Visa Card Number", "Mastercard Card Number", "Confidential"],
    "/accounts/%s/dlp/profiles": ["Credentials and Secrets", "Financial Information"],
}


def fill(path, values):
    """Put values into a path's placeholders."""
    return HOLE.sub(lambda m: str(values.get(m.group(1), m.group(0))), path)


class Kind:
    """The paths of one resource."""

    def __init__(self, name, definition):
        self.name = name
        self.definition = definition
        self.id_field = definition.get("id") or "id"
        self.paths = []
        for action in ("create", "read", "update", "delete"):
            if definition.get(action):
                self.paths.append((definition[action][0], definition[action][1], action))
        if definition.get("list"):
            self.paths.append(("GET", definition["list"], "list"))
        self.compiled = [(method, pattern(path), path, action) for method, path, action in self.paths]
        self.is_object = bool(definition.get("list")) or any("{id}" in path for _m, path, _a in self.paths)


class Store:
    """Everything the fake account holds."""

    def __init__(self):
        self.objects = {}
        self.settings = {}
        self.count = 0
        self.writes = []
        self.files = {}
        self.add("/accounts", ACCOUNT)
        self.add("/zones", ZONE)
        for name in PERMISSIONS:
            self.add("/user/tokens/permission_groups", {"name": name})
        self.kinds = [Kind(name, entry["definition"]) for name, entry in REGISTRY.items()]

    def route(self, method, path):
        """Return the resource and action for a request, preferring the path with the fewest placeholders."""
        found = []
        for kind in self.kinds:
            for wanted, regex, template, action in kind.compiled:
                match = regex.match(path)
                if wanted == method and match:
                    found.append((len(HOLE.findall(template)), action == "read", kind, action, match.groupdict()))
        if not found:
            return None
        _holes, _reads, kind, action, values = min(found, key=lambda f: f[:2])
        return kind, action, values

    def add(self, path, body):
        """Store an object that a role expects to find."""
        body = dict({"id": self.new_id()}, **body)
        self.objects.setdefault(path, {})[body["id"]] = body
        if path == "/accounts":
            self.fill_account(body["id"])

    def fill_account(self, account):
        """Add what every account has from the start."""
        for path, names in BUILT_IN.items():
            for name in names:
                self.add(path % account, {"name": name, "type": "predefined", "enabled": False})
        self.add("/accounts/%s/teamnet/virtual_networks" % account, {"name": "default", "is_default_network": True})
        entries = self.objects["/accounts/%s/dlp/entries" % account]
        for profile in self.objects["/accounts/%s/dlp/profiles" % account].values():
            profile["entries"] = list(entries.values())
        self.settings["/accounts/%s/zt_risk_scoring/behaviors" % account] = {
            "behaviors": {name: {"enabled": False, "risk_level": "low"} for name in ("imp_travel", "high_dlp")}
        }

    def new_id(self):
        self.count += 1
        return "%032x" % self.count

    def handle(self, method, path, body):
        """Return (status, result)."""
        if method == "GET" and path in self.objects:
            return 200, list(self.objects[path].values())
        parent, _slash, last = path.rpartition("/")
        if method == "GET" and unquote(last) in self.objects.get(parent, {}):
            return 200, self.objects[parent][unquote(last)]
        found = self.route(method, path)
        named = self.named(path) if method == "GET" else []
        if re.fullmatch(r"/zones/\w+/settings", path):
            # Every zone also has settings that nobody has touched. Things with a page of their own aren't listed here.
            named = [s for s in named if "value" in s] + [
                s for s in UNTOUCHED if s["id"] not in [n["id"] for n in named]
            ]
        untouched = [s for s in UNTOUCHED if re.fullmatch(r"/zones/\w+/settings/" + s["id"], path)]
        if method == "GET" and untouched and path not in self.settings:
            return 200, untouched[0]
        if named and (not found or found[1] != "read"):
            return 200, named
        if method == "GET" and not found and self.route("GET", path + "/anything"):
            return 200, []  # a list with nothing in it yet
        if not found:
            return 404, None
        kind, action, values = found[0], found[1], found[2]
        if kind.is_object:
            return self.change_object(kind, action, path, values, body, method)
        return self.change_setting(kind, action, path, values, body)

    def named(self, path):
        """List what was made by name in a folder, such as buckets, projects and the settings of a zone."""
        out = []
        for where, value in self.settings.items():
            folder, _slash, name = where.rpartition("/")
            if folder != path or not isinstance(value, dict):
                continue
            found = self.route("GET", where) or self.route("PUT", where)
            holes = [h for h, given in (found[2] if found else {}).items() if unquote(given) == unquote(name)]
            holes += [h.replace("_", "-") for h in holes]
            out.append(dict(dict.fromkeys(["id", "name"] + holes, unquote(name)), **value))
        return out

    def look_up(self, kind, action, path, values):
        """Return the folder an object is in and its key there. It may be named by ID or by another field."""
        holes = [h for h in HOLE.findall(kind.definition[action][1]) if h not in ("scope", "account_id", "zone_id")]
        if not holes:
            return {}, ""
        hole = holes[-1]
        last = unquote(values[hole])
        for folder in (path.rpartition("/")[0], self.folder(kind, path, values)):
            items = self.objects.get(folder, {})
            for key, item in items.items():
                if last in (key, str(item.get(hole))):
                    return items, key
        return {}, last

    def change_object(self, kind, action, path, values, body, method):
        if action == "list":
            return 200, list(self.objects.get(path, {}).values())
        items, key = self.look_up(kind, action, path, values)
        if action == "create" and key in items:
            action = "update"  # it was already there, such as an entry that comes with DLP
        if action == "create":
            if isinstance(body, list):
                body = body[0]
            body = dict(body or {})
            if kind.name == "dns_record" and self.same_record(path, body):
                return 400, None
            object_id = str(body.get(kind.id_field) or self.new_id())
            made = self.completed(kind.name, dict(body, **{kind.id_field: object_id}))
            self.objects.setdefault(self.folder(kind, path, values), {})[object_id] = made
            return 200, made
        if key not in items:
            return 404, None
        if action == "delete":
            del items[key]
            return 200, {"id": key}
        if action == "update":
            # PUT replaces an object and PATCH adds to it, apart from what only Cloudflare sets.
            sent = [f.get("wire", n) for n, f in kind.definition["fields"].items()]
            old = items[key] if method != "PUT" else {k: v for k, v in items[key].items() if k not in sent}
            items[key] = self.completed(kind.name, dict(old, **(body or {})))
        return 200, items[key]

    def same_record(self, path, body):
        """Cloudflare refuses a second record with the same name, type and content."""
        parts = ("name", "type", "content", "data")
        return any(all(r.get(p) == body.get(p) for p in parts) for r in self.objects.get(path, {}).values())

    def completed(self, name, body):
        """Add what Cloudflare adds itself: the IDs of rules, and what a policy or a certificate looks like."""
        for field, values in (REGISTRY[name].get("only") or {}).items():
            body.setdefault(field, values[0])  # what tells the user's own ones from Cloudflare's
        if body.get("phase") and isinstance(body.get("rules"), list):
            for rule in body["rules"]:
                rule.setdefault("id", self.new_id())
                rule.setdefault("ref", rule["id"])
        for policy in body.get("policies") or []:
            if isinstance(policy, dict) and set(policy) <= {"id", "precedence"}:
                policy["reusable"] = True
        for entry in body.get("shared_entries") or []:
            entry["type"] = entry.get("entry_type")
        if name == "zero_trust_dlp_integration_entry":
            body["type"] = "integration"
        if name == "account_member":
            body["user"] = {"email": body["email"]}
        if name == "origin_ca_certificate":
            body["certificate"] = CERTIFICATE
        if name == "custom_ssl":  # what it says about examples/files/www.example.com.pem
            body.update(hosts=["www.example.com"], expires_on="2036-12-24T08:13:09Z")
        return body

    def folder(self, kind, path, values):
        """Return the path that lists an object. It isn't always the one that creates it."""
        return fill(kind.definition.get("list") or path, values)

    def change_setting(self, kind, action, path, values, body):
        read = kind.definition.get("read")
        where = path
        if read and not pattern(read[1]).match(path):
            where = fill(read[1], dict(body if isinstance(body, dict) else {}, **values))
        if action == "delete":
            return (200, {}) if self.settings.pop(where, None) is not None else (404, None)
        if action == "read":
            return (200, self.settings[where]) if where in self.settings else (404, None)
        old = self.settings.get(where)
        new = dict(old, **body) if isinstance(old, dict) and isinstance(body, dict) else body
        self.settings[where] = {"status": "active"} if new in (None, {}) else new
        return 200, self.settings[where]


LIST_BY_POST = re.compile(r"(/accounts/\w+/cloudforce-one/requests(?:/[^/]+/message|/priority)?)")


class Raw(Exception):
    """An answer that isn't JSON, such as a file."""

    def __init__(self, content, headers):
        super().__init__("a file")
        self.content = content
        self.headers = headers


class Special(Store):
    """The endpoints that don't work like the rest, mostly because they take or return files."""

    ROUTES = [
        ("GET", r"/accounts/(\w+)/tunnels", "tunnels"),
        ("POST", r"(/accounts/\w+/images/v1)", "upload_image"),
        ("GET", r"(/accounts/\w+/rum/v2/[^/]+/rules)", "analytics_rules"),
        ("GET", r"/accounts/\w+/(?:cfd_tunnel|warp_connector)/([^/]+)/token", "token"),
        ("GET", r"(/accounts/\w+/gateway/lists)/([^/]+)/items", "list_items"),
        ("POST", LIST_BY_POST, "list_by_post"),
        ("GET", r"(/\w+/\w+/custom_pages/assets)", "page_assets"),
        ("GET", r"(/accounts/\w+/storage/kv/namespaces/\w+)/keys", "keys"),
        ("POST", r"(/zones/\w+/dns_records)/batch", "batch_records"),
        ("POST", r"(/zones/\w+/hold)", "hold"),
        ("PATCH", r"(/zones/\w+/hold)", "hold"),
        ("GET", r"/zones/\w+/email/routing/dns", "mail_records"),
        ("POST", r"/(zones/\w+)/email/routing/dns", "add_mail_records"),
        ("DELETE", r"/(zones/\w+)/email/routing/dns", "remove_mail_records"),
        ("PUT", r"(/accounts/\w+/workers/scripts)/([^/]+)", "upload_script"),
        ("PUT", r"(/accounts/\w+/workers/scripts/[^/]+/schedules)", "schedules"),
        ("DELETE", r"(/accounts/\w+/workers/scripts)/([^/]+)", "delete_script"),
        ("GET", r"(/accounts/\w+/workers/scripts/[^/]+)/settings", "script_settings"),
        ("GET", r"(/accounts/\w+/workers/scripts/[^/]+)/content/v2", "download"),
        ("POST", r"/accounts/\w+/workers/scripts/[^/]+/assets-upload-session", "assets"),
        ("PUT", r"(/zones/\w+/snippets/(?!snippet_rules$)([^/]+))", "upload_snippet"),
        ("GET", r"(/zones/\w+/snippets/[^/]+)/content", "download"),
        ("PUT", r"(/accounts/\w+/storage/kv/namespaces/[^/]+/values/([^/]+))", "write_value"),
        ("GET", r"(/accounts/\w+/storage/kv/namespaces/[^/]+/values/[^/]+)", "read_value"),
        ("GET", r"(/accounts/\w+/storage/kv/namespaces/[^/]+)/metadata/([^/]+)", "read_metadata"),
        ("POST", r"(/accounts/\w+/rules/lists/[^/]+/items)", "add_items"),
        ("PUT", r"(/accounts/\w+/rules/lists/[^/]+/items)", "replace_items"),
        ("DELETE", r"(/accounts/\w+/rules/lists/[^/]+/items)", "delete_items"),
        ("GET", r"/accounts/\w+/rules/lists/bulk_operations/.*", "done"),
        ("PUT", r"(/accounts/\w+/stream/[^/]+/captions/([^/]+))", "upload_captions"),
        ("GET", r"(/accounts/\w+/stream/[^/]+/captions/[^/]+)/vtt", "read_value"),
    ]

    def handle(self, method, path, body):
        for wanted, regex, name in self.ROUTES:
            match = re.fullmatch(regex, path)
            if match and wanted == method:
                return getattr(self, name)(body, *match.groups())
        return super().handle(method, path, body)

    def tunnels(self, _body, account):
        folders = ("/accounts/%s/%s" % (account, kind) for kind in ("cfd_tunnel", "warp_connector", "tunnels"))
        return 200, [item for folder in folders for item in self.objects.get(folder, {}).values()]

    def token(self, _body, _tunnel):
        return 200, "a-token"

    def list_items(self, _body, folder, name):
        found = self.objects.get(folder, {}).get(name)
        return (200, found.get("items") or []) if found else (404, None)

    def analytics_rules(self, _body, folder):
        return 200, {"rules": list(self.objects.get(folder, {}).values())}

    def list_by_post(self, _body, folder):
        return 200, list(self.objects.get(folder, {}).values())

    def hold(self, body, path):
        self.settings[path] = dict(self.settings.get(path, {}), hold=True, **(body or {}))
        return 200, self.settings[path]

    def page_assets(self, _body, folder):
        return 200, self.named(folder)

    def keys(self, _body, namespace):
        start = namespace + "/values/"
        return 200, [{"name": unquote(path[len(start) :])} for path in self.files if path.startswith(start)]

    def batch_records(self, body, folder):
        """Apply deletions, then updates, then new records, or nothing when one of them is wrong."""
        records = self.objects.setdefault(folder, {})
        changes = [
            (kind, change) for kind in ("deletes", "patches", "puts", "posts") for change in body.get(kind) or []
        ]
        if any(kind != "posts" and change["id"] not in records for kind, change in changes):
            return 404, None
        done = {"deletes": [], "patches": [], "puts": [], "posts": []}
        for kind, change in changes:
            if kind == "deletes":
                done[kind].append(records.pop(change["id"]))
                continue
            if kind == "posts":
                change = dict(change, id=self.new_id())
            old = records.get(change["id"], {}) if kind == "patches" else {}
            records[change["id"]] = dict(old, **change)
            done[kind].append(records[change["id"]])
        return 200, done

    def mail_records(self, _body):
        return 200, MAIL_RECORDS

    def add_mail_records(self, _body, zone):
        for record in MAIL_RECORDS:
            self.add("/%s/dns_records" % zone, record)
        return 200, {"enabled": True}

    def remove_mail_records(self, _body, zone):
        records = self.objects.get("/%s/dns_records" % zone, {})
        for key in [k for k, r in records.items() if r.get("type") == "MX"]:
            del records[key]
        return 200, {}

    def keep_files(self, path, body):
        self.files[path] = list(body["_files"])

    def upload_script(self, body, folder, name):
        self.keep_files("%s/%s" % (folder, name), body)
        settings = dict(body["metadata"], id=name)
        for binding in settings.get("bindings") or []:
            if binding.get("type") == "secret_text":
                binding.pop("text", None)
        self.objects.setdefault(folder, {})[name] = settings
        return 200, settings

    def delete_script(self, _body, folder, name):
        return (200, {}) if self.objects.get(folder, {}).pop(name, None) else (404, None)

    def script_settings(self, _body, path):
        folder, _slash, name = path.rpartition("/")
        found = self.objects.get(folder, {}).get(name)
        return (200, found) if found else (404, None)

    def download(self, _body, path):
        if path not in self.files:
            return 404, None
        parts = [
            b'--x\r\nContent-Disposition: form-data; name="%s"; filename="%s"\r\n\r\n%s\r\n'
            % (name.encode(), name.encode(), content)
            for name, content in self.files[path]
        ]
        first = self.files[path][0][0]
        raise Raw(
            b"".join(parts) + b"--x--\r\n", {"Content-Type": "multipart/form-data; boundary=x", "cf-entrypoint": first}
        )

    def upload_image(self, body, folder):
        image = dict(body, meta=body.pop("metadata", None))
        self.objects.setdefault(folder, {})[body["id"]] = image
        return 200, image

    def schedules(self, body, path):
        self.settings[path] = {"schedules": body}
        return 200, self.settings[path]

    def assets(self, _body):
        return 200, {"jwt": "assets-token", "buckets": []}

    def upload_snippet(self, body, path, name):
        self.keep_files(path, body)
        self.settings[path] = {"snippet_name": name}
        return 200, self.settings[path]

    def write_value(self, body, path, _name):
        self.files[path] = body
        return 200, {}

    def read_value(self, _body, path):
        if path not in self.files:
            return 404, None
        raise Raw(str(self.files[path]["value"]).encode(), {"Content-Type": "text/plain"})

    def read_metadata(self, _body, namespace, name):
        found = self.files.get("%s/values/%s" % (namespace, name))
        return (200, found.get("metadata")) if found else (404, None)

    def upload_captions(self, body, path, language):
        self.files[path] = {"value": body["_files"][0][1].decode()}
        self.settings[path] = {"language": language, "status": "ready"}
        return 200, self.settings[path]

    def add_items(self, body, path):
        for item in body:
            self.add(path, item)
        return 200, {"operation_id": "1"}

    def replace_items(self, body, path):
        self.objects[path] = {}
        return self.add_items(body, path)

    def delete_items(self, body, path):
        for item in body["items"]:
            self.objects.get(path, {}).pop(item["id"], None)
        return 200, {"operation_id": "1"}

    def done(self, _body):
        return 200, {"status": "completed"}


def form(content, content_type):
    """Turn an uploaded form into a dictionary, with its files under _files."""
    message = email.message_from_bytes(b"Content-Type: " + content_type.encode() + b"\r\n\r\n" + content)
    out = {"_files": []}
    for part in message.get_payload():
        name, value = part.get_param("name", header="content-disposition"), part.get_payload(decode=True)
        filename = part.get_filename()
        if filename and part.get_content_type() != "application/json":
            out["_files"].append((filename, value.rstrip(b"\r\n") if value.endswith(b"\r\n") else value))
            continue
        try:
            out[name] = json.loads(value)
        except ValueError:
            out[name] = value.decode()
    return out


def page(items, query):
    """Return one page of a list and what Cloudflare says about it. A name and a type narrow the list first."""
    for name in ("name", "type"):
        if name in query:
            items = [
                i
                for i in items
                if not isinstance(i, dict) or str(i.get(name, query[name])).lower() == query[name].lower()
            ]
    size, number = int(query["per_page"]), int(query.get("page", 1))
    info = {"page": number, "per_page": size, "count": len(items[(number - 1) * size : number * size])}
    info.update(total_count=len(items), total_pages=-(-len(items) // size))
    return items[(number - 1) * size : number * size], info


class Handler(BaseHTTPRequestHandler):
    """Answer with Cloudflare's envelope."""

    store = Special()

    def body(self):
        size = int(self.headers.get("Content-Length") or 0)
        content = self.rfile.read(size) if size else b""
        kind = self.headers.get("Content-Type") or ""
        if kind.startswith("multipart/"):
            return form(content, kind)
        return json.loads(content) if content else None

    def answer(self):
        path, query = urlsplit(self.path).path, dict(parse_qsl(urlsplit(self.path).query))
        path = path[len(BASE) :] if path.startswith(BASE) else path
        body = self.body()
        if body is None and query and self.command != "GET":
            body = {name: {"true": True, "false": False}.get(value, value) for name, value in query.items()}
        if path == "/requests":
            return self.reply(200, self.store.writes)
        if not (self.headers.get("Authorization") or "").startswith("Bearer ") and not self.headers.get("X-Auth-Key"):
            return self.reply(401, None, "Authentication error")
        try:
            status, result = self.store.handle(self.command, path, body)
        except Raw as raw:
            return self.write(200, raw.content, raw.headers)
        except Exception:
            return self.reply(400, None, traceback.format_exc()[-600:])
        if self.command != "GET" and not LIST_BY_POST.fullmatch(path):
            self.store.writes.append([self.command, path, status])
        info = {}
        if self.command == "GET" and isinstance(result, list) and "per_page" in query:
            result, info = page(result, query)
        return self.reply(
            status, result, "%s: %s %s" % ("not found" if status == 404 else "refused", self.command, path), info
        )

    def reply(self, status, result, problem="", info=None):
        errors = [] if status == 200 else [{"code": 1000, "message": problem}]
        answer = dict(success=status == 200, errors=errors, messages=[], result=result)
        if info:
            answer["result_info"] = info
        content = json.dumps(answer, default=repr)
        self.write(status, content.encode(), {"Content-Type": "application/json"})

    def write(self, status, content, headers):
        self.send_response(status)
        for name, value in headers.items():
            self.send_header(name, value)
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    do_GET = do_POST = do_PUT = do_PATCH = do_DELETE = answer

    def log_message(self, format, *args):
        sys.stderr.write("%s\n" % (format % args))


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8787
    if len(sys.argv) > 2:
        for item in json.loads(Path(sys.argv[2]).read_text(encoding="utf-8")):
            Handler.store.add(item["list"], item["body"])
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()


if __name__ == "__main__":
    main()
