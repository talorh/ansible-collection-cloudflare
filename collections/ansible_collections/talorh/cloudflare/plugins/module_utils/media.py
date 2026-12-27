# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Cloudflare Stream, Images and AI Gateway: files to upload, names kept in metadata, and routes with versions."""

from __future__ import annotations

import json
import mimetypes
import os

from ansible_collections.talorh.cloudflare.plugins.module_utils import multipart
from ansible_collections.talorh.cloudflare.plugins.module_utils.fields import merge
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import Resource, ResourceError
from ansible_collections.talorh.cloudflare.plugins.module_utils.workers import read_file


def file_part(path):
    kind = mimetypes.guess_type(path)[0] or "application/octet-stream"
    return multipart.part("file", read_file(path), os.path.basename(path), kind)


def as_parts(body):
    """Return the values of a form, written the way Cloudflare reads them."""
    return [
        multipart.part(name, value if isinstance(value, str) else json.dumps(value))
        for name, value in body.items()
        if value is not None
    ]


class NamedByMeta(Resource):
    """An object whose name is only a label in its metadata."""

    def prepare(self):
        if self.params.get("name") is not None:
            self.params["meta"] = dict(self.params.get("meta") or {}, name=self.params["name"])

    def matches(self):
        name = self.params.get("name")
        if name is None:
            raise ResourceError("Set id or name so the module can tell which %s you mean." % self.label)
        return [i for i in self.all(self.filters(name)) if (i.get("meta") or {}).get("name") == name]

    def filters(self, name):
        return {}

    def as_named(self, body):
        name = (body.get("meta") or {}).get("name")
        return {"name": name} if name else {}


class Video(NamedByMeta):
    """A video that Cloudflare Stream copies from an address."""

    def filters(self, name):
        return {"video_name": name}

    def call(self, action, object_id=None, body=None):
        if action == "create":
            body = dict(body, url=self.params["url"])
        return super().call(action, object_id, body)


class AudioTrack(Resource):
    """An extra audio track. The call that adds one can't also make it the default."""

    def call(self, action, object_id=None, body=None):
        if action != "create":
            return super().call(action, object_id, body)
        added = super().call("create", body={"label": body["label"], "url": self.params["url"]})
        if body.get("default"):
            return super().call("update", added[self.id_field], {"default": True})
        return added


class Captions(Resource):
    """The captions of a video in one language, from a file or written by Cloudflare."""

    def prepare(self):
        self.text = None
        if self.params.get("src") and self.params["state"] == "present":
            self.text = read_file(self.params["src"]).decode("utf-8")

    def find(self):
        current = super().find()
        if current is not None and self.text is not None:
            _headers, content = self.client.download(self.path(self.definition["read"][1]) + "/vtt") or ({}, b"")
            current["content"] = content.decode("utf-8")
        return current

    def present(self):
        current = self.existing()
        if current is not None and (self.text is None or current["content"].split() == self.text.split()):
            return False, current, current
        after = dict(current or {}, language=self.params["language"])
        if self.text is not None:
            after["content"] = self.text
        if self.check_mode:
            return True, current, after
        path = self.path(self.definition["read"][1])
        if self.text is None:
            reply = self.client.result("POST", path + "/generate")
        else:
            body, kind = multipart.encode([file_part(self.params["src"])])
            reply = self.client.result("PUT", path, body=body, content_type=kind)
        return True, current, dict(after, **(reply or {}))


class SigningKey(Resource):
    """A key that signs video addresses. Keys have no name, so without an ID any key will do."""

    def present(self):
        keys = list(self.client.paginate(self.path(self.definition["list"])))
        wanted = self.params.get("id")
        found = next((k for k in keys if wanted in (None, k.get("id"))), None)
        if found is not None:
            return False, found, found
        if wanted:
            raise ResourceError("There is no signing key with the ID %s. Leave id out to create one." % wanted)
        return self.create({})

    def find(self):
        if not self.params.get("id"):
            raise ResourceError("Set id to say which signing key to delete.")
        keys = self.client.paginate(self.path(self.definition["list"]))
        return next((k for k in keys if k.get("id") == self.params["id"]), None)


class Watermark(Resource):
    """A picture to put on videos."""

    def tidy(self, body):
        return dict(body, url=body.get("downloadedFrom"))

    def call(self, action, object_id=None, body=None):
        if action != "create" or not self.params.get("src"):
            return super().call(action, object_id, body)
        content, kind = multipart.encode([file_part(self.params["src"])] + as_parts(body))
        return self.client.result("POST", self.path(self.definition["create"][1]), body=content, content_type=kind)


class Image(Resource):
    """A picture stored in Cloudflare Images."""

    def tidy(self, body):
        return dict(body, metadata=body.get("meta"))

    def call(self, action, object_id=None, body=None):
        if action != "create":
            return super().call(action, object_id, body)
        if not self.params.get("src") and not self.params.get("url"):
            raise ResourceError("This image doesn't exist yet. Set src or url to upload it.")
        parts = as_parts(body)
        parts.append(
            file_part(self.params["src"]) if self.params.get("src") else multipart.part("url", self.params["url"])
        )
        content, kind = multipart.encode(parts)
        return self.client.result("POST", self.path(self.definition["create"][1]), body=content, content_type=kind)


class ImageVariant(Resource):
    """A size that images are served in. The API wraps it in an object called variant."""

    def tidy(self, body):
        return body.get("variant") or body


class Relay(Resource):
    """A Media over QUIC relay. It can only be given settings once it exists."""

    def call(self, action, object_id=None, body=None):
        if action != "create" or not body.get("config"):
            return super().call(action, object_id, body)
        made = super().call("create", body=dict((k, v) for k, v in body.items() if k != "config"))
        return super().call("update", made[self.id_field], body)


class DynamicRoute(Resource):
    """An AI Gateway route. New steps need a new version, which then has to be deployed."""

    def tidy(self, body):
        steps = body.get("elements") or (body.get("version") or {}).get("data")
        return dict(body, elements=steps) if steps else body

    def update(self, current, object_id, desired, changed):
        if self.check_mode:
            return True, current, merge(self.fields, current, desired)
        path = self.path(self.definition["read"][1], object_id)
        if "name" in changed:
            self.client.result("PATCH", path, body={"name": desired["name"]})
        if "elements" in changed:
            version = self.client.result("POST", path + "/versions", body={"elements": desired["elements"]})
            version_id = version.get("version_id") or version.get("id")
            self.client.result("POST", path + "/deployments", body={"version_id": version_id})
        return True, current, self.get(object_id)
