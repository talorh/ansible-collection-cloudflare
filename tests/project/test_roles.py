"""Apply every role's examples to the stand-in API, then check what the output shows and what can be read back.

The stand-in sends back everything it is given, which is the worst case for a secret.

python -m pytest tests/project/test_roles.py
"""

from __future__ import annotations

import hashlib
import os
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[2]
COLLECTION = ROOT / "collections/ansible_collections/talorh/cloudflare"
SHARED = COLLECTION / "tests/molecule"
SECRETS = {str(s) for s in yaml.safe_load((SHARED / "secrets.yml").read_text(encoding="utf-8")).values()}
KINDS = yaml.safe_load((COLLECTION / "roles/export/vars/main.yml").read_text(encoding="utf-8"))["__export_resources"]
ROLES = sorted({kind["role"] for kind in KINDS})
ACCOUNT, ZONE = "a" * 32, "b" * 32
# What an example makes and the stand-in can't show again, with the reason.
NOT_READ_BACK = {
    "workers_script_subdomain": "its example turns the address off, which is the same as never having had one",
    "web_analytics_rule": "its example names the site by an ID, and the stand-in gives the site another one",
}

sys.path.insert(0, str(ROOT / "collections"))


@dataclass
class Applied:
    """A role whose examples have been applied, and everything Ansible printed about it."""

    role: str
    output: str
    api: str


def play(name: str, scenario: Path, work: Path, *args: str) -> str:
    env = {k: v for k, v in os.environ.items() if not k.startswith(("ANSIBLE_", "CLOUDFLARE_"))}
    env |= {
        "MOLECULE_SCENARIO_DIRECTORY": str(scenario),
        "MOLECULE_EPHEMERAL_DIRECTORY": str(work),
        "ANSIBLE_COLLECTIONS_PATH": str(ROOT / "collections"),
        "ANSIBLE_NOCOLOR": "1",
    }
    playbook = Path(sys.executable).with_name("ansible-playbook")
    # Run the modules with this Python. The system's own can be too new for the oldest ansible-core.
    python = f"ansible_python_interpreter={sys.executable}"
    command = [playbook, "-i", "localhost,", "-c", "local", "-e", python, SHARED / name, *args]
    done = subprocess.run(command, env=env, capture_output=True, text=True, check=False)
    assert done.returncode == 0, done.stdout[-3000:] + done.stderr[-1000:]
    return done.stdout + done.stderr


@pytest.fixture(
    name="applied", scope="module", params=[pytest.param(r, marks=pytest.mark.xdist_group(r)) for r in ROLES]
)
def fixture_applied(request, tmp_path_factory):
    scenario = COLLECTION / "roles" / request.param / "molecule/default"
    work = tmp_path_factory.mktemp(request.param)
    port = 20000 + int(hashlib.sha1(str(scenario).encode(), usedforsecurity=False).hexdigest()[:3], 16)
    play("create.yml", scenario, work)
    try:
        output = play("converge.yml", scenario, work, "-vvv", "--diff", "--check")
        output += play("converge.yml", scenario, work, "-vvv", "--diff")
        output += play("converge.yml", scenario, work, "-vvv", "--diff")
        yield Applied(request.param, output, f"http://127.0.0.1:{port}/client/v4")
    finally:
        play("destroy.yml", scenario, work)


def test_no_secret_is_shown(applied):
    leaked = sorted(secret for secret in SECRETS if secret in applied.output)
    assert not leaked, f"{applied.role} showed {leaked}"
    assert "PRIVATE KEY-----" not in applied.output, f"{applied.role} showed a private key"


def test_everything_the_role_made_can_be_read_back(applied):
    """An export that quietly leaves something out looks the same as an account that doesn't have it."""
    from ansible_collections.talorh.cloudflare.plugins.module_utils.client import CloudflareClient
    from ansible_collections.talorh.cloudflare.plugins.modules.resource_info import read_kinds

    examples = yaml.safe_load((ROOT / "examples" / f"{applied.role}.yml").read_text(encoding="utf-8"))
    kinds = [k for k in KINDS if k["role"] == applied.role and examples.get(k["variable"])]
    client = CloudflareClient(api_token="test", base_url=applied.api)
    seen = {}
    for scope in ({"account_id": ACCOUNT}, {"account_id": ACCOUNT, "zone_id": ZONE}):
        wanted = [
            k["resource"] for k in kinds if ("zone_id" in scope) == ("zone_id" in k["scopes"]) or len(k["scopes"]) > 1
        ]
        given = {"account_id": None, "zone_id": None, "id": None, "inside": None, "match": None, "details": False}
        params = {**given, "as_options": True, "include_secrets": False, **scope, "kinds": wanted}
        for found in read_kinds(params, client)[0]["kinds"]:
            seen[found["resource"]] = seen.get(found["resource"]) or found.get("resources_options") or found.get("msg")
    silent = {name: found for name, found in seen.items() if not isinstance(found, list) and name not in NOT_READ_BACK}
    assert not silent, f"{applied.role} made these, and they can't be read back: {silent}"
