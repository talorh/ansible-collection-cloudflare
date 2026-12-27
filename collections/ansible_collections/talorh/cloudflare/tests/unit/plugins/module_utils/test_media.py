# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import json

import pytest

from ansible_collections.talorh.cloudflare.plugins.module_utils import media, multipart
from ansible_collections.talorh.cloudflare.plugins.module_utils.client import CloudflareClient
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import ResourceError
from ansible_collections.talorh.cloudflare.plugins.modules import (
    ai_gateway_dynamic_routing,
    image,
    image_variant,
    stream,
    stream_audio_track,
    stream_caption_language,
    stream_key,
    stream_watermark,
)
from ansible_collections.talorh.cloudflare.tests.unit.plugins.module_utils.fake_api import BASE, error

ACCOUNT = "/accounts/" + "a" * 32


def make(kind, module, replies, check_mode=False, **params):
    """Return the resource and the list of requests it makes. Each reply is keyed by method and path."""
    sent = []

    def opener(method, url, headers, body):
        path = url[len(BASE + ACCOUNT) :].split("?")[0]
        sent.append((method, path, headers, body))
        reply = replies.get((method, path))
        if reply is None:
            return error(404, 1000, "not found")
        if isinstance(reply, bytes):
            return 200, {"content-type": "text/vtt"}, reply
        return 200, {}, json.dumps({"success": True, "result": reply}).encode()

    client = CloudflareClient(api_token="t", base_url=BASE, opener=opener, sleep=lambda s: None)
    made = kind(client, module.DEFINITION, dict(dict(account_id="a" * 32, state="present"), **params), check_mode)
    made.prepare()
    return made, sent


def writes(sent):
    return [(m, p, json.loads(b)) for m, p, _h, b in sent if m != "GET"]


VIDEO = {"uid": "v1", "meta": {"name": "Tour", "team": "web"}, "allowedOrigins": ["a.example.com"]}


def test_a_video_is_copied_from_its_address_once():
    replies = {("GET", "/stream"): [], ("POST", "/stream/copy"): VIDEO}
    made, sent = make(media.Video, stream, replies, name="Tour", url="https://example.com/a.mp4")
    assert made.present()[0] is True
    _method, _path, body = writes(sent)[0]
    assert (body["url"], body["meta"]) == ("https://example.com/a.mp4", {"name": "Tour"})

    replies = {("GET", "/stream"): [VIDEO, dict(VIDEO, uid="v2", meta={})], ("GET", "/stream/v1"): VIDEO}
    made, sent = make(media.Video, stream, replies, name="Tour", url="https://example.com/a.mp4")
    assert made.present()[0] is False
    assert writes(sent) == []


def test_a_video_needs_a_name_or_an_id():
    with pytest.raises(ResourceError, match="Set id or name"):
        make(media.Video, stream, {})[0].present()


def test_a_new_audio_track_can_become_the_default():
    track = {"uid": "t1", "label": "French", "default": False}
    replies = {
        ("GET", "/stream/v1/audio"): {"audio": []},
        ("POST", "/stream/v1/audio/copy"): track,
        ("PATCH", "/stream/v1/audio/t1"): dict(track, default=True),
    }
    options = dict(identifier="v1", label="French", url="https://example.com/fr.mp3", default=True)
    made, sent = make(media.AudioTrack, stream_audio_track, replies, **options)
    assert made.present()[2]["default"] is True
    assert [w[:2] for w in writes(sent)] == [("POST", "/stream/v1/audio/copy"), ("PATCH", "/stream/v1/audio/t1")]


@pytest.fixture
def captions(tmp_path):
    path = tmp_path / "en.vtt"
    path.write_text("WEBVTT\n\nHello\n")
    return dict(identifier="v1", language="en", src=str(path))


def test_captions_are_uploaded_when_the_text_changed(captions):
    path = "/stream/v1/captions/en"
    replies = {
        ("GET", path): {"language": "en", "generated": False},
        ("GET", path + "/vtt"): b"WEBVTT\n\nHello\n\n",
        ("PUT", path): {"language": "en", "status": "ready"},
    }
    assert make(media.Captions, stream_caption_language, replies, **captions)[0].present()[0] is False
    replies["GET", path + "/vtt"] = b"WEBVTT\n\nBye\n"
    made, sent = make(media.Captions, stream_caption_language, replies, **captions)
    changed, before, after = made.present()
    assert (changed, after["status"]) == (True, "ready")
    assert "Bye" in before["content"]
    assert "Hello" in after["content"]
    assert sent[-1][:2] == ("PUT", path)
    assert make(media.Captions, stream_caption_language, replies, True, **captions)[0].present()[0] is True


