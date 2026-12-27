"""Write one role for each area of the catalogue. A role takes a list of objects for each module and applies them."""

from __future__ import annotations

import json
import re
import shutil
import textwrap
from dataclasses import dataclass
from pathlib import Path

import yaml

from . import bulk
from .catalog import Area
from .registry import can_list
from .render import AUTHOR, NAMESPACE, NOTICE, Module, dump, dump_example

DOCS_FOLDER = "https://github.com/talorh/ansible-collection-cloudflare/blob/main/collections/ansible_collections/talorh/cloudflare"
DICT_METHODS = frozenset(dir({}))
LABEL_TYPES = ("str", "int")
# Options that hold a whole file, so they are no use for telling objects apart on the screen.
WHOLE_FILES = ("content", "certificate", "certificates", "csr", "custom_html")
LOOKS_LIKE_ID = re.compile(r"^([0-9a-f]{32}|[0-9a-f]{8}-([0-9a-f]{4}-){3}[0-9a-f]{12})$")
# Each option of the connection: what it is, its type, and its value when nobody sets it (None leaves it to the module).
CONNECTION = {
    "api_token": ("A Cloudflare API token.", "str", None),
    "api_key": ("A Global API Key, for the few endpoints that don't take a token.", "str", None),
    "api_email": ("The email address of the user who owns the Global API Key.", "str", None),
    "api_base_url": ("The address of the Cloudflare API, when it isn't the usual one.", "str", None),
    "api_timeout": ("How many seconds to wait for a reply.", "int", 60),
    "api_retries": ("How many times to retry a request that was rate limited or failed for a moment.", "int", 5),
    "ca_path": ("Path to a file of CA certificates to trust.", "str", None),
    "validate_certs": ("Whether to check the TLS certificate of the API.", "bool", True),
}
PRODUCTS = ("Access", "Cloud", "Gateway", "Workers")
SECRET_CONNECTION = ("api_token", "api_key")
SCOPES = {"account_id": "The ID or name of the account.", "zone_id": "The ID or name of the zone."}


# What to show in each role's README: the things people reach for first.
SHOWN = {
    "access": ["policies", "applications"],
    "account": ["members", "notifications"],
    "ai": ["gateways"],
    "data_protection": ["dlp_detections", "dlp_profiles"],
    "delivery": ["managed_transforms", "smart_tiered_cache"],
    "devices": ["posture_checks", "profiles"],
    "dns": ["records", "dnssec"],
    "email": ["routing", "routing_rules"],
    "gateway": ["lists", "policies"],
    "load_balancing": ["monitors", "pools", "load_balancers"],
    "logs": ["logpush_jobs"],
    "media": ["live_inputs", "image_variants"],
    "network": ["gre_tunnels", "static_routes"],
    "security": ["rulesets", "turnstile_widgets"],
    "storage": ["r2_buckets", "d1_databases"],
    "tls": ["certificates", "origin_certificates"],
    "tunnels": ["cloudflared", "cloudflared_configurations", "routes"],
    "workers": ["scripts", "routes"],
    "workload_security": ["domain_lists", "policies"],
    "zone": ["settings"],
}

EXPORT_WANTED = """
# The parts to read this time.
__export_scope: "{{ 'zone_id' if export_zone_id | length > 0 else 'account_id' }}"
__export_wanted: >-
  {{ __export_resources | selectattr('scopes', 'contains', __export_scope)
     | selectattr('role', 'in', export_roles or __export_resources | map(attribute='role') | unique)
     | rejectattr('resource', 'in', [] if export_kv_values else ['workers_kv']) }}

# Each part together with what came back for it.
__export_all: "{{ __export_wanted | zip(__export_found['kinds'] | default([])) | map('combine') }}"
# What there is something to write for.
__export_read: >-
  {{ __export_all | selectattr('resources_options', 'defined')
     | rejectattr('resources_options', 'in', [[], [{}]]) }}
# What a plan or a token doesn't cover. That is normal, so the role carries on.
__export_refused: "{{ __export_all | selectattr('status', 'defined') | selectattr('status', 'in', [400, 401, 403, 404]) }}"
# Anything else went wrong, so the role stops.
__export_failed: "{{ __export_all | selectattr('msg', 'defined') | difference(__export_refused) }}"
"""

