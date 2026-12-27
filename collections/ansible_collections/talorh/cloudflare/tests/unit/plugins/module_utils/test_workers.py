from __future__ import annotations

import base64
import json

import pytest

from ansible_collections.talorh.cloudflare.plugins.module_utils import multipart
from ansible_collections.talorh.cloudflare.plugins.module_utils.client import CloudflareClient
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import ResourceError
from ansible_collections.talorh.cloudflare.plugins.module_utils.workers import (
    PagesProject,
    WorkerDeployment,
    WorkerScript,
    WorkerVersion,
)
from ansible_collections.talorh.cloudflare.plugins.modules import (
    pages_project,
    worker_version,
    workers_deployment,
    workers_script,
)
from ansible_collections.talorh.cloudflare.tests.unit.plugins.module_utils.fake_api import BASE, error

ACCOUNT = "a" * 32
SCRIPT = "/accounts/%s/workers/scripts/shop" % ACCOUNT
CODE = "export default {}\n"


def make(kind, module, api, check_mode=False, **params):
    client = CloudflareClient(api_token="t", base_url=BASE, opener=api, sleep=lambda s: None)
    made = kind(client, module.DEFINITION, dict(dict(account_id=ACCOUNT, state="present"), **params), check_mode)
    made.prepare()
    return made


class Workers:
    """One Worker, stored the way Cloudflare stores it."""

    def __init__(self, settings=None, files=None, main="index.js", tag=None):
        self.settings = settings
        self.files = files or {}
        self.main = main
        self.migration_tag = tag
        self.uploads = []
        self.requests = []
        self.static = {}

    def reply(self, result):
        return 200, {}, json.dumps({"success": True, "result": result}).encode()

    def __call__(self, method, url, headers, body):
        path = url[len(BASE) :]
        self.requests.append((method, path, headers, body))
        if path.endswith("/assets-upload-session"):
            manifest = json.loads(body)["manifest"]
            wanted = [entry["hash"] for entry in manifest.values() if entry["hash"] not in self.static]
            return self.reply({"jwt": "session" if wanted else "done", "buckets": [[w] for w in wanted]})
        if "/workers/assets/upload" in path:
            for item in multipart.split(body, headers["Content-Type"]):
                self.static[item["name"]] = base64.b64decode(item["content"])
            return self.reply({"jwt": "done"})
        if path.startswith("/accounts/%s/workers/scripts?" % ACCOUNT):
            return self.reply([{"id": "shop", "migration_tag": self.migration_tag}])
        if method == "PUT":
            return self.upload(body, headers["Content-Type"])
        if method == "DELETE":
            self.settings = None
            return self.reply(None)
        if self.settings is None:
            return error(404, 10007, "This Worker does not exist on your account.")
        if path.endswith("/content/v2"):
            parts = [multipart.part(n, c, n, "application/javascript+module") for n, c in self.files.items()]
            content, kind = multipart.encode(parts)
            return 200, {"content-type": kind, "cf-entrypoint": self.main}, content
        return self.reply(self.settings)

    def upload(self, body, kind):
        parts = multipart.split(body, kind)
        metadata = json.loads(parts[0]["content"])
        self.uploads.append(metadata)
        self.files = dict((p["name"], p["content"]) for p in parts[1:])
        self.main = metadata.get("main_module")
        before = dict((b["name"], b) for b in (self.settings or {}).get("bindings") or [])
        kept = [before[b["name"]] if b["type"] == "inherit" else b for b in metadata["bindings"]]
        shown = [dict((k, v) for k, v in b.items() if not (b["type"] == "secret_text" and k == "text")) for b in kept]
        left = ("main_module", "assets", "keep_assets", "migrations")
        self.settings = dict((k, v) for k, v in metadata.items() if k not in left)
        self.settings["bindings"] = shown
        return self.reply({"id": "shop"})


def script(api, check_mode=False, **params):
    params.setdefault("files", [{"name": "index.js", "content": CODE}])
    return make(WorkerScript, workers_script, api, check_mode, script_name="shop", **params)


def test_a_worker_is_uploaded_once():
    api = Workers()
    options = dict(compatibility_date="2026-12-01", bindings=[{"type": "plain_text", "name": "STAGE", "text": "1"}])
    changed, before, after = script(api, **options).present()
    assert (changed, before) == (True, None)
    assert after["files"] == [{"name": "index.js", "content": CODE}]
    assert api.uploads == [
        {
            "main_module": "index.js",
            "compatibility_date": "2026-12-01",
            "bindings": [{"type": "plain_text", "name": "STAGE", "text": "1"}],
            "annotations": {},
        }
    ]
    assert script(api, **options).present()[0] is False
    assert len(api.uploads) == 1


def test_check_mode_uploads_nothing():
    api = Workers()
    assert script(api, check_mode=True).present()[0] is True
    assert api.uploads == []


