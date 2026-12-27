# Several accounts and environments

An inventory and vars for an organisation with two production accounts and a staging account. Copy the layout, then replace the names.

| Inventory | Accounts | Zones | Servers |
| --- | --- | --- | --- |
| `inventory/production.yml` | `apps` for public websites, `workforce` for staff access | `example.com`, `example.net`, `example.org` | Two that run Cloudflare Tunnel |
| `inventory/staging.yml` | `apps-staging` | `staging.example` | None |

## What it shows

- One group for each account, which holds the account's ID and token.
- A baseline for every zone in `group_vars/cloudflare_zones.yml`, and a `strict_zones` group that adds to it.
- The same custom rules in both environments. Staging logs what production blocks.
- A tunnel, its private route, a Gateway policy, a device posture check and an Access application that use each other by name.
- A load balancer in a zone that uses pools from its account.
- Secrets that come from a vault: `vault_logpush_destination` and `vault_cloudflared_tunnel_tokens`.

## Try it

The example replaces the starter inventory and vars. Start from a fresh clone, or commit your own files first. From the top of the project:

```bash
git rm -r -q inventory group_vars host_vars
cp -r examples/multi-account/inventory examples/multi-account/group_vars examples/multi-account/host_vars .
export CLOUDFLARE_API_TOKEN_APPS='...' CLOUDFLARE_API_TOKEN_WORKFORCE='...'
ansible-playbook site.yml -i inventory/production.yml --limit cloudflare --check --diff
```

`--limit cloudflare` leaves out the tunnel servers, which don't exist. The names in the example are made up, so the run stops at the first account it can't find. Replace them with yours first.

Load balancing, Logpush and the managed ruleset rule need a paid plan. Remove those files to try the rest on a Free plan.

[docs/multiple-accounts.md](../../docs/multiple-accounts.md) explains the layout.
