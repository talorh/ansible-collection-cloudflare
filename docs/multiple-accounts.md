# Multiple accounts

The same playbooks manage one zone or hundreds of zones across many accounts. Only the inventory and the vars change. [examples/multi-account](../examples/multi-account) is a working layout to copy.

## The idea

Every host belongs to three kinds of group. Each one answers a different question.

| Group | Answers | Example |
| --- | --- | --- |
| `cloudflare_accounts` or `cloudflare_zones` | What is this host? | `site.yml` runs account roles on one and zone roles on the other |
| One group for each account | Which account and token? | `account_apps` sets `cloudflare_account_id` and `cloudflare_api_token` |
| Groups for what hosts have in common | Which settings? | `strict_zones` adds rules for zones that need more than the baseline |

Each environment is its own inventory file with its own account and token. A staging run can't reach production, because it never has production's token.

## The example

```text
examples/multi-account/
  inventory/
    production.yml         two accounts, three zones, two tunnel servers
    staging.yml            one account, one zone
  group_vars/
    cloudflare.yml         local connection, for every account and zone
    cloudflare_accounts.yml   what every account gets
    cloudflare_zones.yml      what every zone gets: the baseline
    strict_zones.yml          what some zones get on top
    account_apps.yml          ID and token of one account
    account_workforce.yml
    account_apps_staging.yml
    production.yml         rules block
    staging.yml            the same rules log
    cloudflared_linux.yml  the tunnel that the servers run
  host_vars/
    apps/                  one account: members, notifications, load balancer pools
    workforce/             another: tunnels, Gateway, device posture, Access
    example.com/           a zone: its load balancer and log job
    example.net/           a zone with one record
    example.org/           a zone whose record points at the tunnel
    staging.example/       the staging zone
```

To try it, replace the three starter folders at the top of the project with the example's, and set the tokens. Do this in a fresh clone, because it removes the starter files:

```bash
git rm -r -q inventory group_vars host_vars
cp -r examples/multi-account/inventory examples/multi-account/group_vars examples/multi-account/host_vars .
export CLOUDFLARE_API_TOKEN_APPS='...' CLOUDFLARE_API_TOKEN_WORKFORCE='...'
ansible-playbook site.yml -i inventory/production.yml --limit cloudflare --check --diff
```

`--limit cloudflare` leaves out the tunnel servers, which don't exist. The names in the example are made up, so the run stops at the first account it can't find. Replace them with yours first. Staging reads its token from `CLOUDFLARE_API_TOKEN_APPS_STAGING`.

## A baseline with exceptions

Put what every zone must have in `group_vars/cloudflare_zones.yml`. A group or a host then adds to it with a variable that ends in `_extra`:

```yaml
# group_vars/cloudflare_zones.yml
baseline_zone_settings:
  ssl: strict
  min_tls_version: "1.3"
zone_settings: "{{ baseline_zone_settings | combine(baseline_zone_settings_extra | default({})) }}"
```

```yaml
# group_vars/strict_zones.yml
baseline_zone_settings_extra:
  security_level: high
```

Ansible replaces a variable that is set in two places. It doesn't merge them. The `_extra` pattern keeps the baseline in one place and makes each exception visible.

## Promote a change through environments

The example's custom rules take their action from a variable. Staging logs and production blocks:

```yaml
# group_vars/staging.yml
baseline_firewall_action: log
```

1. Change the rule and run against staging: `ansible-playbook site.yml -i inventory/staging.yml`.
2. Read the logs in Cloudflare for what the rule matched.
3. Open a pull request. The reviewer reads the diff and the output of `--check --diff` against production.
4. Merge, then run against production.

## Limit what a run can touch

| To change | Use |
| --- | --- |
| One zone | `--limit example.com` |
| One account and its zones | `--limit account_apps` |
| One area | `--tags dns` |
| One zone at a time, stopping at the first failure | `-e cloudflare_batch=1` |

Zones run in parallel, ten at a time, as `forks` in `ansible.cfg` sets. A zone that fails doesn't stop the others. With `cloudflare_batch` set, the first failure stops the batches that haven't started.

## Who can change what

Use one token for each account and environment, scoped to that account. Then split the work the way your teams are split:

| Team | Owns | Token |
| --- | --- | --- |
| Platform | `group_vars/`, account hosts | Account permissions |
| Application teams | `host_vars/<their zone>/` | Zone permissions for specified domains |
| Security | Baseline rules in `group_vars/cloudflare_zones.yml` | Reviews every change to it |

A `CODEOWNERS` file enforces the review. In AAP, give each team a job template limited to its hosts. See [aap.md](aap.md).

## Order between accounts and zones

`site.yml` applies accounts before zones, because zones use things that belong to the account: a load balancer needs its pools, and a DNS record for a tunnel needs the tunnel. Refer to them by name. The `resource_id` lookup turns a name into an ID where a module can't:

```yaml
content: "{{ lookup('talorh.cloudflare.resource_id', 'sydney-dc1', resource='zero_trust_tunnel_cloudflared') }}.cfargotunnel.com"
```
