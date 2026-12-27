# Instructions for AI agents

This repository manages Cloudflare with Ansible. Most agents are here to write playbooks and vars for someone's Cloudflare account. Read "Writing Ansible for Cloudflare". If you are changing the collection itself, also read "Changing the collection".

## Hard rules

1. **Never write a token or secret into a file, a command or your output.** Tokens come from `CLOUDFLARE_API_TOKEN`, Ansible Vault or an AAP credential. A token in Git has to be revoked, and Cloudflare tokens can change DNS and firewall rules for a whole company.
2. **Run `--check --diff` before any run that changes Cloudflare, and show the person the result.** A wrong rule or record takes effect worldwide in seconds.
3. **Never apply to production without a yes from the person.** That includes `site.yml` without `--check`, and any `api` task that isn't a GET.
4. **Don't delete by guessing.** `state: absent` deletes the object it matches. Read the object with `resource_info` first and confirm it is the one meant.
5. **Lists inside an object are the whole list.** The rules of a ruleset, the items of a list and the ingress of a tunnel replace what is there. Read the current value first and include what must stay.
6. **Use the collection's modules, not `ansible.builtin.uri`.** They compare before they write, support check mode and hide secrets. Use `talorh.cloudflare.api` only where [docs/coverage.md](docs/coverage.md) shows no module.
7. **Don't edit generated files.** Modules, role tasks, role READMEs, `examples/*.yml` and `docs/coverage.md` say "Generated" on their first line. Change `tools/generator` and regenerate.
8. **Don't invent options.** Check every option against `ansible-doc talorh.cloudflare.<module>`. Cloudflare's API changes often, and an option from memory may not exist.

## What you may do

| On your own | Only after a yes |
| --- | --- |
| Read any file, run `ansible-doc`, `ansible-inventory` and `ansible-lint` | Run a playbook without `--check` |
| Run `export.yml`, which only reads from Cloudflare | Create, roll or delete an API token |
| Run `site.yml --check --diff` with a read-only token | Add `state: absent` or `recreate: true` to anything |
| Edit vars files, inventory and your own playbooks | Change `group_vars` that apply to every zone or account |
| Run the unit tests and the Molecule scenarios, which use a stand-in API | Run the live tests, which change a real account |
| Commit locally | Push, open a pull request or change CI |

## Writing Ansible for Cloudflare

### Where things go

| What | Where |
| --- | --- |
| A zone's settings | `host_vars/<zone>/<role>.yml`, such as `host_vars/example.com/dns.yml` |
| An account's settings | `host_vars/<account host>/<role>.yml` |
| Settings for every zone or account | `group_vars/cloudflare_zones.yml`, `group_vars/cloudflare_accounts.yml` |
| A new zone or account | A host in `inventory/hosts.yml`, in the matching group |
| Playbooks | The top of the repository, beside `site.yml` |

Don't put `group_vars` or `host_vars` under `inventory/`.

### How to write a change

1. Find the role and variable in [docs/coverage.md](docs/coverage.md). For example, WAF custom rules are `security_rulesets`.
2. Copy the shape from `examples/<role>.yml`. Read the options with `ansible-doc talorh.cloudflare.<module>`.
3. Put the variable in the host's vars file. Prefer variables and `site.yml` over a new playbook.
4. Refer to other objects by name. An Access policy takes the name of a group, and the module looks up the ID.
5. Run `ansible-playbook site.yml --limit <host> --check --diff` and read the diff.
6. After the person approves, run without `--check`, then run again. The second run must report `changed=0`.

### Conventions

- Fully qualified names: `talorh.cloudflare.dns_record`, `ansible.builtin.set_fact`.
- Every task has a name that says what it does.
- `true` and `false` for booleans. Quote Cloudflare's `"on"` and `"off"`, because YAML reads them as booleans.
- Role variables start with the role's name: `dns_records`, `security_rulesets`. Your own start with a prefix of your choosing, and vault values start with `vault_`.
- `no_log: true` on any task of yours that handles a secret.
- Example data uses `example.com` and addresses from `192.0.2.0/24`, `198.51.100.0/24` and `203.0.113.0/24`. Don't use an industry or a real company in examples.

### Many DNS records

Use `dns_records` (the `dns` role does). It reads the zone once and sends up to 200 changes in a request. A loop over `dns_record` takes two or three requests for each record and reaches Cloudflare's limit of 1,200 requests in five minutes.

### When a run fails

Read [docs/troubleshooting.md](docs/troubleshooting.md). Quote the error to the person as it is. Don't retry a failed write in a loop, and don't widen a token's permissions yourself.

## Changing the collection

The collection is in `collections/ansible_collections/talorh/cloudflare`.

| To change | Edit | Then |
| --- | --- | --- |
| A module's options, docs or examples | `tools/generator/catalog/<area>.yml` | `make generate` |
| How every module behaves | `plugins/module_utils/resource.py`, `fields.py`, `client.py` | `make units` |
| One resource's special behaviour | Its handler in `plugins/module_utils/<area>.py` | `make units` |
| A role's parts or their order | `tools/generator/roles.yml` | `make generate` |
| `cloudflared` and `export` roles | The role's own files. These two are written by hand | `make roles` |

Rules for this work:

- Standard library only in `plugins/`. A new dependency would need a custom execution environment.
- Write the failing test first. Unit tests are in `tests/unit`, and each role has a Molecule scenario that runs its examples against `tests/fake_cloudflare`.
- A module must never change an object it didn't match. `tests/unit/plugins/module_utils/test_definitions.py` checks every definition for this. Don't weaken it.
- `ansible-test sanity` passes with no ignore files. Keep it that way.
- Files carry no copyright or author header. A module and a lookup plugin start with the one GPL line that `ansible-test` checks for.
- Add a changelog fragment in `changelogs/fragments/` for anything a user would notice.

[CONTRIBUTING.md](CONTRIBUTING.md) has the commands.

## Reporting back

Say what you changed, what you ran and what it showed. Give the recap line of each run. If you skipped a check or couldn't run it, say so. Don't call a change done until a second run reports `changed=0`.
