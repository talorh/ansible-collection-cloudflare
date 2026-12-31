"""The notes that CI writes for a GitHub release."""

import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent.parent
spec = importlib.util.spec_from_file_location("release_notes", ROOT / "tools/release_notes.py")
release_notes = importlib.util.module_from_spec(spec)
spec.loader.exec_module(release_notes)

GALAXY = {"namespace": "talorh", "name": "cloudflare"}
CHANGELOG = {
    "releases": {
        "1.2.0": {
            "changes": {
                "release_summary": "Adds a module\nand fixes a bug.\n",
                "minor_changes": ["new_thing - manages new things."],
                "bugfixes": ["dns_record - ``ttl`` of 1 is now kept."],
            }
        }
    }
}


def test_the_notes_have_the_summary_the_changes_and_how_to_install():
    text = release_notes.notes("1.2.0", CHANGELOG, GALAXY)

    assert text.startswith("Adds a module and fixes a bug.\n")
    assert "## Minor changes\n\n- new_thing - manages new things.\n" in text
    assert "## Bug fixes\n\n- dns_record - `ttl` of 1 is now kept.\n" in text
    assert "## Major changes" not in text
    assert "ansible-galaxy collection install talorh.cloudflare:1.2.0" in text
    assert "/releases/download/v1.2.0/talorh-cloudflare-1.2.0.tar.gz" in text
    assert "/blob/v1.2.0/collections/ansible_collections/talorh/cloudflare/CHANGELOG.rst" in text


def test_a_version_without_a_changelog_entry_is_refused():
    with pytest.raises(SystemExit, match="has no release 9.9.9"):
        release_notes.notes("9.9.9", CHANGELOG, GALAXY)


def test_the_real_changelog_has_notes_for_the_version_in_galaxy_yml():
    import yaml

    galaxy = yaml.safe_load((release_notes.COLLECTION / "galaxy.yml").read_text())
    changelog = yaml.safe_load((release_notes.COLLECTION / "changelogs/changelog.yaml").read_text())

    assert release_notes.notes(galaxy["version"], changelog, galaxy).strip()
