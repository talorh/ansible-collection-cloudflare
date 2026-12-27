"""Convert between module options and API fields, and compare the two.

A field tree describes a resource's options. Each entry is a dict with these optional keys:

wire       the API's name, when it differs from the option's
fields     nested fields, for a dict or a list of dicts
map        true when the value is a dict whose keys the user chooses
unordered  true when the order of a list means nothing
secret     true when the API may hide or leave out the value
hidden     true when the API may leave out the value
nocase     true when case means nothing
needed     true for a secret that Cloudflare has to be given, on top of what it already knows
lower      true when the option is in lower case but the API may answer in upper case
duration   true for a length of time, because Cloudflare may return 5m as 5m0s
txt        true for DNS record content, which Cloudflare may return in quotes
pick       key to compare when the API returns objects where the option takes their IDs
quiet      true when the value must only be sent if it changed
by         key that identifies each item of a list whose other items are left alone
replace    true for a dict that is replaced as a whole, the way lists are
kept       true when Cloudflare fills in a value the user leaves out. Only used inside lists
default    value to use when the user leaves the option out. Only used inside lists
accepts    values that also satisfy a desired one, as {desired: [current, ...]}
"""

from __future__ import annotations

import ipaddress
import re
from datetime import datetime, timezone

from ansible.module_utils.common.text.converters import to_text

QUOTED = re.compile(r'"((?:[^"\\]|\\.)*)"\s*')
MASK = re.compile(r"^\*{3,}$|^[^*]{0,6}\*{4,}[^*]{0,6}$|^\[?redacted\]?$", re.IGNORECASE)
TIME = re.compile(r"^(\d{4}-\d\d-\d\d)[Tt ](\d\d:\d\d:\d\d)(?:\.\d+)?([Zz]|[+-]\d\d:\d\d)$")
UNITS = {"d": 86400, "h": 3600, "m": 60, "s": 1, "ms": 0.001}
STEP = re.compile(r"(\d+(?:\.\d+)?)(ms|[dhms])")
DURATION = re.compile(r"^(?:\d+(?:\.\d+)?(?:ms|[dhms]))+$")
EMPTY = (None, False, "", [], {})


def to_wire(tree, values, item=False):
    """Build an API body from options, leaving out the ones the user didn't set.

    Items of a list replace what is there, so they also get the defaults of the options left out.
    """
    out = {}
    for name, value in (values or {}).items():
        if value is None or name not in tree:
            continue
        out[tree[name].get("wire", name)] = _value_to_wire(tree[name], value, item)
    if item:
        for name, field in tree.items():
            if field.get("default") is not None:
                out.setdefault(field.get("wire", name), field["default"])
    return out


def _value_to_wire(field, value, item):
    nested = field.get("fields")
    if nested is None:
        return _whole(value)
    if field.get("map") and isinstance(value, dict):
        return dict((k, to_wire(nested, v, True) if isinstance(v, dict) else v) for k, v in value.items())
    if isinstance(value, list):
        return [to_wire(nested, v, True) if isinstance(v, dict) else v for v in value]
    return to_wire(nested, value, item or bool(field.get("replace"))) if isinstance(value, dict) else value


def _whole(value):
    """Send 60.0 as 60, because some endpoints refuse a decimal point where they want an integer."""
    if isinstance(value, float) and value.is_integer():
        return int(value)
    if isinstance(value, list):
        return [_whole(v) for v in value]
    if isinstance(value, dict):
        return dict((k, _whole(v)) for k, v in value.items())
    return value


def from_wire(tree, body):
    """Rename an API object's fields to option names. Fields without an option keep their name."""
    if not isinstance(body, dict):
        return body
    names = dict((field.get("wire", name), name) for name, field in tree.items())
    out = {}
    for wire, value in body.items():
        name = names.get(wire, wire)
        out[name] = _value_from_wire(tree.get(name, {}), value)
    return out


def _picked(field, value):
    """Swap the objects the API returns for the IDs the option takes."""
    key = field.get("pick")
    if key and isinstance(value, dict):
        return value.get(key)
    if key and isinstance(value, list):
        return [v.get(key) if isinstance(v, dict) else v for v in value]
    return value


