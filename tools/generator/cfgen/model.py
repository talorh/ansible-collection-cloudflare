"""Turn a provider resource's schema and Go model into a tree of module fields."""

from __future__ import annotations

import re
from dataclasses import dataclass, field

TYPES = {
    "StringAttribute": "str",
    "BoolAttribute": "bool",
    "Int64Attribute": "int",
    "Float64Attribute": "float",
    "ListAttribute": "list",
    "SetAttribute": "list",
    "MapAttribute": "dict",
    "DynamicAttribute": "raw",
    "SingleNestedAttribute": "dict",
    "ListNestedAttribute": "list",
    "SetNestedAttribute": "list",
    "MapNestedAttribute": "dict",
}
ELEMENTS = {"StringType": "str", "Int64Type": "int", "Float64Type": "float", "BoolType": "bool"}

DURATION_NAME = re.compile(r"(duration|interval|lifetime)$")


@dataclass
class Field:
    """One option or returned value."""

    name: str
    type: str
    wire: str
    description: str = ""
    elements: str | None = None
    where: str = "body"  # body, path, query, none, or local for an option only the module reads
    required: bool = False
    optional: bool = False
    computed: bool = False
    secret: bool = False
    private: bool = False  # kept out of output, though Cloudflare returns it
    hidden: bool = False
    unordered: bool = False
    nocase: bool = False
    lower: bool = False
    duration: bool = False
    immutable: bool = False
    is_map: bool = False
    choices: list | None = None
    default: object = None
    deprecated: str = ""
    limits: dict = field(default_factory=dict)
    accepts: dict | None = None
    txt: bool = False
    pick: str | None = None
    quiet: bool = False
    replace: bool = False
    shared: bool = False  # a dict that Cloudflare adds its own keys to, so only the user's keys are compared
    by: str | None = None
    ref: str | None = None
    fields: dict[str, Field] | None = None

    @property
    def is_option(self) -> bool:
        return self.required or self.optional


def attributes(schema: dict) -> dict:
    """Return the attribute map of a schema or nested object."""
    found = (schema.get("fields") or {}).get("Attributes")
    return (found.get("fields") or {}) if isinstance(found, dict) else {}


def expand(expr, helpers: dict, names: dict | None = None):
    """Replace calls to schema helper functions with what they return."""
    names = names or {}
    if isinstance(expr, list):
        return [expand(e, helpers, names) for e in expr]
    if not isinstance(expr, dict):
        return expr
    if expr.get("$id") in names:
        return names[expr["$id"]]
    raw = str(expr.get("$raw", ""))
    if raw.startswith("!") and raw[1:] in names:
        return not names[raw[1:]]
    if expr.get("$op") == "+":
        left, right = expand(expr["x"], helpers, names), expand(expr["y"], helpers, names)
        return left + right if isinstance(left, str) and isinstance(right, str) else left
    helper = helpers.get(expr.get("$call"))
    if isinstance(helper, dict) and "$return" in helper:
        given = [expand(a, helpers, names) for a in expr["args"]]
        return expand(helper["$return"], helpers, dict(zip(helper["$params"], given)))
    return {k: expand(v, helpers, names) for k, v in expr.items()}


def element_type(expr) -> str:
    if isinstance(expr, dict):
        name = str(expr.get("$id") or expr.get("$type") or "")
        for go, ansible in ELEMENTS.items():
            if name.endswith(go):
                return ansible
        if "ListType" in name or "SetType" in name:
            return "list"
        if "MapType" in name or "ObjectType" in name:
            return "dict"
        if "RFC3339" in name:
            return "str"
    return "raw"


def items(expr) -> list:
    return (expr.get("items") or []) if isinstance(expr, dict) else []


def struct_name(go_type: str) -> str:
    """Return the model struct inside a type such as *[]*X or customfield.NestedObjectList[X]."""
    inner = re.search(r"\[([\w.]+)\]$", go_type)
    if inner and not inner.group(1) == "string":
        return inner.group(1)
    return re.sub(r"^(?:\*|\[\]|map\[string\])+", "", go_type)


def tag_values(tag: str) -> dict[str, list[str]]:
    return {k: v.split(",") for k, v in re.findall(r'(\w+):"([^"]*)"', tag)}