def test_captions_are_written_by_cloudflare_without_a_file():
    path = "/stream/v1/captions/de"
    replies = {("POST", path + "/generate"): {"language": "de", "status": "inprogress"}}
    made, sent = make(media.Captions, stream_caption_language, replies, identifier="v1", language="de")
    assert made.present()[0] is True
    assert sent[-1][:2] == ("POST", path + "/generate")


def test_any_signing_key_will_do():
    replies = {("GET", "/stream/keys"): [{"id": "k1"}], ("POST", "/stream/keys"): {"id": "k2", "pem": "x"}}
    assert make(media.SigningKey, stream_key, replies)[0].present()[0] is False
    replies["GET", "/stream/keys"] = []
    assert make(media.SigningKey, stream_key, replies)[0].present()[2]["pem"] == "x"
    with pytest.raises(ResourceError, match="no signing key"):
        make(media.SigningKey, stream_key, replies, id="k9")[0].present()
    with pytest.raises(ResourceError, match="Set id"):
        make(media.SigningKey, stream_key, replies)[0].absent()


@pytest.fixture
def picture(tmp_path):
    path = tmp_path / "logo.png"
    path.write_bytes(b"\x89PNG")
    return str(path)


def test_a_watermark_is_uploaded_as_a_form(picture):
    replies = {("GET", "/stream/watermarks"): [], ("POST", "/stream/watermarks"): {"uid": "w1", "name": "Logo"}}
    made, sent = make(media.Watermark, stream_watermark, replies, name="Logo", src=picture, scale=0.1)
    assert made.present()[0] is True
    parts = multipart.decode(sent[-1][3], sent[-1][2]["Content-Type"])
    assert (parts["logo.png"], parts["name"], parts["scale"]) == (b"\x89PNG", b"Logo", b"0.1")


def test_an_image_is_uploaded_and_its_metadata_compared(picture):
    replies = {("POST", "/images/v1"): {"id": "shoe", "meta": {"team": "shop"}}}
    made, sent = make(media.Image, image, replies, id="shoe", src=picture, metadata={"team": "shop"})
    assert made.present()[0] is True
    parts = multipart.decode(sent[-1][3], sent[-1][2]["Content-Type"])
    assert (parts["id"], json.loads(parts["metadata"])) == (b"shoe", {"team": "shop"})
    replies = {("GET", "/images/v1/shoe"): {"id": "shoe", "meta": {"team": "shop"}}}
    assert make(media.Image, image, replies, id="shoe", metadata={"team": "shop"})[0].present()[0] is False
    with pytest.raises(ResourceError, match="Set src or url"):
        make(media.Image, image, {}, id="shoe")[0].present()


def test_an_image_variant_is_unwrapped():
    options = {"fit": "cover", "width": 200, "height": 200, "metadata": "none"}
    replies = {("GET", "/images/v1/variants/thumb"): {"variant": {"id": "thumb", "options": options}}}
    assert make(media.ImageVariant, image_variant, replies, id="thumb", options=options)[0].present()[0] is False


def test_new_route_steps_make_a_version_and_deploy_it():
    routes = "/ai-gateway/gateways/main/routes"
    route = {"id": "r1", "name": "chat", "elements": [{"id": "start", "type": "start", "outputs": {}}]}
    replies = {
        ("GET", routes): {"routes": [{"id": "r1", "name": "chat"}]},
        ("GET", routes + "/r1"): {"id": "r1", "name": "chat", "version": {"data": route["elements"]}},
        ("POST", routes + "/r1/versions"): {"version_id": "ver2"},
        ("POST", routes + "/r1/deployments"): route,
    }
    steps = [{"id": "begin", "type": "start", "outputs": {}}]
    options = dict(gateway_id="main", name="chat", elements=steps)
    made, sent = make(media.DynamicRoute, ai_gateway_dynamic_routing, replies, **options)
    assert made.present()[0] is True
    assert writes(sent) == [
        ("POST", routes + "/r1/versions", {"elements": steps}),
        ("POST", routes + "/r1/deployments", {"version_id": "ver2"}),
    ]
    options["elements"] = route["elements"]
    assert make(media.DynamicRoute, ai_gateway_dynamic_routing, replies, **options)[0].present()[0] is False