MOLECULE = (
    NOTICE
    + """---
# Runs the role with examples/{role}.yml against the stand-in API in tests/fake_cloudflare, so it needs no account.
prerun: false
driver:
  name: default
platforms:
  - name: localhost
provisioner:
  name: ansible
  playbooks:
    create: ${{MOLECULE_PROJECT_DIRECTORY}}/../../tests/molecule/create.yml
    converge: ${{MOLECULE_PROJECT_DIRECTORY}}/../../tests/molecule/converge.yml
    side_effect: ${{MOLECULE_PROJECT_DIRECTORY}}/../../tests/molecule/export.yml
    verify: ${{MOLECULE_PROJECT_DIRECTORY}}/../../tests/molecule/verify.yml
    destroy: ${{MOLECULE_PROJECT_DIRECTORY}}/../../tests/molecule/destroy.yml
  env:
    ANSIBLE_COLLECTIONS_PATH: ${{MOLECULE_PROJECT_DIRECTORY}}/../../../../..
    ANSIBLE_DISPLAY_SKIPPED_HOSTS: "false"
  inventory:
    hosts:
      all:
        hosts:
          localhost:
            ansible_connection: local
verifier:
  name: ansible
scenario:
  test_sequence:
    - syntax
    - destroy
    - create
    - converge
    - idempotence
    - side_effect
    - verify
    - destroy
"""
)


