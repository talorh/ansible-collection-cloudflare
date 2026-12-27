"""Write module files from resource definitions."""

from __future__ import annotations

import pprint
import re

import yaml

from . import references
from .catalog import Area
from .define import Resource
from .model import Field
from .openapi import OpenAPI, permissions, plans
from .prose import describe, paragraphs, words

NAMESPACE = "talorh.cloudflare"
AUTHOR = "Talor Holloway (@talorh)"
FIRST_VERSION = "1.0.0"
LOOKS_SECRET = re.compile(r"(?:pass(?!ive)|secret|token|key)", re.IGNORECASE)
RESERVED = {
    "state", "id", "match_on", "recreate", "update_secrets", "api_token", "api_key", "api_email", "api_base_url",
    "api_timeout", "api_retries", "ca_path", "validate_certs",
}  # fmt: skip
SETTINGS = ("description", "comment", "notes", "expires_on", "not_before", "status")  # never identify an object
SCOPED = ("account_id", "zone_id")
DOCS_SITE = "https://developers.cloudflare.com/"

LICENCE = """# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.
"""

MODULE = '''
from __future__ import annotations

DOCUMENTATION = r"""
{documentation}"""

EXAMPLES = r"""
{examples}"""

RETURN = r"""
{returns}"""

from {collection}.plugins.module_utils.{handler_file} import {handler_import}

DEFINITION = {definition}

ARGUMENT_SPEC = {argument_spec}


def main():
    {call}


if __name__ == "__main__":
    main()
'''


class Dumper(yaml.SafeDumper):
    """Indent lists the way ansible-lint expects, and quote what YAML would misread."""

    def increase_indent(self, flow=False, indentless=False):
        return super().increase_indent(flow, False)

    def _write_words(self, text):
        """Break lines before a long word, not after it, so links stay within the line limit."""
        for index, word in enumerate(text.split(" ")):
            if index and self.column + 1 + len(word) > self.best_width:
                self.write_indent()
            elif index:
                self.stream.write(" ")
                self.column += 1
            self.stream.write(word)
            self.column += len(word)
        self.whitespace = self.indention = False

    def write_plain(self, text, split=True):
        if not split or "\n" in text or "  " in text or not text:
            return super().write_plain(text, split)
        if not self.whitespace:
            self.stream.write(" ")
            self.column += 1
        return self._write_words(text)

    def write_single_quoted(self, text, split=True):
        if not split or "\n" in text or "  " in text or text != text.strip():
            return super().write_single_quoted(text, split)
        self.write_indicator("'", True)
        self._write_words(text.replace("'", "''"))
        return self.write_indicator("'", False)


def _string(dumper, value):
    ambiguous = value.lower() in ("on", "off", "yes", "no", "y", "n", "true", "false", "null", "~")
    style = "|" if "\n" in value else ('"' if ambiguous else None)
    return dumper.represent_scalar("tag:yaml.org,2002:str", value, style=style)


Dumper.add_representer(str, _string)


def dump(value) -> str:
    return yaml.dump(value, Dumper=Dumper, sort_keys=False, width=110, allow_unicode=True)


