"""Run the project's own playbooks against a stand-in for the Cloudflare API, the way someone who clones it would.

python -m pytest tests/project
"""

from __future__ import annotations

import json
import os
import re
import shutil
import socket
import subprocess
import sys
import time
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SERVER = ROOT / "collections/ansible_collections/talorh/cloudflare/tests/fake_cloudflare/server.py"
ACCOUNTS = {
    "1" * 32: ("My Account", []),
    "2" * 32: ("Example Company Apps", ["example.com", "example.net"]),
    "3" * 32: ("Example Company Workforce", ["example.org"]),
    "4" * 32: ("Example Company Apps Staging", ["staging.example"]),
}
ZONE_IDS = {"example.com": {"id": "b" * 32}}  # the stand-in already has this zone, in another account
EXTRA_VARS = ["-e", "vault_logpush_destination=https://logs.example.com/ingest"]


def free_port() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


class Project:
    """A copy of the project, with an empty Cloudflare of its own."""

    def __init__(self, folder: Path, port: int):
        self.folder = folder
        self.api = f"http://127.0.0.1:{port}/client/v4"

    def run(self, playbook: str, *args: str, ok: bool = True) -> str:
        env = {k: v for k, v in os.environ.items() if not k.startswith(("ANSIBLE_", "CLOUDFLARE_"))}
        env |= {"CLOUDFLARE_API_TOKEN": "test", "CLOUDFLARE_BASE_URL": self.api, "ANSIBLE_NOCOLOR": "1"}
        env |= {f"CLOUDFLARE_API_TOKEN_{name}": "test" for name in ("APPS", "WORKFORCE", "APPS_STAGING")}
        command = [Path(sys.executable).with_name("ansible-playbook"), playbook, "--limit", "cloudflare", *args]
        done = subprocess.run(command, cwd=self.folder, env=env, capture_output=True, text=True, check=False)
        assert (done.returncode == 0) is ok, done.stdout[-6000:] + done.stderr[-2000:]
        return done.stdout

    def changed(self, playbook: str, *args: str) -> dict[str, int]:
        """Return how many changes each host reports."""
        recap = self.run(playbook, *args).rpartition("PLAY RECAP")[2]
        return {host: int(count) for host, count in re.findall(r"^(\S+)\s*:.*?changed=(\d+)", recap, re.M)}


@pytest.fixture(name="project")
def fixture_project(tmp_path):
    folder = tmp_path / "project"
    folder.mkdir()
    for name in ("ansible.cfg", "site.yml", "export.yml"):
        shutil.copy(ROOT / name, folder)
    for name in ("inventory", "group_vars", "host_vars", "examples"):
        shutil.copytree(ROOT / name, folder / name)
    (folder / "collections").symlink_to(ROOT / "collections")
    seeds = [{"list": "/accounts", "body": {"id": i, "name": name}} for i, (name, _zones) in ACCOUNTS.items()]
    for account, (_name, zones) in ACCOUNTS.items():
        seeds += [
            {"list": "/zones", "body": {"name": z, "account": {"id": account}} | ZONE_IDS.get(z, {})} for z in zones
        ]
    (tmp_path / "seeds.json").write_text(json.dumps(seeds), encoding="utf-8")
    port = free_port()
    with subprocess.Popen(
        [sys.executable, SERVER, str(port), tmp_path / "seeds.json"], stderr=subprocess.DEVNULL
    ) as server:
        for _attempt in range(50):
            with socket.socket() as sock:
                if sock.connect_ex(("127.0.0.1", port)) == 0:
                    break
            time.sleep(0.1)
        yield Project(folder, port)
        server.terminate()


def test_the_starter_project_applies_and_settles(project):
    assert project.changed("site.yml", "--check")["example.com"] > 0
    assert project.changed("site.yml")["example.com"] > 0
    assert set(project.changed("site.yml").values()) == {0}
    assert set(project.changed("site.yml", "--check").values()) == {0}


def test_an_export_describes_what_is_there(project):
    project.changed("site.yml")
    vars_file = project.folder / "host_vars/example.com/dns.yml"
    vars_file.unlink()
    project.run("export.yml", "--limit", "example.com")
    assert "www.example.com" in vars_file.read_text(encoding="utf-8")
    settings = (project.folder / "host_vars/example.com/zone.yml").read_text(encoding="utf-8")
    assert 'http2: "on"' in settings and "ciphers" not in settings  # a setting without a value stopped the export once
    assert set(project.changed("site.yml").values()) == {0}