def read_validators(target: Field, expr) -> None:
    for item in items(expr):
        name = str(item.get("$call", "")) if isinstance(item, dict) else ""
        args = item.get("args") or [] if isinstance(item, dict) else []
        values = [a for a in args if isinstance(a, (str, int, float)) and not isinstance(a, bool)]
        if re.search(r"\.OneOf(CaseInsensitive)?$", name) and values:
            target.choices = values
            target.nocase = name.endswith("CaseInsensitive")
        elif re.search(r"\.(ValueStringsAre|ValueInt64sAre)$", name):
            inner = Field("", "str", "")
            read_validators(inner, {"items": args})
            if inner.choices:
                target.choices, target.nocase = inner.choices, inner.nocase
        elif re.search(r"\.(LengthBetween|Between)$", name) and len(values) == 2:
            target.limits = {"min": values[0], "max": values[1], "length": "Length" in name}
        elif re.search(r"\.(AtLeast|LengthAtLeast|SizeAtLeast)$", name) and values:
            target.limits["min"] = values[0]
            target.limits["length"] = "AtLeast" != name.rsplit(".", 1)[-1]
        elif re.search(r"\.(AtMost|LengthAtMost|SizeAtMost)$", name) and values:
            target.limits["max"] = values[0]
            target.limits["length"] = "AtMost" != name.rsplit(".", 1)[-1]


def read_default(expr):
    if isinstance(expr, dict) and re.search(r"default\.Static(Bool|String|Int64|Float64)$", str(expr.get("$call"))):
        value = expr["args"][0]
        return value if not isinstance(value, dict) else None
    return None


def build(schema: dict, struct: str, structs: dict) -> dict[str, Field]:
    """Build the field tree for a schema and the Go struct it is stored in."""
    tags = {}
    for go in structs.get(struct, []):
        values = tag_values(go.get("tag", ""))
        if "tfsdk" in values:
            tags[values["tfsdk"][0]] = (go, values)
    out = {}
    for name, attr in attributes(schema).items():
        kind = attr["$type"].split(".")[-1]
        spec = attr.get("fields") or {}
        go, values = tags.get(name, ({"type": ""}, {}))
        where = next((w for w in ("path", "query", "json") if w in values), "none")
        wire, *flags = values.get(where, [name])
        made = Field(
            name=name,
            type=TYPES[kind],
            wire=wire or name,
            where="body" if where == "json" else where,
            description=text(spec.get("Description") or spec.get("MarkdownDescription")),
            required=spec.get("Required") is True,
            optional=spec.get("Optional") is True,
            computed=spec.get("Computed") is True,
            secret=spec.get("Sensitive") is True or spec.get("WriteOnly") is True,
            hidden="no_refresh" in flags or spec.get("WriteOnly") is True,
            unordered=kind.startswith("Set"),
            is_map=kind.startswith("Map"),
            deprecated=text(spec.get("DeprecationMessage")),
            default=read_default(spec.get("Default")),
        )
        read_validators(made, spec.get("Validators"))
        made.duration = made.type == "str" and bool(DURATION_NAME.search(name))
        modifiers = [str(m.get("$call")) for m in items(spec.get("PlanModifiers")) if isinstance(m, dict)]
        made.immutable = any("RequiresReplace" in m for m in modifiers)
        if kind in ("ListAttribute", "SetAttribute"):
            made.elements = element_type(spec.get("ElementType"))
        nested = attr if kind == "SingleNestedAttribute" else spec.get("NestedObject")
        if isinstance(nested, dict) and attributes(nested):
            made.elements = "dict" if made.type == "list" else None
            made.fields = build(nested, struct_name(go["type"]), structs)
        out[name] = made
    return out


def text(value) -> str:
    return value.strip() if isinstance(value, str) else ""


def resource_fields(service: dict) -> dict[str, Field]:
    """Return the field tree of a whole resource."""
    schema = expand(service["schema"], service.get("helpers") or {})
    return build(schema, model_struct(service), service["structs"])


def model_struct(service: dict) -> str:
    """Name the root model struct of a resource."""
    for name in service["funcs"]:
        if name.endswith("Resource.Create"):
            return name.split(".")[0].removesuffix("Resource") + "Model"
    raise ValueError("no Create method")


def scopes(service: dict) -> list[str]:
    """Return the token permissions the provider lists for a resource."""
    fields = service["schema"].get("fields") or {}
    found = fields.get("MarkdownDescription")
    while isinstance(found, dict):
        if "Scopes" in (found.get("fields") or {}):
            return [s for s in items(found["fields"]["Scopes"]) if isinstance(s, str)]
        found = found.get("on") or found.get("of")
    return []