class Module:
    """One resource module, ready to be written."""

    def __init__(self, made: Resource, area: Area, entry: dict, api: OpenAPI):
        self.made = made
        self.area = area
        self.entry = entry
        self.api = api
        self.targets: dict[str, dict] = {}
        self.name = made.name
        self.operation = api.find(*(made.create or made.read or ("GET", "/")))
        self.scoped = any("{scope}" in p for p in [*made.paths, made.list_path or ""])
        self.own_id = "id" in made.fields and made.fields["id"].is_option
        self.placeholders = self._placeholders()
        self.options = {n: f for n, f in made.fields.items() if self._is_option(n, f)}
        clash = (set(self.options) - ({"id"} if self.own_id else set())) & RESERVED
        if clash:
            raise SystemExit(f"{self.name}: rename the options {sorted(clash)} in the catalogue")

    def _placeholders(self) -> list[str]:
        found: list[str] = []
        for path in [*self.made.paths, self.made.list_path or ""]:
            for name in re.findall(r"\{(\w+)\}", path):
                if name not in ("scope", "id", *found):
                    found.append(name)
        return found

    def _is_option(self, name: str, field: Field) -> bool:
        if name in SCOPED and (field.where != "body" or name in (self.entry.get("scopes") or [])):
            return False
        return field.is_option or name in self.placeholders

    @property
    def body_options(self) -> dict[str, Field]:
        return {n: f for n, f in self.options.items() if f.where in ("body", "none") and n not in self.path_options}

    @property
    def path_options(self) -> dict[str, Field]:
        return {n: f for n, f in self.options.items() if n in self.placeholders}

    @property
    def query_options(self) -> dict[str, Field]:
        return {n: f for n, f in self.options.items() if f.where == "query"}

    @property
    def local_options(self) -> dict[str, Field]:
        return {n: f for n, f in self.options.items() if f.where == "local"}

    @property
    def scopes(self) -> list[str]:
        """Return which of account_id and zone_id the module takes."""
        if self.scoped:
            return list(SCOPED)
        return [n for n in SCOPED if n in self.placeholders or n in (self.entry.get("scopes") or [])]

    @property
    def has_id_option(self) -> bool:
        return self.made.uses_id and not self.own_id

    @property
    def has_match(self) -> bool:
        return self.has_id_option and bool(self.made.list_path and self.made.match)

    @property
    def immutable(self) -> list[str]:
        return [n for n, f in self.body_options.items() if f.immutable and n != "id"]

    @property
    def can_recreate(self) -> bool:
        return bool(self.made.delete and self.made.create and (self.immutable or not self.made.update))

    @property
    def has_secrets(self) -> bool:
        return any(_has_secret(f) for f in self.body_options.values())

    @property
    def required(self) -> list[str]:
        given = self.entry.get("required")
        if given is not None:
            return list(given)
        return [n for n, f in self.body_options.items() if f.required and n != "id"]

    @property
    def title(self) -> str:
        return self.entry.get("title") or words(self.name)

    # Definition

    def definition(self) -> dict:
        made = self.made
        out = {"name": self.name, "fields": tree(self.body_options | self._sent_path_options())}
        for action in ("create", "read", "update", "delete"):
            call = getattr(made, action)
            if call:
                out[action] = list(call)
        if made.list_path:
            out["list"] = made.list_path
        if made.id_field != "id":
            out["id"] = made.id_field
        if self.has_match or (made.match and made.list_path and not made.read):
            out["match"] = made.match
            if made.query:
                out["query"] = made.query
        if self.required:
            out["required"] = self.required
        if self.immutable:
            out["immutable"] = self.immutable
        defaults = self.entry.get("defaults")
        if defaults is None:
            defaults = {f.wire: f.default for f in self.body_options.values() if f.default not in (None, "")}
        if defaults:
            out["defaults"] = defaults
        if self.query_options:
            out["path_query"] = {n: f.wire for n, f in self.query_options.items()}
        for key in (
            "headers",
            "option_headers",
            "body",
            "gone",
            "whole",
            "dead",
            "list_query",
            "read_query",
            "partial",
            "missing",
            "slow_list",
        ):
            if self.entry.get(key):
                out[key] = self.entry[key]
        in_path = {n: f.ref for n, f in self.path_options.items() if f.ref and f.where != "body"}
        if in_path:
            out["path_refs"] = in_path
        needed = references.used({**self.path_options, **self.body_options})
        if needed:
            out["targets"] = {name: self.targets[name] for name in sorted(needed)}
        return out

    def _needs(self, name: str) -> bool:
        """Path options are required, unless the catalogue says there is another way to find the object."""
        return (self.entry.get("options") or {}).get(name, {}).get("required") is not False

    def _sent_path_options(self) -> dict[str, Field]:
        """Return path options that also belong in the body, such as a bucket's name."""
        return {n: f for n, f in self.path_options.items() if f.where == "body"}

    # Argument spec

    def argument_spec(self) -> dict:
        spec: dict = {}
        for name in self.scopes:
            spec[name] = {"type": "str"} if self.scoped else {"type": "str", "required": True, "_env": name}
        if self.has_id_option:
            spec["id"] = {"type": "str"}
        for name, field in self.path_options.items():
            spec[name] = {**option_spec(name, field), "required": self._needs(name)}
            if not spec[name]["required"]:
                del spec[name]["required"]
        for name, field in {**self.body_options, **self.query_options, **self.local_options}.items():
            spec[name] = option_spec(name, field)
            spec[name].pop("required", None)
        if self.own_id:
            spec["id"]["required"] = True
        if self.has_match and not self.entry.get("identity"):
            names = [
                n
                for n, f in self.body_options.items()
                if f.type in ("str", "int", "float") and not f.secret and not f.hidden and n not in SETTINGS
            ]
            names += [n for n in self.made.match if n not in names]
            spec["match_on"] = {"type": "list", "elements": "str", "choices": sorted(names), "default": self.made.match}
        if self.can_recreate:
            spec["recreate"] = {"type": "bool", "default": False}
        if self.has_secrets:
            spec["update_secrets"] = {"type": "str", "choices": ["on_create", "always"], "default": "on_create"}
        if self.made.delete:
            spec["state"] = {"type": "str", "choices": ["present", "absent"], "default": "present"}
        return spec

    # Documentation

    def documentation(self) -> dict:
        action = "Manage" if self.made.delete else "Configure"
        about = [s.strip() for s in _sentences(self.entry.get("about") or "")]
        lines = about or paragraphs((self.operation or {}).get("description") or "") or [f"{action} {self.title}."]
        doc: dict = {
            "module": self.name,
            "short_description": f"{action} Cloudflare {self.title}",
            "version_added": FIRST_VERSION,
            "author": AUTHOR,
            "description": lines,
        }
        fragments = [f"{NAMESPACE}.auth", f"{NAMESPACE}.attributes"]
        doc["extends_documentation_fragment"] = fragments
        doc["options"] = self.option_docs()
        doc["notes"] = self.notes()
        doc["seealso"] = self.seealso()
        return doc

    def option_docs(self) -> dict:
        spec, docs = self.argument_spec(), {}
        for name, rules in spec.items():
            field = self.options.get(name)
            if name in self.scopes:
                docs[name] = self.scope_doc(name)
            elif name in RESERVED and not (self.own_id and name == "id"):
                docs[name] = {"description": self.common_doc(name), **doc_rules(rules)}
            else:
                docs[name] = option_doc(name, field, rules)
                if name in self.required and self.made.create:
                    docs[name]["description"].append(
                        "Required when the object doesn't exist yet." if self.made.delete else "Required."
                    )
                if name in self.immutable:
                    docs[name]["description"].append(
                        "Can't be changed on an existing object. See O(recreate)."
                        if self.can_recreate
                        else "Can't be changed once it is set."
                    )
        link_options(docs, set(spec))
        return docs

    def scope_doc(self, name: str) -> dict:
        kind = name.split("_")[0]
        article = "an" if kind == "account" else "a"
        text = [f"The ID or name of the {kind}."]
        if self.scoped:
            other = "zone_id" if name == "account_id" else "account_id"
            text.append(f"Set this for {article} {kind}, or O({other}) instead. Exactly one is required.")
            return {"description": text, "type": "str"}
        text.append(f"If you leave it out, the module uses the E(CLOUDFLARE_{name.upper()}) environment variable.")
        return {"description": text, "type": "str", "required": True}

    def common_doc(self, name: str) -> list[str]:
        singular = self.entry.get("singular") or words(self.name)
        if name == "id":
            if self.entry.get("identity"):
                return [f"The ID of an existing {singular}.", self.entry["identity"]]
            if self.has_match:
                matched = " and ".join(f"O({m})" for m in self.made.match)
                return [
                    f"The ID of an existing {singular}.",
                    f"You only need it to change {matched}, or when more than one object matches O(match_on).",
                ]
            return [f"The ID of an existing {singular}.", "Without it the module creates a new one on every run."]
        return {
            "match_on": [
                f"The options that identify an existing {singular} when O(id) isn't set.",
                "The module fails rather than guess when more than one object matches.",
            ],
            "recreate": [
                "Whether to delete the object and create it again when an option that can't be changed is different.",
                "The new object has a new ID, and anything that uses the old one is affected.",
            ],
            "update_secrets": [
                "When to send values that Cloudflare doesn't show again, such as passwords and keys.",
                "With V(on_create) they are sent when the object is created, and may be sent along with other changes.",
                "With V(always) they are sent on every run, which always reports a change.",
            ],
            "state": [
                f"Whether the {singular} should exist.",
                "V(present) creates it, or updates the options you set and leaves the rest alone.",
                "V(absent) deletes it.",
            ],
        }[name]

    def plan_names(self) -> list[str]:
        given = self.entry.get("plans")
        return given if given is not None else plans(self.operation)

    def permission_names(self) -> list[str]:
        """Return the token permissions, shortest useful list first."""
        found = self.entry.get("permissions") or self.made.scopes or permissions(self.operation)
        writes = [p for p in found if re.search(r"write|edit", p, re.IGNORECASE)]
        return sorted(set(writes or found))

    def notes(self) -> list[str]:
        notes = list(self.entry.get("notes") or [])
        names = self.permission_names()
        if len(names) == 1:
            notes.append(f"The API token needs the C({names[0]}) permission.")
        elif names:
            shown = ", ".join(f"C({n})" for n in names[:8])
            more = f", or one of {len(names) - 8} others" if len(names) > 8 else ""
            notes.append(
                f"The API token needs at least one of these permissions, depending on what you manage - {shown}{more}."
            )
        on = self.plan_names()
        if on and len(on) < 4:
            notes.append(f"Available on these zone plans - {', '.join(p.capitalize() for p in on)}.")
        if not self.made.delete:
            notes.append("Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.")
        if self.has_match is False and self.has_id_option:
            notes.append("Cloudflare can't list these objects, so keep the returned ID and pass it as O(id) next time.")
        return notes

    def seealso(self) -> list[dict]:
        out = []
        if self.entry.get("docs"):
            out.append(
                {
                    "name": f"Cloudflare documentation for {self.title}",
                    "description": "Product guide, limits and plan details.",
                    "link": DOCS_SITE + self.entry["docs"].lstrip("/"),
                }
            )
        out.append({"module": f"{NAMESPACE}.resource_info"})
        return out

    def examples(self) -> list[dict]:
        out = []
        for example in self.entry.get("examples") or []:
            if "raw" in example:
                out.append({"name": example["name"], **example["raw"]})
                continue
            options = self.example_options(example)
            if self.made.delete:
                options["state"] = example.get("state", "present")
            out.append({"name": example["name"], f"{NAMESPACE}.{self.name}": options, **(example.get("task") or {})})
        return out

    def example_options(self, example: dict) -> dict:
        """Return an example's options with the usual account or zone filled in."""
        usual = {"account_id": "Example Bank", "zone_id": "example.com"}
        needed = self.scopes
        if self.scoped:
            needed = [] if set(usual) & set(example["options"]) else [f"{self.area.scope}_id"]
        added = {n: usual[n] for n in needed if n not in example["options"]}
        return {**added, **example["options"]}

    def returns(self) -> dict:
        contains = {}
        listed = self.api.resolve(self.api.result_schema(self.operation)) if self.operation else {}
        samples = (listed or {}).get("properties") or {}
        for name, field in self.made.fields.items():
            if field.where in ("path", "query") and name not in ("id", "account_id", "zone_id"):
                continue
            contains[name] = return_doc(name, field)
            sample = self.api.resolve(samples.get(field.wire) or {}).get("example")
            if isinstance(sample, (str, int, float, bool)) and _fits(sample, field.type) and not field.secret:
                contains[name]["sample"] = sample
        out = {
            "resource": {
                "description": [
                    "The object as Cloudflare returns it, with option names in place of API names.",
                    "Empty when O(state=absent)." if self.made.delete else "The settings after the module ran.",
                ],
                "returned": "success",
                "type": "dict",
                "contains": contains,
            }
        }
        if self.made.uses_id:
            out["id"] = {
                "description": "The object's ID.",
                "returned": "when the object exists or was deleted",
                "type": "str",
            }
        return out

    # Checks

    def check_examples(self) -> list[str]:
        problems = []
        spec = self.argument_spec()
        for action in ("create", "read", "update", "delete", "list"):
            path = str(self.definition().get(action))
            unknown = set(re.findall(r"\{(\w+)\}", path)) - set(spec) - {"id", "scope"}
            problems += [f"{self.name}: {action} needs {name}, which isn't an option" for name in sorted(unknown)]
        made = self.made
        if made.read and "{id}" not in made.read[1] and any("{id}" in c[1] for c in (made.update, made.delete) if c):
            problems.append(f"{self.name}: it reads {made.read[1]} but changes an object with an ID")
        given = [e for e in self.entry.get("examples") or [] if "raw" not in e]
        if not given:
            problems.append(f"{self.name}: no examples")
        for example in given:
            where = f"{self.name}: example {example['name']!r}"
            problems += [f"{where}: {p}" for p in check_options(spec, self.example_options(example))]
            present = example.get("state", "present") == "present"
            if present and "id" not in example["options"] and not example.get("existing"):
                problems += [f"{where}: missing {n}" for n in self.required if n not in example["options"]]
            if self.scoped and len({"account_id", "zone_id"} & set(self.example_options(example))) != 1:
                problems.append(f"{where}: needs exactly one of account_id and zone_id")
        return problems

    # Output

    def text(self) -> str:
        handler = self.entry.get("handler")
        handler_file, handler_import = "resource", "run_module"
        extra = ""
        if handler:
            handler_file, handler_import = handler.split(".")
            extra = f", resource_class={handler_import}"
        names = [handler_import] + (
            ["scope_argument_spec"] if any("_env" in s for s in self.argument_spec().values()) else []
        )
        call = f"run_module(DEFINITION, ARGUMENT_SPEC{extra}{self._rules()})"
        imports = f"from ansible_collections.{NAMESPACE}.plugins.module_utils.resource import (\n"
        needed = sorted({"run_module", *names} - ({handler_import} if handler else set()))
        text = (
            "#!/usr/bin/python\n"
            + LICENCE
            + MODULE.format(
                documentation=dump(self.documentation()),
                examples=dump(self.examples()),
                returns=dump(self.returns()),
                collection=f"ansible_collections.{NAMESPACE}",
                handler_file=handler_file,
                handler_import=handler_import if handler else ", ".join(needed),
                definition=pprint.pformat(self.definition(), width=110, sort_dicts=False),
                argument_spec=spec_text(self.argument_spec()),
                call=call,
            )
        )
        if handler:
            line = f"from ansible_collections.{NAMESPACE}.plugins.module_utils.{handler_file} import {handler_import}\n"
            text = text.replace(line, line + imports + "".join(f"    {n},\n" for n in needed) + ")\n")
        return text

    def _rules(self) -> str:
        if not self.scoped:
            return ""
        return ', mutually_exclusive=[("account_id", "zone_id")], required_one_of=[("account_id", "zone_id")]'