def test_changed_code_keeps_the_settings_that_were_left_out():
    secret = {"type": "secret_text", "name": "KEY"}
    api = Workers({"compatibility_date": "2026-01-01", "logpush": True, "bindings": [secret]}, {"index.js": b"old"})
    changed, before, _after = script(api).present()
    assert changed is True
    assert before["files"][0]["content"] == "old"
    sent = api.uploads[0]
    assert (sent["compatibility_date"], sent["logpush"]) == ("2026-01-01", True)
    assert sent["bindings"] == [{"type": "inherit", "name": "KEY"}]


def test_a_secret_is_sent_as_text_and_then_left_alone():
    api = Workers()
    binding = {"type": "secret_text", "name": "KEY", "secret": "s3cret"}
    script(api, bindings=[binding]).present()
    assert api.uploads[0]["bindings"] == [{"type": "secret_text", "name": "KEY", "text": "s3cret"}]
    assert script(api, bindings=[dict(binding, secret="other")]).present()[0] is False
    assert script(api, bindings=[dict(binding, secret="other")], update_secrets="always").present()[0] is True
    assert api.uploads[1]["bindings"][0]["text"] == "other"


def test_a_secret_named_without_a_value_is_kept():
    api = Workers({"bindings": [{"type": "secret_text", "name": "KEY"}]}, {"index.js": b"old"})
    script(api, bindings=[{"type": "secret_text", "name": "KEY"}]).present()
    assert api.uploads[0]["bindings"] == [{"type": "inherit", "name": "KEY"}]


@pytest.mark.parametrize(
    "binding, message",
    [
        ({"type": "secret_text", "name": "KEY", "text": "x"}, "in secret, not text"),
        ({"type": "secret_text", "name": "KEY"}, "no secret with that name"),
        ({"type": "plain_text", "name": "KEY", "secret": "x"}, "must be secret_text"),
    ],
)
def test_a_secret_in_the_wrong_place_is_refused(binding, message):
    with pytest.raises(ResourceError, match=message):
        script(Workers(), bindings=[binding]).present()


def test_removing_a_binding_uploads_again():
    kept = {"type": "plain_text", "name": "A", "text": "1"}
    api = Workers({"bindings": [kept, dict(kept, name="B")]}, {"index.js": CODE.encode()})
    assert script(api, bindings=[kept]).present()[0] is True
    assert api.uploads[0]["bindings"] == [kept]


def test_files_are_read_from_disk_and_binary_ones_compare_by_checksum(tmp_path):
    code, wasm = tmp_path / "index.js", tmp_path / "add.wasm"
    code.write_text(CODE)
    wasm.write_bytes(b"\x00asm\xff")
    files = [{"name": "index.js", "src": str(code)}, {"name": "add.wasm", "src": str(wasm)}]
    api = Workers()
    after = script(api, files=files).present()[2]
    assert after["files"][1]["content"].startswith("sha256:")
    assert script(api, files=files).present()[0] is False
    wasm.write_bytes(b"\x00asm\xfe")
    assert script(api, files=files).present()[0] is True


def test_a_missing_file_has_a_clear_message(tmp_path):
    with pytest.raises(ResourceError, match="Can't read .*gone.js"):
        script(Workers(), files=[{"name": "index.js", "src": str(tmp_path / "gone.js")}]).present()


def test_static_files_are_uploaded_only_when_they_change(tmp_path):
    (tmp_path / "css").mkdir()
    (tmp_path / "index.html").write_text("<h1>hi</h1>")
    (tmp_path / "css" / "a.css").write_text("body{}")
    options = dict(assets={"directory": str(tmp_path), "config": {"not_found_handling": "404-page"}})
    api = Workers()
    assert script(api, **options).present()[0] is True
    assert api.uploads[0]["assets"] == {"jwt": "done", "config": {"not_found_handling": "404-page"}}
    assert sorted(api.static.values()) == [b"<h1>hi</h1>", b"body{}"]
    upload = next(r for r in api.requests if "/workers/assets/upload" in r[1])
    assert upload[2]["Authorization"] == "Bearer session"
    assert script(api, **options).present()[0] is False
    (tmp_path / "index.html").write_text("<h1>bye</h1>")
    assert script(api, **options).present()[0] is True


def test_static_files_are_kept_when_only_the_code_changes():
    settings = {"annotations": {"workers/tag": "assets-1"}, "bindings": [{"type": "assets", "name": "ASSETS"}]}
    api = Workers(settings, {"index.js": b"old"})
    script(api).present()
    assert api.uploads[0]["keep_assets"] is True
    assert api.uploads[0]["annotations"] == {"workers/tag": "assets-1"}


def test_migrations_run_once():
    migrations = {"new_tag": "v2", "new_sqlite_classes": ["Cart"]}
    api = Workers({"bindings": []}, {"index.js": CODE.encode()}, tag="v1")
    assert script(api, migrations=migrations).present()[0] is True
    assert api.uploads[0]["migrations"] == dict(migrations, old_tag="v1")
    api.migration_tag = "v2"
    assert script(api, migrations=migrations).present()[0] is False
    assert script(api, migrations=migrations, logpush=True).present()[0] is True
    assert "migrations" not in api.uploads[1]