@dataclass
class Part:
    """One module that a role uses, and the variable that holds its objects."""

    role: str
    name: str
    module: Module

    @property
    def variable(self) -> str:
        return f"{self.role}_{self.name}"

    @property
    def spec(self) -> dict:
        return self.module.argument_spec()

    @property
    def single(self) -> bool:
        """Say whether there is only one of these in an account or zone, so the variable is a dictionary."""
        module = self.module
        return not module.made.list_path and not module.path_options and "id" not in self.spec

    @property
    def keyed(self) -> bool:
        """Say whether the variable is a dictionary of names and values."""
        return self.module.name == "zone_setting"

    @property
    def deletes(self) -> bool:
        return "state" in self.spec

    @property
    def secret(self) -> bool:
        """Say whether the task's result holds a secret, so its output has to be hidden.

        A secret that the user gives is an option with no_log, which Ansible keeps out of the output by itself.
        """
        examples = self.module.entry.get("examples") or []
        return bool(self.module.sensitive()) or any((e.get("task") or {}).get("no_log") for e in examples)

    @property
    def indexed(self) -> bool:
        """Say whether to loop over positions in the list, so the loop item never holds a secret option."""
        return self.module.holds_secrets and not self.single and not self.keyed

    @property
    def source(self) -> str:
        """Return the expression for the object a task is working on."""
        if self.single:
            return self.variable
        return f"__{self.role}_item" if self.indexed else "item"

    def read(self, option: str) -> str:
        """Return the expression for one option. Some names, such as items, already mean something on a dictionary."""
        return f"{self.source}['{option}']" if option in DICT_METHODS else f"{self.source}.{option}"

    @property
    def options(self) -> list[str]:
        return [name for name in self.spec if name not in SCOPES]

    @property
    def label_options(self) -> list[str]:
        """Return the options that tell one object from another."""
        module, spec = self.module, self.spec
        candidates = [*(module.made.match or []), *module.path_options, *module.required, "name", "id"]
        found = [
            name
            for name in dict.fromkeys(candidates)
            if name in spec
            and spec[name]["type"] in LABEL_TYPES
            and name not in WHOLE_FILES
            and not spec[name].get("no_log")
        ]
        return found[:2]

    @property
    def label(self) -> str:
        """Return what to show for each object while the role runs."""
        names = [n for n in self.label_options if n != "id"] or ["id"]
        if names == ["id"]:
            return f"{{{{ {self.read('id')} | default('{self.module.entry.get('singular', 'new')}') }}}}"
        if len(names) == 1:
            return f"{{{{ {self.read(names[0])} | default('') }}}}"
        first, second = (f"{self.read(n)} | default('')" for n in names)
        return f"{{{{ ({first} ~ ' ' ~ {second}) | trim }}}}"

    def value(self, option: str) -> str:
        """Return the template that reads one option."""
        if self.keyed:
            return {"setting_id": "{{ item.key }}", "value": "{{ item.value }}"}[option]
        if option in DICT_METHODS:
            return f"{{{{ {self.source}.get('{option}', omit) }}}}"
        return f"{{{{ {self.read(option)} | default(omit) }}}}"

    def scope_lines(self) -> list[str]:
        """Return the account and zone. An object can name its own, to use one list for several zones."""
        given = [s for s in SCOPES if s in self.spec]
        source, role = self.source, self.role
        if self.keyed:
            return [f'zone_id: "{{{{ {role}_zone_id | default(omit, true) }}}}"']
        if len(given) < 2 or not self.module.scoped:
            return [f'{s}: "{{{{ {source}.{s} | default({role}_{s}, true) | default(omit, true) }}}}"' for s in given]
        if self.module.area.scope == "account":
            return [
                "# It belongs to the account, unless it names a zone.",
                "account_id: >-",
                f"  {{{{ omit if {source}.zone_id | default('')",
                f"     else {source}.account_id | default({role}_account_id, true) | default(omit, true) }}}}",
                f'zone_id: "{{{{ {source}.zone_id | default(omit, true) }}}}"',
            ]
        return [
            "# It belongs to the zone when there is one, unless it names an account.",
            "account_id: >-",
            f"  {{{{ omit if {source}.zone_id | default({role}_zone_id) and not {source}.account_id | default('')",
            f"     else {source}.account_id | default({role}_account_id, true) | default(omit, true) }}}}",
            "zone_id: >-",
            f"  {{{{ omit if {source}.account_id | default('')",
            f"     else {source}.zone_id | default({role}_zone_id, true) | default(omit, true) }}}}",
        ]

    def bulk_task(self) -> str:
        """Return the task file for DNS records, which go to Cloudflare together."""
        role, variable = self.role, self.variable
        return (
            NOTICE
            + f"""---
# All of a zone's records go to Cloudflare in one request, with the ones to remove first.
- name: Manage {self.module.title}
  {NAMESPACE}.{bulk.NAME}:
    zone_id: "{{{{ {role}_zone_id | default(omit, true) }}}}"
    records: "{{{{ {variable} }}}}"
  register: {variable}_result
  tags:
    - {role}
    - {variable}
"""
        )

    def task(self) -> str:
        """Return the task file."""
        module = self.module
        if module.name == bulk.SOURCE:
            return self.bulk_task()
        lines = ["---"]
        if not self.single and not self.keyed:
            lines.append(f"# Runs once for each entry in {self.variable}. An option you leave out isn't sent.")
        lines += [f"- name: Manage {module.title}", f"  {NAMESPACE}.{module.name}:"]
        lines += [f"    {line}" for line in self.scope_lines()]
        options = ["setting_id", "value"] if self.keyed else self.options
        for option in options:
            if option != "state":
                lines.append(f'    {option}: "{self.value(option)}"')
        if self.deletes:
            lines.append(f"    state: \"{{{{ {self.source}.state | default('present') }}}}\"")
        when = []
        if self.single:
            when.append(f"{self.variable} | length > 0")
        else:
            loop = f"{self.variable} | dict2items" if self.keyed else self.variable
            if self.indexed:
                lines += [
                    "  # Loop over positions and not over the entries, because Ansible prints what it loops over and",
                    "  # these can hold secrets.",
                    "  vars:",
                    f'    {self.source}: "{{{{ {self.variable}[item] }}}}"',
                ]
                loop = f"range({self.variable} | length) | list"
            lines += [f'  loop: "{{{{ {loop} }}}}"', "  loop_control:"]
            label = "{{ item.key }}" if self.keyed else self.label
            lines.append(f'    label: "{label}"')
        if self.deletes:
            when.append(f"{self.source}.state | default('present') == __{self.role}_state")
        if len(when) == 1:
            lines.append(f"  when: {when[0]}")
        elif when:
            lines += ["  when:", *(f"    - {w}" for w in when)]
        lines.append(f"  register: {self.variable}_result")
        if self.secret:
            lines += ["  # The result holds a secret.", f'  no_log: "{{{{ {self.role}_hide_secrets }}}}"']
        lines += ["  tags:", f"    - {self.role}", f"    - {self.variable}"]
        return NOTICE + "\n".join(lines) + "\n"

    @property
    def about(self) -> str:
        """Return the module's own summary, in one line."""
        return self.module.documentation()["description"][0]

    @property
    def plans(self) -> str:
        on = self.module.plan_names()
        if not on or len(on) > 3:
            return ""
        return ", ".join(p.capitalize() for p in on)

    @property
    def needs(self) -> str:
        """Return the plans in words, such as a Pro, Business or Enterprise plan."""
        names = self.plans.split(", ")
        article = "an" if names[0][0] in "AEIOU" else "a"
        return f"{article} {' or '.join([', '.join(names[:-1]), names[-1]] if names[1:] else names)} plan"

    def argument(self) -> dict:
        """Return the variable's entry in the argument spec."""
        module = f"M({NAMESPACE}.{self.module.name})"
        if self.keyed:
            return {
                "type": "dict",
                "default": {},
                "description": [
                    "Settings of the zone, as names and values.",
                    f"See {module} for the settings.",
                ],
            }
        docs = self.module.option_docs()
        options = {}
        for name, rules in self.spec.items():
            entry = {"type": rules.get("type", "str"), "description": first_sentence(docs[name]["description"])}
            for key in ("elements", "choices", "no_log"):
                if key in rules:
                    entry[key] = rules[key]
            if rules.get("required") and name not in SCOPES:
                entry["required"] = True
            options[name] = entry
        out = {"type": "dict" if self.single else "list", "description": [self.about, f"See {module} for details."]}
        if not self.single:
            out["elements"] = "dict"
        out["default"] = {} if self.single else []
        out["options"] = options
        return out

    def hint(self, about: str) -> str:
        """Return what an example needs a reader to know, beyond its name."""
        return next((e.get("hint", "") for e in self.module.entry.get("examples") or [] if e["name"] == about), "")

    def examples(self, every: bool = True) -> list[tuple[str, dict]]:
        """Return the catalogue's examples that say what should exist, as (what it does, options)."""
        found, labels = [], []
        for example in self.module.entry.get("examples") or []:
            if "raw" in example or example.get("existing") or example.get("state", "present") != "present":
                continue
            if re.search(r"\{\{ \w+\.\w+ \}\}", str(example["options"])):
                continue  # it uses the result of an earlier task
            label = [example["options"].get(n) for n in self.label_options]
            if label in labels and any(label):
                continue  # it changes what an earlier example makes
            labels.append(label)
            found.append((example["name"], example["options"]))
        return found if every else found[:1]


