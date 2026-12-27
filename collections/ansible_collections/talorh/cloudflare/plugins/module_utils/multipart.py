# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Encode and decode the multipart bodies that carry scripts, snippets and images."""

from __future__ import annotations

import json
import uuid
from email import policy
from email.parser import BytesParser

from ansible.module_utils.common.text.converters import to_bytes


def part(name, content, filename=None, content_type="application/octet-stream"):
    """Describe one part of a body."""
    return dict(name=name, content=to_bytes(content), filename=filename, content_type=content_type)


def json_part(name, value):
    return part(name, json.dumps(value), content_type="application/json")


def encode(parts):
    """Return the body and its content type."""
    boundary = uuid.uuid4().hex
    out = []
    for item in parts:
        disposition = 'form-data; name="%s"' % _quoted(item["name"])
        if item["filename"]:
            disposition += '; filename="%s"' % _quoted(item["filename"])
        head = "--%s\r\nContent-Disposition: %s\r\nContent-Type: %s\r\n\r\n" % (
            boundary,
            disposition,
            item["content_type"],
        )
        out += [to_bytes(head), item["content"], b"\r\n"]
    out.append(to_bytes("--%s--\r\n" % boundary))
    return b"".join(out), "multipart/form-data; boundary=%s" % boundary


def split(content, content_type):
    """Return the parts of a body, each as part() describes them."""
    head = to_bytes("MIME-Version: 1.0\r\nContent-Type: %s\r\n\r\n" % (content_type or "application/octet-stream"))
    message = BytesParser(policy=policy.HTTP).parsebytes(head + content)
    found = []
    for item in message.iter_parts() if message.is_multipart() else []:
        name = item.get_param("name", header="content-disposition")
        kind = item.get("content-type", "application/octet-stream")
        found.append(part(name, item.get_payload(decode=True), item.get_filename(), str(kind)))
    return found


def decode(content, content_type):
    """Return the parts of a body as {file or part name: bytes}."""
    return dict((item["filename"] or item["name"], item["content"]) for item in split(content, content_type))


def _quoted(text):
    return text.replace("\\", "\\\\").replace('"', '\\"').replace("\r", " ").replace("\n", " ")