def _value_from_wire(field, value):
    value = _picked(field, value)
    nested = field.get("fields")
    if nested is None:
        return value.lower() if field.get("lower") and hasattr(value, "lower") else value
    if field.get("map") and isinstance(value, dict):
        return dict((k, from_wire(nested, v)) for k, v in value.items())
    if isinstance(value, list):
        return [from_wire(nested, v) for v in value]
    return from_wire(nested, value)


def writable(tree, body):
    """Keep only the parts of an API object that can be sent back: the options, without masked secrets."""
    out = {}
    for name, field in tree.items():
        wire = field.get("wire", name)
        value = _picked(field, (body or {}).get(wire))
        if value is None or is_masked(field, value):
            continue
        nested = field.get("fields")
        if nested is not None:
            if field.get("map") and isinstance(value, dict):
                value = dict((k, writable(nested, v)) for k, v in value.items())
            elif isinstance(value, list):
                value = [writable(nested, v) if isinstance(v, dict) else v for v in value]
            elif isinstance(value, dict):
                value = writable(nested, value)
        out[wire] = value
    return out


def merge(tree, current, desired):
    """Lay the desired body over the current one. Dicts merge, and everything else is replaced."""
    out = dict(current or {})
    by_wire = dict((field.get("wire", name), field) for name, field in tree.items())
    for wire, value in desired.items():
        field = by_wire.get(wire, {})
        nested = field.get("fields")
        whole = field.get("map") or field.get("replace")
        if nested and not whole and isinstance(value, dict) and isinstance(out.get(wire), dict):
            out[wire] = merge(nested, out[wire], value)
        elif field.get("by") and isinstance(out.get(wire), list):
            out[wire] = _merge_items(field["by"], out[wire], value)
        else:
            out[wire] = value
    return out


def _merge_items(key, current, desired):
    given = dict((item[key], item) for item in desired)
    return [given.pop(item.get(key), item) for item in current] + list(given.values())


def is_masked(field, value):
    return bool(field.get("secret") and isinstance(value, str) and MASK.search(value))


def differences(tree, desired, current, item=False):
    """Return the API names of the fields whose current value isn't what the user asked for.

    An option the user leaves out is left alone, except in an item of a list. Lists are replaced as a whole, so there
    it has to be empty, or be one that Cloudflare fills in.
    """
    by_wire = dict((field.get("wire", name), field) for name, field in tree.items())
    current = current if isinstance(current, dict) else {}
    found = [w for w, value in desired.items() if not same(by_wire.get(w, {}), value, current.get(w), item)]
    if item:
        for wire, field in by_wire.items():
            filled_in = field.get("kept") or field.get("hidden") or field.get("secret")
            if wire not in desired and not filled_in and not is_empty(current.get(wire)):
                found.append(wire)
    return found


def unknown_secrets(tree, desired, current):
    """Return the names of the secrets the API won't show, so nobody can tell whether they are up to date."""
    found = []
    for name, field in tree.items():
        wire = field.get("wire", name)
        if (
            wire in desired
            and not field.get("quiet")
            and _holds_unknown(field, desired[wire], (current or {}).get(wire))
        ):
            found.append(wire)
    return found


def _holds_unknown(field, desired, current):
    if desired is None:
        return False
    if _is_unknown(field, current):
        return True
    nested = field.get("fields")
    if not nested:
        return False
    if isinstance(desired, list):
        # The items are the same ones, or the list would already count as a change.
        current = current if isinstance(current, list) else []
        return any(
            unknown_secrets(nested, want, have)
            for want in desired
            if isinstance(want, dict)
            for have in current
            if isinstance(have, dict) and same({"fields": nested}, want, have, True)
        )
    if not isinstance(desired, dict):
        return False
    current = current if isinstance(current, dict) else {}
    if field.get("map"):
        return any(unknown_secrets(nested, v, current.get(k)) for k, v in desired.items() if isinstance(v, dict))
    return bool(unknown_secrets(nested, desired, current))


def _is_unknown(field, current):
    if field.get("secret"):
        return current in (None, "") or is_masked(field, current)
    return bool(field.get("hidden") and current is None)