def first_sentence(text) -> str:
    return text if isinstance(text, str) else text[0]


class Role:
    """Everything in one role's folder."""

    def __init__(self, area: Area, names: dict[str, str], modules: dict[str, Module], shown: list[str] = ()):
        self.shown = list(shown)
        self.name = area.name
        self.area = area
        self.parts = [Part(self.name, name, modules[resource]) for resource, name in names.items()]

    @property
    def scopes(self) -> list[str]:
        return [s for s in SCOPES if any(f"{self.name}_{s}" in line for p in self.parts for line in p.scope_lines())]

    @property
    def phrase(self) -> str:
        """Return the area's title for the middle of a sentence. Product names keep their capital."""
        title = {"Account": "accounts and members"}.get(self.area.title, self.area.title)
        first = title.split()[0]
        return title if first in PRODUCTS or first.isupper() else title[0].lower() + title[1:]

    @property
    def has_secrets(self) -> bool:
        return any(p.secret for p in self.parts)

    def files(self) -> dict[str, str]:
        out = {
            "tasks/main.yml": self.main(),
            "defaults/main.yml": self.defaults(),
            "meta/main.yml": self.meta(),
            "meta/argument_specs.yml": self.argument_specs(),
            "README.md": self.readme(),
        }
        for part in self.parts:
            out[f"tasks/{part.name}.yml"] = part.task()
        out["molecule/default/molecule.yml"] = MOLECULE.format(role=self.name)
        out["molecule/default/vars.yml"] = self.test_vars()
        out["molecule/default/seeds.json"] = json.dumps(self.seeds(), indent=2) + "\n"
        return out

    def seeds(self) -> list[dict]:
        """Return the objects from other roles that this role's examples refer to."""
        made = made_by_all(self.parts)
        made["/zones"] = {"example.com"}  # the stand-in has it from the start
        found = {}
        for part in self.parts:
            for target, name in references(part):
                rule = part.module.targets[target]
                if name not in made.get(rule["list"], set()):
                    found[rule["list"], name] = rule["name"]
        account, zone = "accounts/" + "a" * 32, "zones/" + "b" * 32
        out = []
        for (path, name), field in sorted(found.items()):
            path = path.replace("accounts/{account_id}", account).replace("zones/{zone_id}", zone)
            path = path.replace("{scope}", zone if self.area.scope == "zone" else account)
            body: dict = {}
            inner = body
            *parents, last = field.split(".")
            for parent in parents:
                inner = inner.setdefault(parent, {})
            inner[last] = name
            out.append({"list": path, "body": body})
        return out

    def test_vars(self) -> str:
        """Return what the shared Molecule playbooks need to know about this role."""
        used = [p for p in self.parts if p.examples()]
        # Removing the account would leave nothing to test the rest in.
        removable = [p for p in used if p.deletes and p.module.name != "account"]
        return (
            NOTICE
            + "---\n"
            + dump(
                {
                    "test_role": f"{NAMESPACE}.{self.name}",
                    "test_lists": [p.variable for p in removable if not p.single],
                    "test_dicts": [p.variable for p in removable if p.single],
                    "test_lasting": {p.variable: {} if p.single or p.keyed else [] for p in used if p not in removable},
                }
            )
        )

    def main(self) -> str:
        """Return the file that decides which task files run, and in which order."""
        removable = [p for p in reversed(self.parts) if p.deletes and p.module.name != bulk.SOURCE]
        lines = [
            "---",
            "# Each kind of object has its own file in this folder, and its own variable. A file only runs when its",
            "# variable has something in it.",
        ]
        if removable:
            lines += [
                "#",
                "# 1. Create and update, in this order, because later things can use earlier ones.",
                "# 2. Remove whatever has state: absent, in the opposite order.",
            ]
        lines += [
            f"- name: Manage {self.phrase}",
            "  # How to reach Cloudflare. Every task below uses these.",
            "  module_defaults:",
            f"    group/{NAMESPACE}.all:",
        ]
        lines += [
            f'      {o}: "{{{{ {self.name}_{o}{" | default(omit, true)" if usual is None else ""} }}}}"'
            for o, (_about, _kind, usual) in CONNECTION.items()
        ]
        lines += ["  block:", *self.include("Create and update objects", self.parts, "present")]
        if removable:
            lines += ["", *self.include("Remove objects", removable, "absent")]
        return NOTICE + "\n".join(lines) + "\n"

    def include(self, name: str, parts: list[Part], state: str) -> list[str]:
        """Return a task that runs the task files that have something to do, so an unused one costs nothing."""
        given = f"lookup('ansible.builtin.vars', '{self.name}_' ~ __{self.name}_part)"
        when = [f"      when: {given} | length > 0"]
        if state == "absent":
            when = [
                "      # Only the kinds that have something to remove.",
                "      when: >-",
                f"        [{given}] | flatten",
                "        | selectattr('state', 'defined') | selectattr('state', 'equalto', 'absent') | length > 0",
            ]
        return [
            f"    - name: {name}",
            f'      ansible.builtin.include_tasks: "{{{{ role_path }}}}/tasks/{{{{ __{self.name}_part }}}}.yml"',
            "      loop:",
            *(f"        - {p.name}" for p in parts),
            "      loop_control:",
            f"        loop_var: __{self.name}_part",
            *when,
            "      vars:",
            f"        __{self.name}_state: {state}",
            "      # One tag for each part, so --tags can pick a single one.",
            "      tags:",
            f"        - {self.name}",
            *(f"        - {p.variable}" for p in parts),
        ]

    def defaults(self) -> str:
        """Return every variable of the role, with what it is for."""
        lines = [
            "---",
            "# What to manage",
            "# Everything is empty until you fill it in. examples/" + self.name + ".yml has an example of each one.",
        ]
        for part in self.parts:
            title = part.module.title
            empty = "{}" if part.single or part.keyed else "[]"
            plans = f" Needs {part.needs}." if part.plans else ""
            lines += [
                "",
                f"# {capital(title)}.{plans} Options: ansible-doc {NAMESPACE}.{part.module.name}",
            ]
            lines.append(f"{part.variable}: {empty}")
        lines += [
            "",
            "# How to reach Cloudflare",
            "# Each one falls back to a variable that all roles share, so set cloudflare_api_token once for everything.",
        ]
        for option, (about, _kind, usual) in CONNECTION.items():
            fallback = "''" if usual is None else str(usual).lower()
            lines += ["", f"# {about}", f'{self.name}_{option}: "{{{{ cloudflare_{option} | default({fallback}) }}}}"']
        for scope in self.scopes:
            lines += ["", f"# {SCOPES[scope]}", f"{self.name}_{scope}: \"{{{{ cloudflare_{scope} | default('') }}}}\""]
        if self.has_secrets:
            lines += [
                "",
                "# Set this to false to see full results while you look into a problem. Secrets then show up too.",
                f"{self.name}_hide_secrets: true",
            ]
        return NOTICE + "\n".join(lines) + "\n"

    def argument_specs(self) -> str:
        options = {}
        for option, (about, kind, _usual) in CONNECTION.items():
            options[f"{self.name}_{option}"] = {
                "type": kind,
                "description": [about, f"Falls back to C(cloudflare_{option})."],
            }
        for option in SECRET_CONNECTION:
            options[f"{self.name}_{option}"]["no_log"] = True
        for scope in self.scopes:
            options[f"{self.name}_{scope}"] = {
                "type": "str",
                "description": [SCOPES[scope], f"Falls back to C(cloudflare_{scope})."],
            }
        if self.has_secrets:
            options[f"{self.name}_hide_secrets"] = {
                "type": "bool",
                "default": True,
                "description": ["Whether to hide the results of tasks that handle secrets."],
            }
        for part in self.parts:
            options[part.variable] = part.argument()
        spec = {
            "short_description": f"Manage Cloudflare {self.phrase}",
            "description": [self.area.about, "Objects you don't list are left alone."],
            "options": options,
        }
        return NOTICE + "---\n" + dump({"argument_specs": {"main": spec}})

    def meta(self) -> str:
        info = {
            "author": AUTHOR.split(" (")[0],
            "description": self.area.about,
            "license": "GPL-3.0-or-later",
            "min_ansible_version": "2.16",
            "platforms": [{"name": "GenericLinux", "versions": ["all"]}],
            "galaxy_tags": ["cloudflare", self.name.replace("_", "")],
        }
        return NOTICE + "---\n" + dump({"galaxy_info": info, "dependencies": []})

    def readme(self) -> str:
        area, name = self.area, self.name
        rows = []
        for part in self.parts:
            kind = "dict" if part.single or part.keyed else "list"
            module = part.module.name
            rows.append(
                f"| `{part.variable}` | {kind} | {capital(part.module.title)} "
                f"| `{module}` | {part.plans or '-'} |"
            )
        permissions = sorted({p for part in self.parts for p in part.module.permission_names()})
        lines = [
            "<!-- Generated by tools/generator. Change that, not this file. -->",
            "",
            f"# {name}",
            "",
            area.about,
            "",
            "You describe what you want in variables, and the role creates, updates or removes it. "
            "It leaves everything you don't list alone.",
            "",
            "## Requirements",
            "",
            "- ansible-core 2.16 or later. Nothing else needs installing.",
            "- A Cloudflare API token in `cloudflare_api_token` or the `CLOUDFLARE_API_TOKEN` environment variable.",
        ]
        if permissions:
            lines += ["", "The token needs the permissions for the parts you use:", ""]
            lines += [f"- {p}" for p in permissions]
        lines += ["", "## Example", "", "```yaml", self.example().rstrip(), "```", ""]
        lines += [
            f"[examples/{name}.yml]({DOCS_FOLDER.replace('collections/ansible_collections/talorh/cloudflare', 'examples')}/{name}.yml) has an example of everything in the table.",
            "",
        ]
        lines += ["## Variables", ""]
        lines += ["| Variable | Type | What it holds | Module | Plans |", "| --- | --- | --- | --- | --- |", *rows, ""]
        lines += [
            "The options of each object are the options of its module, so read them with "
            f"`ansible-doc {NAMESPACE}.{self.shown_parts[0].module.name}`. A dash under plans means it isn't tied to one.",
            "",
            "These say where to connect. Each falls back to a variable that all roles share:",
            "",
            "| Variable | Falls back to | What it is |",
            "| --- | --- | --- |",
        ]
        for option, (about, _kind, _usual) in CONNECTION.items():
            lines.append(f"| `{name}_{option}` | `cloudflare_{option}` | {about} |")
        for scope in self.scopes:
            lines.append(f"| `{name}_{scope}` | `cloudflare_{scope}` | {SCOPES[scope]} |")
        lines += [
            "",
            *self.notes(),
            "## Licence",
            "",
            "GPL-3.0-or-later",
            "",
        ]
        return "\n".join(lines)

    def notes(self) -> list[str]:
        name = self.name
        lines = ["## Good to know", ""]
        if any(p.module.name == bulk.SOURCE for p in self.parts):
            lines.append(
                f"- DNS records go to Cloudflare together, with the `{bulk.NAME}` module. A zone with a thousand records "
                "takes a handful of requests, and a change that Cloudflare refuses changes nothing."
            )
        if any(p.deletes for p in self.parts):
            lines.append(
                "- To delete something, set `state: absent` on it. Removing it from the list only makes Ansible stop "
                "managing it."
            )
        if any(p.module.scoped for p in self.parts):
            if self.area.scope == "account":
                lines.append(
                    "- Some objects can belong to an account or a zone. They go in the account. Put `zone_id` on an "
                    "object to send it to a zone instead."
                )
            else:
                lines.append(
                    "- Some objects can belong to an account or a zone. They go in the zone when "
                    f"`{name}_zone_id` is set. Put `account_id` on an object to send it to the account."
                )
        elif "zone_id" in self.scopes:
            lines.append("- An object can have its own `zone_id`, so one list can cover several zones.")
        part = next((p for p in [*self.shown_parts, *self.parts] if not p.single and not p.keyed), None)
        if part:
            result = f"{part.variable}_result"
            if part.module.name == bulk.SOURCE:
                lines.append(
                    f"- Results are in `<variable>_result`. For example, `{result}.records[0].id` is the ID of the first record."
                )
            else:
                lines.append(
                    f"- Results are in `<variable>_result`. For example, `{result}.results[0].id` is the ID of the first "
                    "object. A run that also removes something from that list leaves the removals there instead."
                )
        if self.has_secrets:
            lines.append(
                f"- Tasks that handle secrets hide their output. Set `{name}_hide_secrets: false` for a moment to see "
                "why one fails."
            )
        lines.append(f"- To run one part, use its variable as a tag, such as `--tags {self.shown_parts[0].variable}`.")
        return [*lines, ""]

    @property
    def shown_parts(self) -> list[Part]:
        return [p for name in self.shown for p in self.parts if p.name == name]

    def example(self) -> str:
        """Return a short playbook with the things people use most."""
        roles_vars = {}
        for part in self.shown_parts:
            found = part.examples(every=False)
            if found:
                options = found[0][1]
                if part.keyed:
                    roles_vars[part.variable] = {o["setting_id"]: o["value"] for _n, o in part.examples()[:3]}
                else:
                    roles_vars[part.variable] = options if part.single else [options]
        scope = {
            f"cloudflare_{s}": v
            for s, v in (("account_id", "Example Company"), ("zone_id", "example.com"))
            if s in self.scopes
        }
        play = {
            "name": f"Manage {self.area.title}",
            "hosts": "localhost",
            "connection": "local",
            "gather_facts": False,
            "roles": [f"{NAMESPACE}.{self.name}"],
            "vars": {**scope, **roles_vars},
        }
        order = ("name", "hosts", "connection", "gather_facts", "vars", "roles")
        return dump([{k: play[k] for k in order}])

    def example_file(self) -> str:
        """Return a vars file with every example, for examples/ in the project."""
        lines = [
            NOTICE.rstrip(),
            "#",
            f"# {self.area.title}",
            *comment(plain_text(self.area.about)),
            "#",
            "# How to use this file",
            f"#   1. Copy the parts you need into host_vars/<your zone or account>/{self.name}.yml.",
            "#   2. Change the values. Names, addresses and IDs here are made up.",
            f"#   3. See what would change: ansible-playbook site.yml --tags {self.name} --check --diff",
            "---",
        ]
        for part in self.parts:
            found = part.examples()
            if not found:
                continue
            title = part.module.title
            lines.append(f"# {capital(title)}")
            lines += comment(plain_text(part.about))
            if part.plans:
                lines.append(f"# Needs {part.needs}.")
            lines += [f"# Every option: ansible-doc {NAMESPACE}.{part.module.name}", f"{part.variable}:"]
            items = []
            for example in found[:1] if part.single else found:
                about, options = example
                item = comment(about, 2) + comment(part.hint(about), 2)
                if part.keyed:
                    item += indent(dump_example({options["setting_id"]: options["value"]}), 2)
                else:
                    item += indent(dump_example(options if part.single else [options]), 2)
                items.append("\n".join(item))
            lines += ["\n\n".join(items), ""]
        return "\n".join(lines).rstrip() + "\n"


