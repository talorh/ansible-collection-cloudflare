# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Read the names and expiry date from PEM certificates, and manage certificates that Cloudflare doesn't return.

Cloudflare never sends an uploaded certificate back, so a renewal would look like no change. Comparing the names and
expiry date finds it. Python's standard library has no public X.509 reader, so this module reads the few fields it
needs from the DER data itself.
"""

from __future__ import annotations

import base64
import re
from datetime import datetime, timezone

from ansible_collections.talorh.cloudflare.plugins.module_utils.fields import differences
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import Resource, ResourceError

PEM = re.compile(r"-----BEGIN CERTIFICATE-----(.+?)-----END CERTIFICATE-----", re.DOTALL)
ALT_NAMES = bytes((0x06, 0x03, 0x55, 0x1D, 0x11))  # OID 2.5.29.17
REQUEST = re.compile(r"-----BEGIN (?:NEW )?CERTIFICATE REQUEST-----(.+?)-----END", re.DOTALL)
COMMON_NAME = bytes((0x55, 0x04, 0x03))  # OID 2.5.4.3
UTC_TIME, DNS_NAME = 0x17, 0x82


def _read(data, start):
    """Return the tag, content and end position of the DER value at start."""
    tag, size, body = data[start], data[start + 1], start + 2
    if size & 0x80:
        count = size & 0x7F
        size = int.from_bytes(data[body : body + count], "big")
        body += count
    if body + size > len(data):
        raise ValueError("the certificate is cut short")
    return tag, data[body : body + size], body + size


def _children(data):
    position, out = 0, []
    while position < len(data):
        tag, content, position = _read(data, position)
        out.append((tag, content))
    return out


def _time(tag, content):
    text = content.decode("ascii")
    if tag == UTC_TIME:
        text = ("20" if int(text[:2]) < 50 else "19") + text
    return datetime.strptime(text, "%Y%m%d%H%M%SZ").replace(tzinfo=timezone.utc)


def _alt_names(extensions):
    for _tag, extension in _children(extensions):
        if extension.startswith(ALT_NAMES):
            _tag, names, _end = _read(_children(extension)[-1][1], 0)
            return [value.decode("ascii").lower() for tag, value in _children(names) if tag == DNS_NAME]
    return []


def _common_name(subject):
    for _tag, group in _children(subject):
        for _inner, pair in _children(group):
            oid, value = _children(pair)[:2]
            if oid[1] == COMMON_NAME:
                return [value[1].decode("utf-8").lower()]
    return []


class Certificate:
    """The first certificate in a PEM bundle."""

    def __init__(self, pem):
        match = PEM.search(pem or "")
        if not match:
            raise ResourceError(
                "The certificate isn't in PEM format. It should start with -----BEGIN CERTIFICATE-----."
            )
        try:
            _tag, whole, _end = _read(base64.b64decode("".join(match.group(1).split())), 0)
            parts = _children(_children(whole)[0][1])
            parts = parts[1:] if parts[0][0] == 0xA0 else parts
            start, end = _children(parts[3][1])[:2]
            self.not_before, self.not_after = _time(*start), _time(*end)
            extensions = [content for tag, content in parts[6:] if tag == 0xA3]
            names = _alt_names(_read(extensions[0], 0)[1]) if extensions else []
            self.names = sorted(set(names or _common_name(parts[4][1])))
            self.public_key = parts[5][1]
        except (ValueError, IndexError) as error:
            raise ResourceError("The certificate can't be read: %s." % error)


def request_key(pem):
    """Return the public key in a certificate signing request."""
    match = REQUEST.search(pem or "")
    try:
        _tag, whole, _end = _read(base64.b64decode("".join(match.group(1).split())), 0)
        return _children(_children(whole)[0][1])[2][1]
    except (AttributeError, ValueError, IndexError):
        raise ResourceError("The csr isn't a certificate signing request in PEM format.")


def _day(text):
    """Return the date and time of an API timestamp, to the second."""
    try:
        return datetime.strptime((text or "")[:19].replace(" ", "T"), "%Y-%m-%dT%H:%M:%S").replace(tzinfo=timezone.utc)
    except ValueError:
        return None


class UploadedCertificate(Resource):
    """A certificate that Cloudflare stores but never returns.

    Without an ID, the certificate with the same hostnames is the one to replace.
    """

    NAMES = "hosts"

    def given(self):
        return Certificate(self.params["certificate"]) if self.params.get("certificate") else None

    def matches(self):
        given = self.given()
        if given is None or self.params.get("match_on"):
            return super().matches()
        found = [i for i in self.all() if sorted(h.lower() for h in i.get(self.NAMES) or []) == given.names]
        same_day = [i for i in found if _day(i.get("expires_on")) == given.not_after]
        return same_day[:1] or found

    def present(self):
        current = self.existing()
        given = self.given()
        if current is None or given is None or _day(current.get("expires_on")) in (None, given.not_after):
            return super().present()
        desired = self.wanted(current)
        changed = [n for n in differences(self.fields, desired, current) if n != "certificate"] + ["certificate"]
        object_id = self.identify(current)
        fixed = self.immutable(changed)
        if fixed or not self.definition.get("update"):
            return self.recreate(current, object_id, desired, fixed or ["certificate"])
        return self.update(current, object_id, desired, changed)


class OriginPullHostname(Resource):
    """The client certificate Cloudflare presents for one hostname. Cloudflare takes these in batches."""

    def call(self, action, object_id=None, body=None):
        if action == "delete":
            # Cloudflare removes the setting when enabled is null.
            body = {"cert_id": self.params.get("cert_id"), "enabled": None}
        if action != "read":
            entry = dict(body or {}, hostname=self.params["hostname"])
            body = {"config": [dict((k, v) for k, v in entry.items() if v is not None or k == "enabled")]}
        return super().call(action, object_id, body)


class OriginCertificate(Resource):
    """A certificate for an origin server.

    Cloudflare returns the certificate but not its signing request, so the two are compared by their public key. It
    also keeps listing certificates after they expire or are revoked.
    """

    def matches(self):
        key = request_key(self.params.get("csr"))
        now = datetime.now(timezone.utc)
        found = []
        for item in self.all({"zone_id": self.params["zone_id"]}):
            certificate = Certificate(item.get("certificate"))
            if certificate.public_key == key and certificate.not_after > now:
                found.append(dict(item, csr=self.params["csr"]))
        return sorted(found, key=lambda i: i.get("expires_on") or "", reverse=True)[:1]

    def tidy(self, body):
        return dict(body, csr=self.params.get("csr"))
