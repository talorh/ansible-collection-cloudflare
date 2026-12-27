"""Check that no secret reaches the screen, even with -vvv and --diff.

Each role applies its examples to the stand-in API, which sends back everything it is given: the worst case.

python -m pytest tests/project/test_secrets.py
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[2]
COLLECTION = ROOT / "collections/ansible_collections/talorh/cloudflare"
SHARED = COLLECTION / "tests/molecule"
ROLES = sorted(p.parent.parent.parent.name for p in COLLECTION.glob("roles/*/molecule/default/seeds.json"))
SECRETS = set(yaml.safe_load((SHARED / "secrets.yml").read_text(encoding="utf-8")).values())


def play(name: str, scenario: Path, work: Path, *args: str) -> str:
    env = {k: v for k, v in os.environ.items() if not k.startswith(("ANSIBLE_", "CLOUDFLARE_"))}
    env |= {
        "MOLECULE_SCENARIO_DIRECTORY": str(scenario),
        "MOLECULE_EPHEMERAL_DIRECTORY": str(work),
        "ANSIBLE_COLLECTIONS_PATH": str(ROOT / "collections"),
        "ANSIBLE_NOCOLOR": "1",
    }
    command = [
        Path(sys.executable).with_name("ansible-playbook"),
        "-i",
        "localhost,",
        "-c",
        "local",
        SHARED / name,
        *args,
    ]
    done = subprocess.run(command, env=env, capture_output=True, text=True, check=False)
    assert done.returncode == 0, done.stdout[-3000:] + done.stderr[-1000:]
    return done.stdout + done.stderr


@pytest.mark.parametrize("role", ROLES)
def test_no_secret_is_shown(role, tmp_path):
    scenario = COLLECTION / "roles" / role / "molecule/default"
    play("create.yml", scenario, tmp_path)
    try:
        shown = play("converge.yml", scenario, tmp_path, "-vvv", "--diff", "--check")
        shown += play("converge.yml", scenario, tmp_path, "-vvv", "--diff")
        shown += play("converge.yml", scenario, tmp_path, "-vvv", "--diff")
    finally:
        play("destroy.yml", scenario, tmp_path)
    leaked = sorted(secret for secret in SECRETS if str(secret) in shown)
    assert not leaked, f"{role} showed {leaked}"
    assert "PRIVATE KEY-----" not in shown, f"{role} showed a private key"