def capital(title: str) -> str:
    """Start a title with a capital, unless its first word has its own way of writing, such as mTLS."""
    return title if title[1:2].isupper() else title[0].upper() + title[1:]


def comment(text: str, by: int = 0) -> list[str]:
    """Return text as comment lines that fit on a screen."""
    pad = " " * by + "# "
    return [pad + line for line in textwrap.wrap(text, 100 - len(pad), break_long_words=False, break_on_hyphens=False)]


def plain_text(text: str) -> str:
    """Take the documentation markup out of a sentence, because a comment shows it as it is."""
    text = re.sub(r"L\(([^,)]+), [^)]*\)", r"\1", text)
    return re.sub(r"\b[OVCEMU]\(([^)]*)\)", r"\1", text)


EXPORT = (
    NOTICE
    + """---
# What the export role reads, and the variable of the other roles that each kind of object goes in.
# A kind of all is a list, one is a dictionary, and values is a dictionary of names and values.
"""
)


def export_vars(roles: list[Role], rules: dict) -> str:
    """Return the list of everything the export role can read."""
    found = []
    for role in roles:
        for part in role.parts:
            if not can_list(part.module, rules):
                continue
            made = part.module.made
            source = made.list_path or (made.read or [None, ""])[1]
            zone_only = "zone_id" in part.spec and "account_id" not in part.spec
            in_zone = "{zone_id}" in source or zone_only
            scopes = ["zone_id", "account_id"] if "{scope}" in source else ["zone_id" if in_zone else "account_id"]
            kind = "values" if part.keyed else "one" if part.single else "all"
            found.append(
                {
                    "role": role.name,
                    "resource": part.module.name,
                    "variable": part.variable,
                    "kind": kind,
                    "scopes": scopes,
                    # Something in a zone that its role would otherwise look for in the account.
                    "own_zone": bool(part.module.scoped and role.area.scope == "account"),
                }
            )
    return EXPORT + dump({"__export_resources": found}) + EXPORT_WANTED


