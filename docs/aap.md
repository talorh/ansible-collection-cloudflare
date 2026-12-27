# Ansible Automation Platform

The project runs in AAP as it is. The collection is inside the repository and needs no Python packages, so the stock execution environment is enough.

## What to create

| Object | Settings |
| --- | --- |
| Credential type | "Cloudflare API token", defined below |
| Credential | One for each Cloudflare token, of that type |
| Project | Source control type Git, pointing at your copy of this repository |
| Inventory | A source of type "Sourced from a project", with the inventory file `inventory/hosts.yml` |
| Job template | Playbook `site.yml`, your inventory, the credential and a limit |

## The credential type

Input configuration:

```yaml
fields:
  - id: api_token
    type: string
    label: API token
    secret: true
required:
  - api_token
```

Injector configuration:

```yaml
env:
  CLOUDFLARE_API_TOKEN: "{{ api_token }}"
```

Every module reads `CLOUDFLARE_API_TOKEN` when no token is passed to it, and the starter `group_vars/cloudflare.yml` reads the same variable. AAP encrypts the token and keeps it out of job output.

## Job templates

Start with these three.

| Template | Playbook | Job type | Credential | Notes |
| --- | --- | --- | --- | --- |
| Cloudflare: check | `site.yml` | Check | Read-only token | Turn on **Show changes**. Schedule it daily. A host that reports changes has drifted from Git. AAP keeps the output, so limit who can read the job |
| Cloudflare: apply | `site.yml` | Run | Token that can edit | Turn on **Prompt on launch** for the limit and tags |
| Cloudflare: export | `export.yml` | Run | Read-only token | Writes into the job's working copy. Use it to read the output, and run the export on a workstation to keep the files |

For connectors on servers, add a machine credential and a template limited to the `cloudflared` group.

## Several accounts

A job template takes one credential of each type, so give each Cloudflare account its own template:

| Template | Limit | Credential |
| --- | --- | --- |
| Cloudflare: apps | `account_apps` | Token of the apps account |
| Cloudflare: workforce | `account_workforce` | Token of the workforce account |

Delete the `cloudflare_api_token` line from each account's group vars file, as its comment says, so the token comes from the credential.

A workflow template can then run them in order, with an approval step before production. Give each team permission to run only its own templates.

## Execution environment

| Need | Image |
| --- | --- |
| Accounts and zones only | Any image with ansible-core 2.16 or later, such as `ee-minimal` |
| Connectors on Linux servers | The same |
| Connectors on Windows servers | An image with `ansible.windows`, such as `ee-supported`. Or let the project sync install it from `collections/requirements.yml` |

If you have no Windows servers, delete `collections/requirements.yml`. The project sync then needs no access to Automation Hub or Galaxy.

## Vault secrets

If the repository holds vault files, add a Vault credential to the job template. Use a vault ID for each environment, as [tokens.md](tokens.md#ansible-vault) shows.

## A change from pull request to production

1. Someone changes a vars file and opens a pull request.
2. The pipeline runs `ansible-playbook site.yml --check --diff` with a read-only token and posts which tasks would change.
3. A reviewer approves and merges.
4. A webhook from the Git service starts the apply template, or someone launches it.
5. The daily check template confirms that nothing has drifted since.

Three rules for step 2, because the pull request decides what the run does:

- Run it only for branches of your own repository, never for forks. A change to `cloudflare_api_base_url` or a lookup in a vars file could send the token somewhere else. Reject such changes in review.
- Give the pipeline its own read-only token, scoped to the accounts and zones in the repository.
- Post the names of the tasks that would change, not the whole diff. A diff can hold data such as Workers KV values.

## Extra variables

Each role with tasks that return secrets has a `<role>_hide_secrets` variable that shows the full output of tasks that handle secrets. Anyone who can launch a job template with extra variables can set it. Turn off **Prompt on launch** for variables on templates that others run.
