"""Workers and Pages. A Worker is uploaded as one version made of code, settings, bindings and static assets."""

from __future__ import annotations

import base64
import hashlib
import json
import mimetypes
import os

from ansible.module_utils.common.text.converters import to_bytes, to_text

from ansible_collections.talorh.cloudflare.plugins.module_utils import multipart
from ansible_collections.talorh.cloudflare.plugins.module_utils.client import quote_segment
from ansible_collections.talorh.cloudflare.plugins.module_utils.fields import merge, writable
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import Resource, ResourceError

CONTENT_TYPES = {
    ".js": "application/javascript+module",
    ".mjs": "application/javascript+module",
    ".cjs": "application/javascript",
    ".py": "text/x-python",
    ".wasm": "application/wasm",
    ".map": "application/source-map",
    ".txt": "text/plain",
    ".html": "text/plain",
    ".sql": "text/plain",
}
SHOWN_SIZE = 20000
ASSETS_TAG = "assets-"


def content_type(name):
    return CONTENT_TYPES.get(os.path.splitext(name)[1].lower(), "application/octet-stream")


def read_file(path):
    try:
        with open(path, "rb") as handle:
            return handle.read()
    except OSError as error:
        raise ResourceError("Can't read %s: %s" % (path, error.strerror))


def file_bytes(item):
    """Return the content of a file option, which is given as text or as a path."""
    if item.get("src"):
        return read_file(item["src"])
    if item.get("content") is None:
        raise ResourceError("Set content or src for the file %s." % item["name"])
    return to_bytes(item["content"])


def shown(content):
    """Return a file's content for comparing and for --diff: short text as it is, anything else as a checksum."""
    if len(content) <= SHOWN_SIZE:
        try:
            return content.decode("utf-8")
        except UnicodeDecodeError:
            pass
    return "sha256:" + hashlib.sha256(content).hexdigest()


def with_secrets(module_options, wanted, current, key):
    """Move the value of each secret into the option the API uses, and check that a new secret has a value.

    Plain variables and secrets share one option in the API. They are separate here, so that Ansible hides the secret
    ones without also hiding every "1" or "true" in the output.
    """
    there = dict((b["name"], b) for b in current)
    for options, item in zip(module_options, wanted):
        name = options["name"]
        if options.get("type") != "secret_text":
            if options.get("secret") is not None:
                raise ResourceError("%s has a secret, so its type must be secret_text." % name)
            continue
        if item.get(key) is not None:
            raise ResourceError(
                "Put the value of %s in secret, not %s. Ansible keeps it out of logs there." % (name, key)
            )
        if options.get("secret") is not None:
            item[key] = options["secret"]
        elif there.get(name, {}).get("type") != "secret_text":
            raise ResourceError("Set secret for %s. There is no secret with that name to keep." % name)


def bindings_of(current):
    return (current or {}).get("bindings") or []


class Assets:
    """The static files of a Worker."""

    def __init__(self, options):
        self.directory = options["directory"]
        self.config = dict((k, v) for k, v in (options.get("config") or {}).items() if v is not None)
        if not os.path.isdir(self.directory):
            raise ResourceError("The assets directory %s doesn't exist." % self.directory)
        self.files = {}
        for folder, _folders, names in os.walk(self.directory):
            for name in names:
                path = os.path.join(folder, name)
                key = "/" + os.path.relpath(path, self.directory).replace(os.sep, "/")
                self.files[key] = path
        self.manifest = {}
        for key, path in self.files.items():
            content = read_file(path)
            # The extension counts, because two files with the same content can need different content types.
            kind = to_bytes(os.path.splitext(key)[1])
            self.manifest[key] = {"hash": hashlib.sha256(content + kind).hexdigest()[:32], "size": len(content)}

    @property
    def tag(self):
        """A fingerprint of the files and their settings, kept with the version because the API never returns them."""
        text = json.dumps([self.manifest, self.config], sort_keys=True)
        return ASSETS_TAG + hashlib.sha256(to_bytes(text)).hexdigest()[:16]

    def upload(self, client, account, script):
        """Upload the files Cloudflare doesn't have yet, and return the token that stands for all of them."""
        path = "/accounts/%s/workers/scripts/%s/assets-upload-session" % (quote_segment(account), quote_segment(script))
        session = client.result("POST", path, body={"manifest": self.manifest})
        done = session["jwt"]
        by_hash = dict((entry["hash"], key) for key, entry in self.manifest.items())
        for bucket in session.get("buckets") or []:
            parts = []
            for digest in bucket:
                source = self.files[by_hash[digest]]
                kind = mimetypes.guess_type(source)[0] or "application/octet-stream"
                parts.append(multipart.part(digest, base64.b64encode(read_file(source)), digest, kind))
            body, kind = multipart.encode(parts)
            reply = client.result(
                "POST",
                "/accounts/%s/workers/assets/upload" % account,
                query={"base64": True},
                body=body,
                content_type=kind,
                headers={"Authorization": "Bearer %s" % session["jwt"]},
            )
            done = (reply or {}).get("jwt") or done
        return done


