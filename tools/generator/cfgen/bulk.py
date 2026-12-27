"""Write dns_records, which applies a whole list of DNS records in a few requests.

Its records take the same options as dns_record, so the two are written from the same definition.
"""

from __future__ import annotations

import pprint
import re

from .render import AUTHOR, FIRST_VERSION, LICENCE, NAMESPACE, NOTICE, Module, dump, spec_text, tasks

NAME = "dns_records"
SOURCE = "dns_record"
TEMPLATE = '''
from __future__ import annotations

DOCUMENTATION = r"""
{documentation}"""

EXAMPLES = r"""
{examples}"""

RETURN = r"""
{returns}"""

from ansible_collections.{namespace}.plugins.module_utils.dns import run_records
from ansible_collections.{namespace}.plugins.module_utils.resource import scope_argument_spec

DEFINITION = {definition}

ARGUMENT_SPEC = {argument_spec}


def main():
    run_records(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
'''

EXAMPLES = [
    {
        "name": "Apply every record of a zone in one go",
        f"{NAMESPACE}.{NAME}": {
            "zone_id": "example.com",
            "records": [
                {"name": "www", "type": "A", "content": "192.0.2.10", "proxied": True},
                {"name": "api", "type": "A", "content": "192.0.2.20", "proxied": True},
                {"name": "@", "type": "MX", "content": "mail.example.com", "priority": 10},
                {"name": "@", "type": "TXT", "content": "v=spf1 include:_spf.example.com -all"},
            ],
        },
    },
    {
        "name": "Replace one record and remove another in the same request",
        f"{NAMESPACE}.{NAME}": {
            "zone_id": "example.com",
            "records": [
                {"name": "www", "type": "A", "content": "192.0.2.30", "match_on": ["name", "type"]},
                {"name": "old", "type": "CNAME", "content": "www.example.com", "state": "absent"},
            ],
        },
    },
    {
        "name": "Change records in two zones",
        f"{NAMESPACE}.{NAME}": {
            "records": [
                {"zone_id": "example.com", "name": "www", "type": "A", "content": "192.0.2.10"},
                {"zone_id": "example.net", "name": "www", "type": "CNAME", "content": "www.example.com"},
            ],
        },
    },
    {
        "name": "Load the records from a file",
        f"{NAMESPACE}.{NAME}": {
            "zone_id": "example.com",
            "records": "{{ lookup('ansible.builtin.file', 'records.yml') | from_yaml }}",
        },
        "register": "dns",
    },
]


def _nest(docs: dict, names: set[str]) -> dict:
    """Point O(name) at the option inside records."""

    def move(match):
        name = match.group(1).split("=")[0].split(".")[0]
        return f"O(records[].{match.group(1)})" if name in names else match.group(0)

    out = {}
    for name, doc in docs.items():
        doc = dict(doc)
        doc["description"] = [re.sub(r"O\(([^)]+)\)", move, line) for line in doc["description"]]
        if doc.get("suboptions"):
            doc["suboptions"] = _nest(doc["suboptions"], set())
        out[name] = doc
    return out


def text(one: Module) -> str:
    """Return the module's source."""
    spec = {n: r for n, r in one.argument_spec().items() if n != "zone_id"}
    docs = {n: d for n, d in one.option_docs().items() if n != "zone_id"}
    own_zone = {
        "zone_id": {"description": ["The ID or name of the record's zone, when it isn't O(zone_id)."], "type": "str"}
    }
    scope = {
        "description": [
            "The ID or name of the zone, for every record that doesn't name its own.",
            "If you leave it out, the module uses the E(CLOUDFLARE_ZONE_ID) environment variable.",
        ],
        "type": "str",
    }
    documentation = {
        "module": NAME,
        "short_description": "Manage many Cloudflare DNS records at once",
        "version_added": FIRST_VERSION,
        "author": AUTHOR,
        "description": [
            "Creates, updates and deletes a list of DNS records, in one zone or several.",
            f"It reads each zone's records once and sends every change together, so a thousand records take a "
            f"handful of requests. M({NAMESPACE}.{SOURCE}) takes two or three requests for each record.",
            "Records that aren't in the list are left alone. To delete one, list it with O(records[].state=absent).",
            "Cloudflare applies up to 200 changes to a zone at a time, and either all of them or none. Deletions go "
            "first, then updates, then new records. So an A record can take the place of a CNAME in one run.",
        ],
        "extends_documentation_fragment": [f"{NAMESPACE}.auth", f"{NAMESPACE}.attributes"],
        "options": {
            "zone_id": scope,
            "records": {
                "description": [
                    f"The records. Each one takes the options of M({NAMESPACE}.{SOURCE}), and is found in the same way."
                ],
                "type": "list",
                "elements": "dict",
                "required": True,
                "suboptions": {**own_zone, **_nest(docs, set(docs))},
            },
        },
        "notes": [
            *one.notes(),
            "The same record twice in O(records) is an error, because Cloudflare would refuse the second one.",
        ],
        "seealso": [{"module": f"{NAMESPACE}.{SOURCE}"}, *one.seealso()],
    }
    contains = one.returns()["resource"]["contains"]
    returns = {
        "records": {
            "description": "What happened to each record, in the order of O(records).",
            "returned": "success",
            "type": "list",
            "elements": "dict",
            "contains": {
                "change": {
                    "description": "What the module did to the record.",
                    "returned": "always",
                    "type": "str",
                    "choices": ["none", "created", "updated", "recreated", "deleted"],
                    "sample": "created",
                },
                "id": {
                    "description": "The record's ID. Empty in check mode for a record that doesn't exist yet.",
                    "returned": "when the record exists or was deleted",
                    "type": "str",
                    "sample": "023e105f4ecef8ad9ca31a8372d0c353",
                },
                "resource": {
                    "description": "The record as Cloudflare returns it. Empty for a record that is gone.",
                    "returned": "always",
                    "type": "dict",
                    "contains": contains,
                },
            },
        },
        "created": {"description": "How many records were created.", "returned": "success", "type": "int", "sample": 3},
        "updated": {"description": "How many records were updated.", "returned": "success", "type": "int", "sample": 1},
        "deleted": {"description": "How many records were deleted.", "returned": "success", "type": "int", "sample": 0},
    }
    argument_spec = {
        "zone_id": {"_env": True, "_optional": True},
        "records": {
            "type": "list",
            "elements": "dict",
            "required": True,
            "options": {"zone_id": {"type": "str"}, **spec},
        },
    }
    return (
        "#!/usr/bin/python\n"
        + LICENCE
        + NOTICE
        + TEMPLATE.format(
            documentation=dump(documentation),
            examples=tasks(EXAMPLES),
            returns=dump(returns),
            namespace=NAMESPACE,
            definition=pprint.pformat(one.definition(), width=110, sort_dicts=False),
            argument_spec=spec_text(argument_spec),
        )
    )