def test_deleting_a_worker():
    api = Workers({"bindings": []}, {"index.js": b"old"})
    gone = {"directory": "/no/such/folder"}
    assert script(api, force=True, state="absent", assets=gone).absent()[0] is True
    assert api.requests[-1][:2] == ("DELETE", SCRIPT + "?force=true")
    assert script(api, state="absent").absent()[0] is False


VERSIONS = "/accounts/%s/workers/workers/%s/versions" % (ACCOUNT, "c" * 32)


class Versions:
    def __init__(self):
        self.versions = []

    def __call__(self, method, url, headers, body):
        path = url[len(BASE) :].split("?")[0]
        if method == "POST":
            sent = json.loads(body)
            self.versions.append(dict(sent, id="v%d" % (len(self.versions) + 1), number=len(self.versions) + 1))
            result = self.versions[-1]
        elif path == VERSIONS:
            result = [{"id": v["id"], "number": v["number"]} for v in self.versions]
        else:
            result = next(v for v in self.versions if path.endswith("/" + v["id"]))
        return 200, {}, json.dumps({"success": True, "result": result}).encode()


def test_a_version_is_only_created_when_something_changed():
    api = Versions()

    def upload(code):
        modules = [{"name": "index.js", "content": code}]
        return make(WorkerVersion, worker_version, api, worker_id="c" * 32, modules=modules).present()

    assert upload("one")[0] is True
    assert api.versions[0]["modules"][0] == {
        "name": "index.js",
        "content_type": "application/javascript+module",
        "content_base64": base64.b64encode(b"one").decode(),
    }
    changed, _before, after = upload("one")
    assert (changed, after["id"]) == (False, "v1")
    assert upload("two")[2]["id"] == "v2"


def test_a_deployment_is_only_created_when_the_split_changed():
    current = {"id": "d1", "strategy": "percentage", "versions": [{"version_id": "v1", "percentage": 100}]}
    sent = []

    def api(method, _url, _headers, body):
        if method == "POST":
            sent.append(json.loads(body))
            return 200, {}, json.dumps({"success": True, "result": dict(sent[-1], id="d2")}).encode()
        return 200, {}, json.dumps({"success": True, "result": {"deployments": [current]}}).encode()

    def deploy(*versions):
        split = [{"version_id": v, "percentage": p} for v, p in versions]
        options = dict(script_name="shop", strategy="percentage", versions=split, note="Release 12")
        return make(WorkerDeployment, workers_deployment, api, **options).present()

    assert deploy(("v1", 100))[0] is False
    assert deploy(("v1", 90), ("v2", 10))[0] is True
    assert sent[0]["annotations"] == {"workers/message": "Release 12"}


def pages(api, variables, **params):
    stages = {"production": {"env_vars": variables}}
    options = dict(name="docs", production_branch="main", deployment_configs=stages, **params)
    return make(PagesProject, pages_project, api, **options)


class Pages:
    def __init__(self, variables):
        self.project = {
            "name": "docs",
            "production_branch": "main",
            "deployment_configs": {"production": {"env_vars": variables}, "preview": {}},
        }
        self.sent = []

    def __call__(self, method, url, headers, body):
        if method == "PATCH":
            self.sent.append(json.loads(body))
        return 200, {}, json.dumps({"success": True, "result": self.project}).encode()


def test_a_pages_variable_that_is_left_out_is_removed():
    api = Pages({"A": {"type": "plain_text", "value": "1"}, "B": {"type": "secret_text", "value": ""}})
    assert pages(api, {"A": {"type": "plain_text", "value": "1"}}).present()[0] is True
    assert api.sent[0]["deployment_configs"]["production"]["env_vars"]["B"] is None


def test_a_pages_secret_is_not_sent_again():
    api = Pages({"B": {"type": "secret_text", "value": ""}})
    variables = {"B": {"type": "secret_text", "secret": "s3cret"}}
    assert pages(api, variables).present()[0] is False
    assert pages(api, variables, update_secrets="always").present()[0] is True
    sent = api.sent[0]["deployment_configs"]["production"]["env_vars"]
    assert sent == {"B": {"type": "secret_text", "value": "s3cret"}}


def test_an_empty_pages_variable_can_be_changed():
    api = Pages({"A": {"type": "plain_text", "value": ""}})
    assert pages(api, {"A": {"type": "plain_text", "value": "1"}}).present()[0] is True


def test_a_worker_is_read_without_saying_which():
    # resource_info reads an object with get(), so what find() knows about Workers has to be there too.
    api = Workers(settings={"compatibility_date": "2026-12-01"}, files={"index.js": CODE})
    found = make(WorkerScript, workers_script, api, script_name="shop").get(None)
    assert found["script_name"] == "shop" and found["files"] == [{"name": "index.js", "content": CODE}]


def test_a_worker_can_only_be_uploaded_with_its_files():
    api = Workers(settings={}, files={"index.js": CODE})
    with pytest.raises(ResourceError, match="needs files"):
        make(WorkerScript, workers_script, api, script_name="shop").call("create", body={})
    assert [r[0] for r in api.requests] == []
