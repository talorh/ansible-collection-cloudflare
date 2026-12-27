from __future__ import annotations

DOCUMENTATION = r"""
name: to_vars
short_description: Write variables as YAML for a vars file
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Turns a dictionary into YAML that is ready to save as a vars file.
  - Text that looks like a template is marked C(!unsafe), so Ansible doesn't try to run it later.
  - Text with several lines, such as a script or a web page, keeps its lines.
options:
  _input:
    description: The variables, by name.
    type: dict
    required: true
seealso:
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Read the DNS records
  talorh.cloudflare.resource_info:
    resource: dns_record
    zone_id: example.com
    as_options: true
  register: records

- name: Save them for the dns role
  ansible.builtin.copy:
    content: "{{ {'dns_records': records.resources_options} | talorh.cloudflare.to_vars }}"
    dest: host_vars/example.com/dns.yml
    mode: "0640"
"""

RETURN = r"""
_value:
  description: The YAML, without the C(---) at the start.
  type: str
"""

from collections.abc import Mapping

import textwrap

import yaml

from ansible.errors import AnsibleFilterError
from ansible.module_utils.common.text.converters import to_text

TEMPLATE_MARKS = ("{{", "{%", "{#")
WIDTH = 120


class VarsDumper(yaml.SafeDumper):
    """Write YAML the way ansible-lint likes it."""

    def increase_indent(self, flow=False, indentless=False):
        return super().increase_indent(flow, False)

    def ignore_aliases(self, data):
        return True

    def choose_scalar_style(self):
        """Use double quotes, as people do. Single ones would double every quote in a template."""
        style, text = super().choose_scalar_style(), self.event.value
        plain = text.isprintable() and '"' not in text and "\\" not in text
        return '"' if style == "'" and plain else style


def write_text(dumper, value):
    tag = "!unsafe" if any(mark in value for mark in TEMPLATE_MARKS) else "tag:yaml.org,2002:str"
    return dumper.represent_scalar(tag, value, style="|" if "\n" in value.strip("\n") else None)


VarsDumper.add_representer(str, write_text)


def plain(value):
    """Return a copy made only of Python's own types. Ansible's types can carry more than YAML can."""
    if isinstance(value, Mapping):
        return dict((str(plain(k)), plain(v)) for k, v in value.items())
    if isinstance(value, (list, tuple)):
        return [plain(v) for v in value]
    if value is None or isinstance(value, (bool, int, float)):
        return value
    return "".join(to_text(value))


def to_vars(variables):
    """Return a dictionary as YAML for a vars file."""
    if not isinstance(variables, Mapping):
        raise AnsibleFilterError("to_vars needs a dictionary of variables, not %s." % type(variables).__name__)
    out = []
    for name, value in plain(variables).items():
        if isinstance(value, list) and len(value) > 1 and all(isinstance(item, dict) and item for item in value):
            # A blank line between the objects of a list makes a long file easier to read.
            items = [textwrap.indent(write([item]), "  ") for item in value]
            out.append(write({name: None}).replace(" null", "", 1) + "\n".join(items))
        else:
            out.append(write({name: value}))
    return "".join(out)


def write(value):
    return yaml.dump(
        value, Dumper=VarsDumper, sort_keys=False, allow_unicode=True, width=WIDTH, default_flow_style=False
    )


class FilterModule:
    """The filters in this file."""

    def filters(self):
        return {"to_vars": to_vars}
