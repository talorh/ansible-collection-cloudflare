# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
"""R2, Workers KV and Queues, whose requests don't follow the usual pattern."""

from __future__ import annotations

from ansible.module_utils.common.text.converters import to_text

from ansible_collections.talorh.cloudflare.plugins.module_utils import multipart
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import Resource


class R2Bucket(Resource):
    """An R2 bucket. The API uses different names to create, read and change one."""

    def wanted(self, current):
        desired = super().wanted(current)
        location = desired.get("location")
        if current is not None and location:
            # The location is a hint that Cloudflare only uses once, when it creates the bucket.
            del desired["location"]
            actual = current.get("location") or ""
            if actual.lower() != location.lower():
                self.warnings.append("The bucket is in %s, not %s. A bucket can't be moved." % (actual, location))
        return desired

    def call(self, action, object_id=None, body=None):
        if action == "create":
            sent = {
                "name": body["name"],
                "locationHint": body.get("location"),
                "storageClass": body.get("storage_class"),
            }
            return super().call(action, object_id, dict((k, v) for k, v in sent.items() if v))
        if action == "update":
            method, path = self.definition["update"]
            headers = dict(self.headers(), **{"cf-r2-storage-class": body["storage_class"]})
            return self.client.result(method, self.path(path), headers=headers)
        return super().call(action, object_id, body)


class EventNotification(Resource):
    """The rules that send a bucket's events to a queue. Writing rules adds to the old ones, so those go first."""

    def update(self, current, object_id, desired, changed):
        if self.check_mode:
            return super().update(current, object_id, desired, changed)
        self.call("delete")
        return True, current, self.settle(self.call("create", body=desired), desired)


class R2CustomDomain(Resource):
    """A hostname for a bucket."""

    def tidy(self, body):
        status = body.get("status") or {}
        if status.get("ssl") == status.get("ownership") == "unknown":
            # The certificate service didn't answer, so the reply leaves out settings that haven't really changed.
            given = dict((self.fields[n].get("wire", n), self.params.get(n)) for n in ("min_tls", "ciphers"))
            body = dict(dict((k, v) for k, v in given.items() if v is not None), **body)
        return body


class QueueConsumer(Resource):
    """What reads a queue. The API takes script_name but returns script."""

    # Settings the API returns for a type of consumer but refuses when they are sent back.
    REFUSED = {"http_pull": ("max_concurrency", "max_wait_time_ms"), "worker": ("visibility_timeout_ms",)}

    def tidy(self, body):
        refused = self.REFUSED.get(body.get("type"), ())
        settings = dict((k, v) for k, v in (body.get("settings") or {}).items() if k not in refused)
        return dict(body, script_name=body.get("script_name") or body.get("script"), settings=settings)


class KvValue(Resource):
    """One key in a Workers KV namespace. Its value is the whole reply, and its metadata has its own endpoint."""

    METADATA = "/accounts/{account_id}/storage/kv/namespaces/{namespace_id}/metadata/{key_name}"

    def get(self, object_id):
        found = self.client.download(self.path(self.definition["read"][1]))
        if found is None:
            return None
        metadata = (
            self.client.get_or_none(self.path(self.METADATA)) if self.params.get("metadata") is not None else None
        )
        return {"key_name": self.params["key_name"], "value": to_text(found[1]), "metadata": metadata}

    def call(self, action, object_id=None, body=None):
        if action == "delete":
            return super().call(action, object_id, body)
        parts = [multipart.part("value", body["value"], content_type="text/plain; charset=utf-8")]
        if body.get("metadata") is not None:
            parts.append(multipart.json_part("metadata", body["metadata"]))
        content, content_type = multipart.encode(parts)
        method, path = self.definition[action]
        self.client.result(method, self.path(path), query=self.query(), body=content, content_type=content_type)
        return dict(body, key_name=self.params["key_name"])
