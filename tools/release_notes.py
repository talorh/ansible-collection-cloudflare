#!/usr/bin/env python3
"""Print the notes for a GitHub release, from the collection's changelog.

    tools/release_notes.py 1.2.0 > notes.md

CI calls this when it publishes a new version. The text comes from changelogs/changelog.yaml,
which `antsibull-changelog release` writes.
"""

import sys
from pathlib import Path

import yaml

COLLECTION = Path(__file__).resolve().parent.parent / "collections/ansible_collections/talorh/cloudflare"
REPOSITORY = "https://github.com/talorh/ansible-collection-cloudflare"
SECTIONS = {
    "major_changes": "Major changes",
    "minor_changes": "Minor changes",
    "breaking_changes": "Breaking changes",
    "deprecated_features": "Deprecated",
    "removed_features": "Removed",
    "security_fixes": "Security fixes",
    "bugfixes": "Bug fixes",
    "known_issues": "Known issues",
}


def notes(version: str, changelog: dict, galaxy: dict) -> str:
    """Return the release notes for one version as Markdown."""
    releases = changelog.get("releases") or {}
    if version not in releases:
        raise SystemExit(
            f"changelogs/changelog.yaml has no release {version}. Run `antsibull-changelog release` first."
        )
    changes = releases[version].get("changes") or {}
    name = f"{galaxy['namespace']}.{galaxy['name']}"
    archive = f"{galaxy['namespace']}-{galaxy['name']}-{version}.tar.gz"
    folder = COLLECTION.relative_to(COLLECTION.parents[3])

    lines = [" ".join(str(changes.get("release_summary", "")).split()), ""]
    for key, title in SECTIONS.items():
        if changes.get(key):
            # The changelog is reStructuredText, where code has two backticks. Markdown uses one.
            lines += [
                f"## {title}",
                "",
                *(f"- {entry.replace('``', '`')}" for entry in changes[key]),
                "",
            ]
    lines += [
        f"The [changelog]({REPOSITORY}/blob/v{version}/{folder}/CHANGELOG.rst) has everything in this release.",
        "",
        "## Install",
        "",
        "```bash",
        f"ansible-galaxy collection install {name}:{version}",
        "```",
        "",
        "Or from the archive attached to this release:",
        "",
        "```bash",
        f"ansible-galaxy collection install {REPOSITORY}/releases/download/v{version}/{archive}",
        "```",
    ]
    return "\n".join(lines).lstrip("\n") + "\n"


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    changelog = yaml.safe_load((COLLECTION / "changelogs/changelog.yaml").read_text())
    galaxy = yaml.safe_load((COLLECTION / "galaxy.yml").read_text())
    sys.stdout.write(notes(sys.argv[1], changelog, galaxy))


if __name__ == "__main__":
    main()
