# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
"""Check the definition of every module. A mistake here can change or delete the wrong object."""

from __future__ import annotations

import importlib
import pkgutil

import pytest

from ansible_collections.talorh.cloudflare.plugins import modules
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import HOLE

SCOPES = {"id", "scope"}


def load():
    for found in pkgutil.iter_modules(modules.__path__):
        module = importlib.import_module(modules.__name__ + "." + found.name)
        if hasattr(module, "DEFINITION"):
            yield pytest.param(module.DEFINITION, module.ARGUMENT_SPEC, id=found.name)


def refs(tree):
    for field in tree.values():
        if field.get("ref"):
            yield field["ref"]
        for ref in refs(field.get("fields") or {}):
            yield ref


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