def same(field, desired, current, item=False):
    """Say whether the current value already satisfies the desired one. See differences for what item means."""
    if _is_unknown(field, current):
        return True
    current = _picked(field, current)
    if current is None:
        return is_empty(desired)
    nested = field.get("fields")
    if isinstance(desired, dict):
        if not isinstance(current, dict):
            return False
        if field.get("map"):
            return set(desired) == set(current) and all(
                same({"fields": nested} if nested else {}, v, current[k], True) for k, v in desired.items()
            )
        whole = item or bool(field.get("replace"))
        if nested is None:
            extra = any(not is_empty(v) for k, v in current.items() if k not in desired)
            return not (whole and extra) and all(same({}, v, current.get(k), whole) for k, v in desired.items())
        return not differences(nested, desired, current, whole)
    if isinstance(desired, list) and field.get("by") and isinstance(current, list):
        there = dict((item.get(field["by"]), item) for item in current if isinstance(item, dict))
        member = dict((k, v) for k, v in field.items() if k != "by")
        return all(same(member, d, there.get(d.get(field["by"]), {}), True) for d in desired)
    if isinstance(desired, list):
        if not isinstance(current, list) or len(desired) != len(current):
            return False
        member = dict((k, v) for k, v in field.items() if k != "unordered")
        if field.get("unordered"):
            return _same_members(member, desired, current)
        return all(same(member, d, c, True) for d, c in zip(desired, current))
    return _same_scalar(field, desired, current)


def is_empty(value):
    if isinstance(value, dict):
        return all(is_empty(v) for v in value.values())
    return any(value is e or (type(value) is type(e) and value == e) for e in EMPTY)


def _same_members(member, desired, current):
    left = list(current)
    for want in desired:
        for index, have in enumerate(left):
            if same(member, want, have, True):
                del left[index]
                break
        else:
            return False
    return True


def _same_scalar(field, desired, current):
    if isinstance(desired, bool) or isinstance(current, bool):
        return _as_bool(desired) == _as_bool(current)
    if desired == current:
        return True
    left, right = to_text(desired), to_text(current)
    if left == right:
        return True
    if (field.get("nocase") or field.get("lower")) and left.lower() == right.lower():
        return True
    if ("." in left or ":" in left) and as_address(left) is not None and as_address(left) == as_address(right):
        return True
    if field.get("duration") and as_seconds(left) is not None and as_seconds(left) == as_seconds(right):
        return True
    if field.get("txt") and _unquote(left) == _unquote(right):
        return True
    if right in (field.get("accepts") or {}).get(left, []):
        return True
    if left.startswith("-----BEGIN") and left.split() == right.split():
        return True
    if isinstance(desired, (int, float)) or isinstance(current, (int, float)):
        try:
            return float(desired) == float(current)
        except (TypeError, ValueError):
            return False
    start, end = _as_time(left), _as_time(right)
    return start is not None and start == end


def _unquote(text):
    """Join the quoted parts of a TXT record, or return the text unchanged. Inside quotes, a \\" is a quote."""
    if QUOTED.sub("", text) != "":
        return text
    return re.sub(r"\\(.)", r"\1", "".join(QUOTED.findall(text)))


def as_address(text):
    """Return an address with its prefix, or None, so 2001:db8::1 equals 2001:0db8::0001 and 192.0.2.1 equals
    192.0.2.1/32. The host part counts, because 192.0.2.1/30 and 192.0.2.2/30 are different ends of a tunnel."""
    try:
        return ipaddress.ip_interface(text)
    except ValueError:
        return None


def as_seconds(text):
    """Return a length of time such as 1h30m in seconds, or None."""
    if not DURATION.match(text):
        return None
    return sum(float(number) * UNITS[unit] for number, unit in STEP.findall(text))


def _as_bool(value):
    text = to_text(value).lower()
    return {"true": True, "false": False}.get(text, text)


def _as_time(text):
    match = TIME.match(text)
    if not match:
        return None
    day, clock, zone = match.groups()
    zone = "+0000" if zone in "Zz" else zone.replace(":", "")
    try:
        return datetime.strptime("%sT%s%s" % (day, clock, zone), "%Y-%m-%dT%H:%M:%S%z").astimezone(timezone.utc)
    except ValueError:  # it looks like a time and isn't one, such as 30 February
        return None
