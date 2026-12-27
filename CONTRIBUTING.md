# Contributing

Issues and pull requests are welcome. This page says how the project is put together and how to check a change.

Contributors follow the [Ansible Community Code of Conduct](https://docs.ansible.com/ansible/devel/community/code_of_conduct.html).

## Set up

You need Python 3.13 or later, `make` and Podman or Docker. Go is only needed to regenerate from a new Terraform provider version.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r tools/requirements.txt
make deps
make help
```

## Where things are

| Path | What it is | Written by |
| --- | --- | --- |
| `collections/ansible_collections/talorh/cloudflare/plugins/modules` | The modules | The generator, except `api.py` and `resource_info.py` |
| `.../plugins/module_utils` | The API client, the engine every module shares and handlers for resources that need more | Hand |
| `.../roles` | One role for each area | The generator, except `cloudflared` and `export` |
| `tools/generator/catalog` | What the generator can't work out: wording, examples, how to find an object | Hand |
| `tools/generator/cfgen` | The generator | Hand |
| `examples/*.yml`, `docs/coverage.md` | Example vars and the coverage page | The generator |
| `tests/unit`, `tests/fake_cloudflare`, `tests/molecule` in the collection | Unit tests, a stand-in for the Cloudflare API and the playbooks every role's Molecule scenario shares | Hand |
| `tests/project` | Runs `site.yml` and `export.yml` the way a user would | Hand |
| `tests/live` | Tests against a real account | Hand |

A generated file says so near the top. Change the generator or the catalogue, then run `make generate`. [tools/generator/README.md](tools/generator/README.md) explains the catalogue.

## Check a change

| Command | What it checks | Needs |
| --- | --- | --- |
| `make lint` | yamllint, and ansible-lint with the production profile | `make deps` once, which installs `ansible.windows` into `.cache/` |
| `make units` | The client, the engine, every handler and every module's definition | Nothing |
| `make roles` | Each role applies its examples to the stand-in API, runs again without changes, exports and removes everything | Nothing |
| `make project` | The starter project and the multi-account example, end to end, and that no secret reaches the screen | Nothing |
| `make cloudflared` | The `cloudflared` role on every supported Linux distribution | Podman |
| `make sanity` | `ansible-test sanity` | Podman or Docker |
| `make test` | The first four | Nothing |

CI runs all of them except `make cloudflared`, with sanity on ansible-core 2.16, 2.18, 2.20 and 2.22. Run `make cloudflared` yourself when you change that role. Its Windows scenario needs a Windows host and isn't run anywhere yet.

## Rules

- Standard library only in `plugins/`. The collection must run in a stock execution environment.
- `ansible-test sanity` passes with no ignore files.
- Write the test first. A bug fix comes with a test that fails without it.
- A module never changes an object it didn't match. `test_definitions.py` checks every definition for this.
- No copyright or author headers in files. Modules and lookup plugins start with the one GPL line that `ansible-test` checks for.
- Examples use `example.com`, documentation address ranges and no industry or real company.
- Docs are short and plain: answer first, tables for comparisons, Australian spelling.

## Changelog

Add a fragment to `collections/ansible_collections/talorh/cloudflare/changelogs/fragments/` for anything a user would notice:

```yaml
bugfixes:
  - dns_record - a record with a trailing dot is now found (https://github.com/talorh/ansible-cloudflare/issues/1).
```

A release runs `antsibull-changelog release` in the collection folder, which builds `CHANGELOG.rst` from the fragments. Install it with `python3 -m pip install antsibull-changelog`.

## Live tests

`tests/live` creates, changes and deletes real objects. Run it only against an account and zone you can afford to break. [tests/live/README.md](tests/live/README.md) has the rules.

## Add a product that has no module

1. Check [docs/coverage.md](docs/coverage.md#not-covered-yet). If the Terraform provider has the resource in a newer version, raise `PROVIDER_VERSION` in the `Makefile`, delete `.cache/provider` and `.cache/sdk`, and run `make inputs facts generate`.
2. The generator lists each new resource as "not in the catalogue". Add an entry for it to the right file in `tools/generator/catalog`.
3. Add an example to the entry, then a live case if your account has the product.