def _sentences(text: str) -> list[str]:
    return re.split(r"(?<=[.!?])\s+(?=[A-Z])", " ".join(text.split())) if text.strip() else []


def _fits(sample, kind: str) -> bool:
    kinds = {"str": str, "bool": bool, "int": int, "float": (int, float)}
    return kind in kinds and isinstance(sample, kinds[kind]) and (kind == "bool") == isinstance(sample, bool)


def _has_secret(field: Field) -> bool:
    return field.secret or field.hidden or any(_has_secret(f) for f in (field.fields or {}).values() if f.is_option)


def tree(fields: dict[str, Field], item: bool = False) -> dict:
    """Return the runtime field tree, leaving out everything that has its default value.

    Fields inside a list also say what happens when the user leaves them out, because lists are replaced as a whole.
    """
    out = {}
    for name, field in fields.items():
        settings: dict = {}
        if field.wire != name:
            settings["wire"] = field.wire
        for key, attr in (("map", "is_map"), ("unordered", "unordered"), ("secret", "secret"), ("hidden", "hidden"),
                          ("nocase", "nocase"), ("lower", "lower"), ("duration", "duration"), ("txt", "txt"), ("quiet", "quiet"), ("replace", "replace")):  # fmt: skip
            if getattr(field, attr) and not (key == "hidden" and field.secret):
                settings[key] = True
        if field.secret and field.required:
            settings["needed"] = True
        if field.accepts:
            settings["accepts"] = field.accepts
        if field.pick:
            settings["pick"] = field.pick
        if field.by:
            settings["by"] = field.by
        if field.ref:
            settings["ref"] = field.ref
        if item and field.default not in (None, ""):
            settings["default"] = field.default
        elif item and field.computed:
            settings["kept"] = True
        if field.fields is not None:
            inner = {n: f for n, f in field.fields.items() if f.is_option and f.where != "local"}
            settings["fields"] = tree(inner, item or field.type == "list" or field.is_map or field.replace)
        out[name] = settings
    return out


