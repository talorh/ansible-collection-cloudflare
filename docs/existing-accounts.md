# Existing accounts

`export.yml` reads what is already in Cloudflare and writes it as vars files. You then manage from those files. Nothing in Cloudflare changes during an export.

## Steps

1. Add the account and each zone to `inventory/hosts.yml`.
2. Commit what you have, because an export replaces vars files with the same names.
3. Export one host, or all of them.

   ```bash
   ansible-playbook export.yml --limit example.com
   ansible-playbook export.yml
   ```

4. Read the summary at the end of the run. `secrets_to_add` lists secrets you need to add, and `not_readable` lists what the token or plan couldn't read.
5. Prove that the files match Cloudflare. This must report `changed=0`.

   ```bash
   ansible-playbook site.yml --limit example.com --check --diff
   ```

6. Commit the files.

A read-only token is enough for steps 3 to 5.

## What the files look like

Each area gets one file in `host_vars/<host>/`, named after its role: `dns.yml`, `security.yml`, `access.yml` and so on. An area with nothing in it gets no file. Names stand in for IDs where the collection can look them up, so a policy refers to a group by its name.

## What an export can't do

| Limit | What to do |
| --- | --- |
| Cloudflare never returns some secrets, such as an identity provider's client secret | The file has a comment for each one. Add them from a vault. Existing objects keep their secrets until you do |
| The token or the plan doesn't cover something | The summary lists it under `not_readable`. Add read permissions and export again |
| Objects that Cloudflare makes itself, such as managed lists, are left out | Nothing. You can't manage them |
| Workers KV values are data, so they are left out | Set `export_kv_values: true` to include them |
| R2 only lists the buckets of one jurisdiction at a time, and the export asks for the default one | Add buckets with a jurisdiction, such as `eu`, by hand |
| Settings can hold values you'd rather not commit, such as the text of a Worker's variables | Read the files first, and move those values to a vault |

## Take it in stages

You don't have to manage everything at once. Export one area and leave the rest to the dashboard or Terraform:

```bash
ansible-playbook export.yml --limit example.com -e '{"export_roles": ["dns"]}'
```

Ansible only touches what is in your vars files, so the two can run side by side. Don't manage the same object from two tools. The last one to run wins.

## Coming from Terraform

Module names match the Terraform resources: `cloudflare_dns_record` is `dns_record`. [coverage.md](coverage.md) has the full list, and the options that differ.

There is no state to move. Export the account, check that `--check` reports no changes, then remove those resources from Terraform's state with `terraform state rm` so Terraform stops managing them without deleting them.