def indent(text: str, by: int) -> list[str]:
    return [(" " * by + line).rstrip() for line in text.rstrip("\n").split("\n")]


def load(file: Path) -> tuple[dict[str, dict[str, str]], dict[str, str]]:
    """Return the variables of each role, and the resources no role manages."""
    found = yaml.safe_load(file.read_text(encoding="utf-8"))
    return found, found.pop("left_out")


def references(part: Part) -> set[tuple[str, str]]:
    """Return the objects that a part's examples refer to by name."""
    fields = {**part.module.path_options, **part.module.body_options}
    return {pair for _name, options in part.examples() for pair in named(fields, options)}


def made_by(part: Part) -> set[str]:
    """Return the names of the objects that a part's examples make."""
    match = part.module.made.match or part.module.required or ["name"]
    return {str(options[match[0]]) for _name, options in part.examples() if match[0] in options}


def made_by_all(parts) -> dict[str, set[str]]:
    """Return the names that examples make, by the path that lists them."""
    made: dict[str, set[str]] = {}
    for part in parts:
        made.setdefault(part.module.made.list_path or "", set()).update(made_by(part))
    made["/accounts/{account_id}/tunnels"] = {
        n for path, found in made.items() if "/cfd_tunnel" in path or "/warp_connector" in path for n in found
    }
    return made