@pytest.mark.parametrize("environment", ["production", "staging"])
def test_the_multi_account_example_applies_and_settles(project, environment):
    for name in ("inventory", "group_vars", "host_vars"):
        shutil.rmtree(project.folder / name)
        shutil.copytree(ROOT / "examples/multi-account" / name, project.folder / name)
    args = ["-i", f"inventory/{environment}.yml", *EXTRA_VARS]
    first = project.changed("site.yml", *args)
    assert all(first.values()), first
    assert set(project.changed("site.yml", *args).values()) == {0}
    assert set(project.changed("site.yml", "--check", *args).values()) == {0}


def test_the_multi_account_example_can_be_checked_before_anything_exists(project):
    # A DNS record there looks up the ID of a tunnel that the same run creates.
    for name in ("inventory", "group_vars", "host_vars"):
        shutil.rmtree(project.folder / name)
        shutil.copytree(ROOT / "examples/multi-account" / name, project.folder / name)
    first = project.changed("site.yml", "--check", "-i", "inventory/production.yml", *EXTRA_VARS)
    assert all(first.values()), first


def test_a_tag_applies_one_part_and_leaves_the_rest(project):
    assert project.changed("site.yml", "--tags", "zone_settings")["example.com"] > 0
    assert project.changed("site.yml", "--check", "--tags", "zone")["example.com"] == 0
    assert project.changed("site.yml", "--check", "--tags", "dns_records")["example.com"] > 0
    assert project.changed("site.yml", "--skip-tags", "zone")["example.com"] > 0
    assert set(project.changed("site.yml", "--check").values()) == {0}


def test_a_zone_that_fails_does_not_stop_the_others(project):
    (project.folder / "inventory/hosts.yml").write_text(
        (project.folder / "inventory/hosts.yml")
        .read_text(encoding="utf-8")
        .replace("        example.com:\n", "        example.com:\n        missing.example:\n"),
        encoding="utf-8",
    )
    folder = project.folder / "host_vars/missing.example"
    shutil.copytree(project.folder / "host_vars/example.com", folder)
    recap = project.run("site.yml", ok=False).rpartition("PLAY RECAP")[2]
    assert re.search(r"^missing.example\s*:.*failed=1", recap, re.M), recap
    assert re.search(r"^example.com\s*:.*changed=[1-9].*failed=0", recap, re.M), recap


def write_dns(project, records: str) -> None:
    (project.folder / "host_vars/example.com/dns.yml").write_text(f"---\ndns_records:\n{records}", encoding="utf-8")


def test_removing_a_record_and_adding_one_in_its_place(project):
    write_dns(project, "  - {name: shop, type: CNAME, content: www.example.com}\n")
    assert project.changed("site.yml", "--tags", "dns")["example.com"] == 1
    write_dns(
        project,
        "  - {name: shop, type: CNAME, content: www.example.com, state: absent}\n"
        "  - {name: shop, type: A, content: 192.0.2.7}\n",
    )
    assert project.changed("site.yml", "--tags", "dns")["example.com"] == 1
    assert project.changed("site.yml", "--tags", "dns")["example.com"] == 0


def test_a_record_can_name_its_own_zone(project):
    write_dns(project, "  - {name: www, type: A, content: 192.0.2.7, zone_id: example.net}\n")
    shown = project.run("site.yml", "--tags", "dns", "--diff")
    assert "www.example.net" in shown and "www.example.com" not in shown


def test_a_mistyped_option_is_refused_before_anything_changes(project):
    write_dns(project, "  - {name: www, type: A, content: 192.0.2.7, proxed: true}\n")
    shown = project.run("site.yml", "--tags", "dns", ok=False)
    assert "proxed" in shown and "Manage DNS records" not in shown


def test_the_tag_of_one_role_leaves_the_tunnel_servers_alone(project):
    args = ["--list-tasks", "--limit", "all"]
    assert "Gather the facts the role relies on" in project.run("site.yml", *args, "--tags", "cloudflared")
    assert "Gather the facts the role relies on" not in project.run("site.yml", *args, "--tags", "dns")


def test_a_mistyped_inventory_stops_the_run(project):
    project.run("site.yml", "-i", "inventory/prodution.yml", ok=False)
