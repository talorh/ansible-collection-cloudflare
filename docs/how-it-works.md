# How it works

What a run does, and why the project is built this way.

## One run

1. Ansible reads the inventory. Each Cloudflare account and each zone is a host, with its settings in `host_vars/<host>/`.
2. `site.yml` runs the account roles on accounts, then the zone roles on zones.
3. A role looks at its variables. A variable that is empty costs nothing: its tasks are never loaded.
4. For each object, the module finds the existing one in Cloudflare, compares it with what you asked for and sends only the difference.
5. The recap shows how many tasks changed something on each host. A second run shows none.

## How a module finds an object

There is no state file. The module looks the object up each time.

| You give | The module |
| --- | --- |
| `id` | Reads that object |
| No `id` | Lists the objects and matches the options that identify one, usually `name` |
| A name where an ID is expected, such as an Access group in a policy | Looks the ID up for you |

When two objects match, the module stops and tells you. It never picks one. `match_on` changes which options identify an object: a DNS record is matched on name, type and content, so that two addresses on one name are two records. Set `match_on: [name, type]` to change an address in place.

## What a module changes

| Situation | Result |
| --- | --- |
| The object doesn't exist | It is created |
| An option you set differs | That option is updated |
| An option you didn't set | It is left as it is |
| An option that can't be changed differs | The module stops. `recreate: true` lets it delete and create the object |
| `state: absent` and the object exists | It is deleted |
| You remove an object from your vars | Nothing. Ansible stops managing it |

A list inside an object, such as the rules of a ruleset or the items of a list, is the whole list. A rule you leave out is removed. Each module says so in the description of that option.

## Secrets

Cloudflare doesn't return most secrets, so a module can't tell whether one has changed. `update_secrets: on_create`, the default, sends a secret when the object is created or changes for another reason. `update_secrets: always` sends it on every run and always reports a change. Use that once to rotate a secret.

Secret options never appear in output, and `--diff` shows `VALUE_HIDDEN` in their place. A task whose result holds a secret that Cloudflare made, such as a service token, hides its whole output.

## Check mode

`--check` reads everything and writes nothing. It reports the same changes a real run would make, with two limits:

- An object that refers to another one created in the same run shows a warning, because the other one doesn't exist yet.
- Cloudflare validates some things only when you write. A check can pass and the run can still be refused.

## How many requests a run makes

Cloudflare allows 1,200 API requests in five minutes for each user, or for each account API token. Enterprise customers can ask for more.

| What | Requests |
| --- | --- |
| Most objects | One or two to read, plus one when it changes |
| DNS records | One to read each zone's records, then one for every 200 changes, however many records there are |
| Rulesets and lists | One or two to read, and one to write the whole thing |
| A name in place of an account or zone ID | One more for each task |
| An export | One for each kind of object, plus one for each object whose list leaves something out. DNS records, custom hostnames and zone settings don't need the second part |

When the limit is reached, the module waits for as long as Cloudflare asks and tries again, up to `api_retries` times. A request that creates something is retried only when it was rate limited, so nothing is created twice.

For a large estate, use IDs for accounts and zones, give each account its own account API token and run one area at a time with `--tags`.

## Why it is built this way

| Decision | Reason | What it costs |
| --- | --- | --- |
| Modules are generated from the Terraform provider and Cloudflare's API schema | 283 resources stay in step with Cloudflare, with the same names people know from Terraform | A new option arrives when the generator runs again, not before |
| Standard library only | Runs in the stock AAP execution environment, with no image to build | The collection carries its own HTTP client |
| No state file | Nothing to store, lock or lose. Cloudflare is the record of what exists | Each run reads before it writes, and removing a line from vars doesn't delete anything |
| Accounts and zones as inventory hosts | `--limit`, groups, `host_vars` and AAP permissions all work the way Ansible users expect | A zone's files and its account's files are in different folders |
| Roles include task files in a loop | Only the parts you use are loaded. A full run of the starter project fell from 25 seconds to 7 | `--list-tasks` doesn't show the included tasks |
| Deletion needs `state: absent` | A mistake in a vars file can't empty a zone | Removing something is two edits: mark it absent, then take it out |
| The collection is inside the repository | A clone works without Galaxy or Automation Hub | Updating means pulling the repository |

## When there is no module

[coverage.md](coverage.md#not-covered-yet) lists what has no module. The `api` module sends any request. It sends that request on every run, so read first and write only when needed:

```yaml
- name: Read the account's custom nameservers
  talorh.cloudflare.api:
    path: /accounts/{account_id}/custom_ns
    account_id: Example Company
  register: nameservers

- name: Add one when it isn't there
  talorh.cloudflare.api:
    method: POST
    path: /accounts/{account_id}/custom_ns
    account_id: Example Company
    body:
      ns_name: ns1.example.com
      ns_set: 1
  when: "'ns1.example.com' not in nameservers.result | map(attribute='ns_name')"
```