def missing_examples(roles: list[Role]) -> list[str]:
    """Return the names that examples use and no example makes, so the examples work as a set."""
    made = made_by_all(part for role in roles for part in role.parts)
    out = []
    for role in roles:
        for part in role.parts:
            for target, name in sorted(references(part)):
                where = part.module.targets[target]["list"]
                if where in made and name not in made[where]:
                    out.append(f"{part.module.name}: an example uses {target} {name!r}, which no example makes")
    return out


def problems(names: dict, left_out: dict, modules: dict[str, Module]) -> list[str]:
    managed = [resource for role in names.values() for resource in role] + list(left_out)
    out = [f"{n}: not in roles.yml" for n in modules if n not in managed]
    out += [f"{n}: in roles.yml, but there is no such module" for n in managed if n not in modules]
    return out


def write(
    out: Path, examples: Path | None, areas: dict[str, Area], names: dict, modules: dict[str, Module], rules: dict
) -> int:
    """Write every role, and the project's example vars files."""
    roles = [Role(areas[name], resources, modules, SHOWN.get(name, [])) for name, resources in names.items()]
    export = out / "roles" / "export" / "vars" / "main.yml"
    export.parent.mkdir(parents=True, exist_ok=True)
    export.write_text(export_vars(roles, rules), encoding="utf-8")
    # Every scenario exports what its role made and applies that again. The export role's own one does it with DNS.
    for path, text in next(r for r in roles if r.name == "dns").files().items():
        if path.startswith("molecule/"):
            target = out / "roles" / "export" / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
    for role in roles:
        area_name = role.name
        folder = out / "roles" / area_name
        for old in ("tasks", "defaults", "meta", "molecule"):
            shutil.rmtree(folder / old, ignore_errors=True)
        for path, text in role.files().items():
            target = folder / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
        if examples:
            examples.mkdir(parents=True, exist_ok=True)
            (examples / f"{area_name}.yml").write_text(role.example_file(), encoding="utf-8")
    return len(names)


def named(fields: dict, options: dict):
    """Yield (target, name) for every option in an example that refers to another object by name."""
    for name, value in options.items():
        field = fields.get(name)
        if field is None or value is None:
            continue
        if field.ref:
            for found in flatten(value):
                if isinstance(found, str) and not LOOKS_LIKE_ID.match(found) and "{{" not in found:
                    yield field.ref, found
        elif field.fields and field.is_map and isinstance(value, dict):
            for item in value.values():
                yield from named(field.fields, item)
        elif field.fields:
            for item in value if isinstance(value, list) else [value]:
                if isinstance(item, dict):
                    yield from named(field.fields, item)


def flatten(value):
    if isinstance(value, dict):
        value = list(value.values())
    if isinstance(value, list):
        for item in value:
            yield from flatten(item)
    else:
        yield value
