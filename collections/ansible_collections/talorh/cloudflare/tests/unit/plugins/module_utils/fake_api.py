# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
"""An in-memory Cloudflare API, passed to the client in place of the network."""

from __future__ import annotations

import json
from urllib.parse import parse_qsl, urlsplit

BASE = "https://api.example.com/client/v4"


class FakeApi:
    """Store objects by collection path and answer like Cloudflare does."""

    def __init__(self, page_size=2):
        self.store = {}
        self.singletons = {}
        self.requests = []
        self.failures = []
        self.page_size = page_size
        self.hide = ()
        self.computed = {}
        self.next_id = 1

    def writes(self):
        return [r for r in self.requests if r[0] != "GET"]

    def add(self, path, **body):
        body.setdefault("id", "%032x" % self.next_id)
        self.next_id += 1
        self.store.setdefault(path, {})[str(body["id"])] = body
        return body

    def __call__(self, method, url, headers, body):
        parts = urlsplit(url)
        path = parts.path.replace("/client/v4", "", 1)
        query = dict(parse_qsl(parts.query))
        sent = json.loads(body) if body else None
        self.requests.append((method, path, query, sent))
        if self.failures:
            failure = self.failures.pop(0)
            if failure is not None:
                if isinstance(failure, Exception):
                    raise failure
                return failure
        return self.answer(method, path, query, sent)

    def reply(self, result, status=200, **extra):
        if isinstance(result, dict):
            result = dict((k, v) for k, v in result.items() if k not in self.hide)
        body = dict(success=True, errors=[], messages=[], result=result, **extra)
        return status, {}, json.dumps(body).encode()

    def missing(self):
        return error(404, 1000, "not found")

    def answer(self, method, path, query, sent):
        if path in self.singletons:
            if method in ("PUT", "PATCH", "POST"):
                old = self.singletons[path] if method == "PATCH" else {}
                self.singletons[path] = sent if isinstance(sent, list) else dict(old, **sent)
            return self.reply(self.singletons[path])
        parent, _slash, last = path.rpartition("/")
        items = self.store.get(parent, {})
        if last in items:
            if method == "GET":
                return self.reply(items[last])
            if method == "DELETE":
                del items[last]
                return self.reply({"id": last})
            old = items[last] if method == "PATCH" else {"id": items[last]["id"]}
            items[last] = dict(old, **sent)
            return self.reply(items[last])
        if method == "POST":
            return self.reply(self.add(path, **dict(self.computed, **sent)))
        if method == "GET" and path in self.store:
            return self.page(list(self.store[path].values()), query)
        return self.missing()

    def page(self, items, query):
        if "name" in query:
            items = [i for i in items if i.get("name") == query["name"]]
        number = int(query.get("page", 1))
        start = (number - 1) * self.page_size
        info = dict(page=number, per_page=self.page_size, total_count=len(items))
        return self.reply(items[start : start + self.page_size], result_info=info)


def error(status, code, message, headers=None):
    body = dict(success=False, errors=[dict(code=code, message=message)], messages=[], result=None)
    return status, headers or {}, json.dumps(body).encode()
