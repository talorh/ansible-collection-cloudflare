"""Check the definition of every module. A mistake here can change or delete the wrong object."""

from __future__ import annotations

import importlib
import pkgutil

import pytest

from ansible_collections.talorh.cloudflare.plugins import modules
from ansible_collections.talorh.cloudflare.plugins.module_utils.registry import REGISTRY
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import HOLE, Resource

SCOPES = {"id", "scope"}


def load():
    for found in pkgutil.iter_modules(modules.__path__):
        module = importlib.import_module(modules.__name__ + "." + found.name)
        # dns_records has the definition of dns_record, and its options one level down.
        if hasattr(module, "DEFINITION") and found.name != "dns_records":
            yield pytest.param(module.DEFINITION, module.ARGUMENT_SPEC, id=found.name)


def refs(tree):
    for field in tree.values():
        if field.get("ref"):
            yield field["ref"]
        yield from refs(field.get("fields") or {})


@pytest.mark.parametrize("definition, spec", list(load()))
class TestDefinition:
    def test_an_object_with_an_id_is_read_with_that_id(self, definition, spec):
        writes = [definition[action][1] for action in ("update", "delete") if definition.get(action)]
        if any("{id}" in path for path in writes) and definition.get("read"):
            assert "{id}" in definition["read"][1]

    def test_an_object_with_an_id_can_be_found(self, definition, spec):
        if "id" in spec and definition.get("list") and definition.get("match"):
            assert set(definition["match"]) <= set(spec)
        elif "id" in spec:
            assert definition.get("read") or definition.get("list")

    def test_every_path_can_be_filled_in(self, definition, spec):
        for action in ("create", "read", "update", "delete"):
            if definition.get(action):
                assert set(HOLE.findall(definition[action][1])) - SCOPES <= set(spec)

    def test_every_field_is_an_option(self, definition, spec):
        assert set(definition["fields"]) <= set(spec)
        assert set(definition.get("required") or []) <= set(spec)

    def test_every_reference_has_a_target(self, definition, spec):
        needed = set(refs(definition["fields"])) | set((definition.get("path_refs") or {}).values())
        assert needed == set(definition.get("targets") or {})
        for target in (definition.get("targets") or {}).values():
            assert {"label", "list", "name", "id"} <= set(target)


def test_what_a_module_finds_can_also_be_read_by_resource_info():
    """resource_info reads with get(). A handler that only teaches find() where things are would seem to have nothing."""
    silent = []
    for name, entry in REGISTRY.items():
        kind, definition = entry.get("handler"), entry["definition"]
        if kind is None or definition.get("list") or "{id}" in definition["read"][1]:
            continue
        if kind.find is not Resource.find and kind.get is Resource.get:
            silent.append(name)
    assert silent == ["stream_caption_language"]  # its find() only adds the text, for comparing