def option_spec(name: str, field: Field) -> dict:
    spec: dict = {"type": field.type}
    if field.elements:
        spec["elements"] = field.elements
    if field.choices:
        spec["choices"] = field.choices
    if field.required and not field.secret:
        spec["required"] = True  # a secret is only needed to create or change something, so the engine checks those
    if field.where == "local" and field.default is not None:
        spec["default"] = field.default
    if field.fields is not None and not field.is_map:
        spec["options"] = {n: option_spec(n, f) for n, f in field.fields.items() if f.is_option}
    if field.secret:
        spec["no_log"] = True
    elif LOOKS_SECRET.search(name) and field.type not in ("bool",) and not field.choices:
        spec["no_log"] = False
    return spec


def doc_rules(rules: dict) -> dict:
    return {k: v for k, v in rules.items() if k in ("type", "elements", "choices", "required", "default")}


def or_name(lines: list[str]) -> list[str]:
    """Say that an option for an ID also takes a name."""
    first, rest = lines[0], lines[1:]
    for start, better in (("The ID of", "The ID or name of"), ("The IDs of", "The IDs or names of")):
        if first.startswith(start):
            return [better + first[len(start) :], *rest]
    return [first, *rest, "You can use a name in place of an ID."]


def option_doc(name: str, field: Field, rules: dict) -> dict:
    lines = describe(name, field.description, field.limits, field.elements)
    if field.deprecated:
        lines += [f"Deprecated by Cloudflare. {p}" for p in paragraphs(field.deprecated)[:1]]
    if field.default not in (None, "") and str(field.default).lower() not in " ".join(lines).lower():
        lines.append(
            f"Cloudflare uses V({str(field.default).lower() if isinstance(field.default, bool) else field.default}) if you never set it."
        )
    if field.required and field.secret:
        lines.append("Needed to create or change this, because Cloudflare doesn't return it.")
    if field.ref:
        lines = or_name(lines)
    if field.is_map and field.fields:
        lines.append("Each key is a name you choose. Each value is a dictionary with these keys.")
        lines += [
            f"C({n}) - {describe(n, f.description, f.limits, f.elements)[0]}"
            for n, f in field.fields.items()
            if f.is_option
        ]
    doc = {"description": lines, **doc_rules(rules)}
    if "options" in rules:
        doc["suboptions"] = {n: option_doc(n, field.fields[n], inner) for n, inner in rules["options"].items()}
    return doc


