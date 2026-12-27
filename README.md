# Ansible for Cloudflare

Manage Cloudflare with Ansible: accounts, zones, DNS, security, Zero Trust, networking and developer services. Clone this repository, set a token and run a playbook. It works the same from the command line, Ansible Navigator and Ansible Automation Platform (AAP).

> **Not a Cloudflare product, and not supported by Cloudflare.** This is a community project. Test it against a non-production account or zone first. Cloudflare Support can't help with it. Use the [issue tracker](https://github.com/talorh/ansible-collection-cloudflare/issues).

## What you get

| Part | What it is |
| --- | --- |
| `talorh.cloudflare` collection | 283 modules, one for each resource of the Cloudflare Terraform provider, plus bulk DNS, `resource_info` and `api` |
| 22 roles | One for each area, such as `dns`, `security` and `access`. You list what you want in variables |
| `site.yml` | Applies everything in `group_vars` and `host_vars` |
| `export.yml` | Writes what is already in Cloudflare to vars files, so you can start from an existing account |
| `examples/` | A vars file for each of the 20 roles that manage Cloudflare, and a layout for several accounts and environments |

[docs/coverage.md](docs/coverage.md) lists every product, its module and what isn't covered.

## How it works

- **Accounts and zones are inventory hosts.** `host_vars/example.com/dns.yml` holds the DNS records of `example.com`. Nothing is logged in to: Ansible calls Cloudflare's API from where it runs.
- **No state file.** Each run reads Cloudflare, compares it with your variables and changes only what differs. Objects are found by name or ID.
- **Nothing you don't list is touched.** To delete something, set `state: absent` on it.
- **`--check --diff` shows the change first.** Every resource module supports both. The `api` module skips anything but a GET in check mode.
- **Nothing to install.** The modules use only Python's standard library, so the stock AAP execution environment runs them.

## Requirements

- ansible-core 2.16 or later, on Linux or macOS.
- A Cloudflare API token. [docs/tokens.md](docs/tokens.md) shows how to make one and where to keep it.

## Quick start

1. Clone the repository and go into it.

   ```bash
   git clone https://github.com/talorh/ansible-collection-cloudflare.git
   cd ansible-collection-cloudflare
   ```

2. Give Ansible the token.

   ```bash
   export CLOUDFLARE_API_TOKEN='your-token'
   ```

3. Name your account in `group_vars/cloudflare.yml`, and your zone in `inventory/hosts.yml` in place of `example.com`. Rename `host_vars/example.com` to match.

4. Read what the zone has now. This writes vars files and changes nothing in Cloudflare. The folder starts with two sample files, `dns.yml` and `zone.yml`. Delete either one if the export didn't replace it.

   ```bash
   ansible-playbook export.yml --limit your-zone.com
   ```

5. Edit `host_vars/your-zone.com/dns.yml`, then look at the change before you make it.

   ```bash
   ansible-playbook site.yml --limit your-zone.com --check --diff
   ansible-playbook site.yml --limit your-zone.com
   ```

[docs/getting-started.md](docs/getting-started.md) walks through each step.

## Where to go next

| To | Read |
| --- | --- |
| Follow the first run step by step | [docs/getting-started.md](docs/getting-started.md) |
| Make a token and keep it safe | [docs/tokens.md](docs/tokens.md) |
| Bring an existing account under Ansible | [docs/existing-accounts.md](docs/existing-accounts.md) |
| Run several accounts, teams and environments | [docs/multiple-accounts.md](docs/multiple-accounts.md) |
| Run from AAP | [docs/aap.md](docs/aap.md) |
| Run from Ansible Navigator | [docs/navigator.md](docs/navigator.md) |
| See how a run works and why | [docs/how-it-works.md](docs/how-it-works.md) |
| See what is post-quantum by default | [docs/post-quantum.md](docs/post-quantum.md) |
| Fix a failed run | [docs/troubleshooting.md](docs/troubleshooting.md) |
| Check whether a product is covered | [docs/coverage.md](docs/coverage.md) |
| Use the modules in your own playbooks | [Collection README](collections/ansible_collections/talorh/cloudflare/README.md) |
| Generate Ansible for Cloudflare with an AI agent | [AGENTS.md](AGENTS.md) |

## Security

- Keep tokens out of Git. Use the environment, Ansible Vault or an AAP credential.
- Give each token only the permissions and the accounts or zones it needs. A read-only token is enough for `--check` and for `export.yml`.
- Post-quantum cryptography is the default wherever Cloudflare has a setting for it: TLS 1.3 only, hybrid key exchange to origins, tunnels and devices. [docs/post-quantum.md](docs/post-quantum.md) has the list.
- Secrets never appear in output or in `--diff`.
- Report a vulnerability privately. [SECURITY.md](SECURITY.md) says how.

## Limits

- Tested against a personal account, a Free zone and, read only, an Enterprise zone. [The collection README](collections/ansible_collections/talorh/cloudflare/README.md#testing) lists what was tested and what wasn't.
- Some products have no module yet. [docs/coverage.md](docs/coverage.md#not-covered-yet) lists them, and the `api` module reaches them in the meantime.
- Cloudflare allows 1,200 API requests in five minutes for each user, or for each account API token. The modules wait and retry when they reach it. [docs/how-it-works.md](docs/how-it-works.md#how-many-requests-a-run-makes) has the numbers.

## Licence

GPL-3.0-or-later. See [LICENSE](LICENSE). The `cloudflared` role is MIT.