class WorkerScript(Resource):
    """A Worker script."""

    BASE = "/accounts/{account_id}/workers/scripts/{script_name}"

    def prepare(self):
        self.parts = []
        given = self.params.get("assets") or {}
        self.assets = Assets(given) if given.get("directory") and self.params["state"] == "present" else None
        if self.params.get("files") and not self.params.get("main_module"):
            self.params["main_module"] = self.params["files"][0]["name"]
        if self.assets:
            self.fields = dict(self.fields, annotations={})

    def get(self, object_id):
        """Read a Worker. Its own path returns the code, and its settings are somewhere else."""
        settings = self.client.get_or_none(self.path(self.BASE + "/settings"))
        if settings is None:
            return None
        headers, content = self.client.download(self.path(self.BASE + "/content/v2")) or ({}, b"")
        self.parts = [p for p in multipart.split(content, headers.get("content-type")) if p["name"] != "metadata"]
        files = [{"name": p["name"], "content": shown(p["content"])} for p in self.parts]
        found = dict(settings, script_name=self.params["script_name"], files=files)
        found["main_module"] = headers.get("cf-entrypoint")
        if self.params.get("migrations"):
            found["migrations"] = self.applied_migrations()
        return found

    def applied_migrations(self):
        """Return the options themselves when their new_tag is already in place, so nothing is left to do."""
        scripts = self.client.paginate(self.path("/accounts/{account_id}/workers/scripts"))
        tag = next((s.get("migration_tag") for s in scripts if s.get("id") == self.params["script_name"]), None)
        self.current_tag = tag
        return super().wanted(None)["migrations"] if tag and tag == self.params["migrations"].get("new_tag") else None

    def wanted(self, current):
        desired = super().wanted(current)
        if "files" in desired:
            desired["files"] = [{"name": f["name"], "content": shown(file_bytes(f))} for f in self.params["files"]]
        with_secrets(self.params.get("bindings") or [], desired.get("bindings") or [], bindings_of(current), "text")
        desired.pop("assets", None)
        if self.assets:
            desired["annotations"] = {"workers/tag": self.assets.tag}
        return desired

    def create(self, desired):
        if self.check_mode or not self.params.get("files"):
            return super().create(desired)
        self.upload(desired, None)
        return True, None, self.find()

    def update(self, current, object_id, desired, changed):
        if self.check_mode:
            return super().update(current, object_id, desired, changed)
        self.upload(desired, current)
        return True, current, self.find()

    def upload(self, desired, current):
        """Upload a new version. It replaces every setting, so the ones the user left out are carried over."""
        kept = writable(self.fields, current or {})
        kept["bindings"] = [{"type": "inherit", "name": b["name"]} for b in bindings_of(current)]
        metadata = merge(self.fields, kept, desired)
        metadata["bindings"] = self.bindings(metadata["bindings"])
        for name in ("files", "script_name"):
            metadata.pop(name, None)
        if current is not None and metadata.get("migrations") and metadata["migrations"] == current.get("migrations"):
            del metadata["migrations"]
        elif metadata.get("migrations") and getattr(self, "current_tag", None):
            metadata["migrations"].setdefault("old_tag", self.current_tag)
        self.add_assets(metadata, current)
        if self.params.get("note"):
            metadata.setdefault("annotations", {})["workers/message"] = self.params["note"]
        parts = [multipart.json_part("metadata", metadata)] + self.files()
        body, kind = multipart.encode(parts)
        self.client.result("PUT", self.path(self.BASE), body=body, content_type=kind)

    @staticmethod
    def bindings(wanted):
        """Keep the value of a secret that the user names without giving it."""
        return [
            {"type": "inherit", "name": b["name"]} if b["type"] == "secret_text" and b.get("text") is None else b
            for b in wanted
        ]

    def files(self):
        if not self.params.get("files"):
            return self.parts
        return [
            multipart.part(f["name"], file_bytes(f), f["name"], f.get("content_type") or content_type(f["name"]))
            for f in self.params["files"]
        ]

    def add_assets(self, metadata, current):
        tag = ((current or {}).get("annotations") or {}).get("workers/tag")
        metadata["annotations"] = dict(metadata.get("annotations") or {})
        if self.assets:
            token = self.assets.upload(self.client, self.params["account_id"], self.params["script_name"])
            metadata["assets"] = {"jwt": token, "config": self.assets.config}
        elif any(b.get("type") == "assets" for b in bindings_of(current)) or tag:
            metadata["keep_assets"] = True
            if tag:
                metadata["annotations"]["workers/tag"] = tag

    def call(self, action, object_id=None, body=None):
        if action != "delete":
            raise ResourceError("A Worker needs files or assets to be uploaded.")
        query = {"force": self.params["force"]} if self.params.get("force") is not None else None
        return self.client.result("DELETE", self.path(self.BASE), query=query)