def link_options(docs: dict, top: set[str], path: str = "") -> None:
    """Turn V(name) into O(name) where the text names another option."""
    for name, doc in docs.items():
        choices = {str(c) for c in doc.get("choices") or []}

        def link(match, choices=choices):
            word = match.group(1)
            if word in choices:
                return match.group(0)
            if path and word in docs:
                return f"O({path}{word})"
            return f"O({word})" if word in top else match.group(0)

        doc["description"] = [re.sub(r"\bV\((\w+)\)", link, line) for line in doc["description"]]
        if doc.get("suboptions"):
            link_options(doc["suboptions"], top, f"{path}{name}.")


def return_doc(name: str, field: Field) -> dict:
    kind = field.type
    doc = {
        "description": describe(name, field.description, {}, None)[:2],
        "returned": "when Cloudflare returns it",
        "type": kind,
    }
    if field.elements:
        doc["elements"] = field.elements
    if field.fields and not field.is_map:
        doc["contains"] = {n: return_doc(n, f) for n, f in field.fields.items()}
    return doc


def check_options(spec: dict, given: dict, where: str = "") -> list[str]:
    """Check an example against an argument spec, the way AnsibleModule would."""
    kinds = {"str": (str, int, float), "bool": bool, "int": int, "float": (int, float), "list": list, "dict": dict}
    problems = []
    for name, value in given.items():
        rules, here = spec.get(name), f"{where}{name}"
        if rules is None:
            problems.append(f"unknown option {here}")
            continue
        templated = isinstance(value, str) and "{{" in value
        kind = kinds.get(rules["type"])
        if (
            kind
            and not templated
            and (not isinstance(value, kind) or (isinstance(value, bool) and rules["type"] != "bool"))
        ):
            problems.append(f"{here} should be {rules['type']}, not {value!r}")
            continue
        for item in value if isinstance(value, list) else [value]:
            if rules.get("choices") and not (isinstance(item, str) and "{{" in item) and item not in rules["choices"]:
                problems.append(f"{here}: {item!r} isn't one of {rules['choices']}")
            if rules.get("options") and isinstance(item, dict):
                problems += check_options(rules["options"], item, here + ".")
                problems += [
                    f"{here}.{n} is required"
                    for n, r in rules["options"].items()
                    if r.get("required") and n not in item
                ]
    return problems


def spec_text(spec: dict, depth: int = 0) -> str:
    """Write an argument spec as Python source."""
    parts = []
    pad = "    " * (depth + 1)
    for name, rules in spec.items():
        if "_env" in rules:
            parts.append(f'{pad}**scope_argument_spec("{name}"),\n')
            continue
        inner = []
        for key, value in rules.items():
            text = spec_text(value, depth + 1) if key == "options" else repr(value)
            inner.append(f"{key}={text}")
        parts.append(f'{pad}"{name}": dict({", ".join(inner)}),\n')
    return "{\n" + "".join(parts) + "    " * depth + "}"
