# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
from __future__ import annotations

import pytest
import yaml

from ansible.errors import AnsibleFilterError

from ansible_collections.talorh.cloudflare.plugins.filter.to_vars import FilterModule

to_vars = FilterModule().filters()["to_vars"]


class Loader(yaml.SafeLoader):
    """Read the tag that Ansible gives to text it must not run."""


Loader.add_constructor("!unsafe", lambda loader, node: ("unsafe", loader.construct_scalar(node)))


def test_lists_are_indented_and_keys_stay_in_order():
    given = {"dns_records": [{"name": "www", "type": "A", "ttl": 1, "proxied": True, "tags": ["a"]}]}
    assert to_vars(given) == (
        "dns_records:\n  - name: www\n    type: A\n    ttl: 1\n    proxied: true\n    tags:\n      - a\n"
    )


@pytest.mark.parametrize("text", ["{{ name }}", "Hello {% raw %}", "{# note #}", "line one\n{{ two }}\n"])
def test_text_that_looks_like_a_template_is_never_run(text):
    assert yaml.load(to_vars({"a": [{"b": text}]}), Loader=Loader) == {"a": [{"b": ("unsafe", text)}]}


@pytest.mark.parametrize("value", ["yes", "1.10", "0123", "null", "", " padded ", "a: b", "# no", "é", None, 3, 1.5])
def test_values_come_back_the_same(value):
    assert yaml.safe_load(to_vars({"a": value})) == {"a": value}


def test_long_text_keeps_its_lines():
    assert to_vars({"page": "<h1>\n  Hello\n</h1>\n"}) == "page: |\n  <h1>\n    Hello\n  </h1>\n"


def test_the_same_object_twice_is_written_twice():
    shared = {"id": 1}
    assert "&" not in to_vars({"a": shared, "b": shared})


def test_only_dictionaries():
    with pytest.raises(AnsibleFilterError, match="not list"):
        to_vars(["a"])