class WorkerVersion(Resource):
    """A version of a Worker. Versions never change, so a difference from the newest one means a new version."""

    def newest(self):
        versions = list(self.client.paginate(self.path(self.definition["list"])))
        if not versions:
            return None
        newest = max(versions, key=lambda v: (v.get("number") or 0, v.get("created_on") or ""))
        path = self.path(self.definition["read"][1], newest["id"])
        return self.client.result("GET", path, query={"include": "modules"})

    def wanted(self, current):
        desired = super().wanted(current)
        if self.params.get("modules"):
            desired["modules"] = [
                {
                    "name": f["name"],
                    "content_type": f.get("content_type") or content_type(f["name"]),
                    "content_base64": to_text(base64.b64encode(file_bytes(f))),
                }
                for f in self.params["modules"]
            ]
            desired.setdefault("main_module", self.params["modules"][0]["name"])
        with_secrets(self.params.get("bindings") or [], desired.get("bindings") or [], bindings_of(current), "text")
        return desired

    def present(self):
        current = self.newest()
        desired = self.wanted(current)
        if current is not None and not self.changes(desired, current):
            return False, current, current
        _changed, _before, after = self.create(desired)
        return True, current, after


class WorkerDeployment(Resource):
    """The versions of a Worker that get traffic. Each change is a new deployment."""

    def present(self):
        found = self.client.result("GET", self.path(self.definition["list"])) or {}
        current = next(iter(found.get("deployments") or []), None)
        desired = self.wanted(current)
        if current is not None and not self.changes(desired, current):
            return False, current, current
        body = desired
        if self.params.get("note"):
            body = dict(desired, annotations={"workers/message": self.params["note"]})
        _changed, _before, after = self.create(body)
        return True, current, after


class DispatchNamespace(Resource):
    """A Workers for Platforms namespace, whose name comes back as namespace_name."""

    def tidy(self, body):
        return dict(body, name=body.get("namespace_name") or body.get("name"))


class PagesProject(Resource):
    """A Pages project. An update adds to the bindings and variables, and only a null value removes one."""

    STAGES = ("production", "preview")

    def tidy(self, body):
        """Cloudflare returns a secret as an empty string. Leave it out, so it isn't taken for a real value."""
        body = dict(body, deployment_configs=dict(body.get("deployment_configs") or {}))
        for stage in self.STAGES:
            config = body["deployment_configs"].get(stage)
            if config and config.get("env_vars"):
                variables = dict(
                    (name, {"type": "secret_text"} if value and value.get("type") == "secret_text" else value)
                    for name, value in config["env_vars"].items()
                )
                body["deployment_configs"][stage] = dict(config, env_vars=variables)
        return body

    def wanted(self, current):
        desired = super().wanted(current)
        for stage in self.STAGES:
            options = ((self.params.get("deployment_configs") or {}).get(stage) or {}).get("env_vars") or {}
            before = (((current or {}).get("deployment_configs") or {}).get(stage) or {}).get("env_vars") or {}
            if options:
                names = sorted(options)
                there = [dict(value or {}, name=name) for name, value in before.items()]
                variables = desired["deployment_configs"][stage]["env_vars"]
                with_secrets(
                    [dict(options[name], name=name) for name in names], [variables[n] for n in names], there, "value"
                )
        return desired

    def call(self, action, object_id=None, body=None):
        if action == "update":
            current = self.get(None) or {}
            for stage, wanted in (body.get("deployment_configs") or {}).items():
                before = (current.get("deployment_configs") or {}).get(stage) or {}
                for name, field in self.fields["deployment_configs"]["fields"][stage]["fields"].items():
                    wire = field.get("wire", name)
                    if field.get("map") and isinstance(wanted.get(wire), dict):
                        there = before.get(wire) or {}
                        removed = set(there) - set(wanted[wire])
                        # An update adds to what is there, so what hasn't changed stays out. That matters for a
                        # secret, which Cloudflare never returns: sending it back without its value would blank it.
                        changed = dict(
                            (key, value)
                            for key, value in wanted[wire].items()
                            if value != there.get(key) and value != {"type": "secret_text"}
                        )
                        wanted[wire] = dict(changed, **dict.fromkeys(removed))
        return super().call(action, object_id, body)
