# export

Writes what is already in a Cloudflare account or zone to vars files that the other roles understand. Use it to start managing an existing account without typing everything in again.

It only reads from Cloudflare.

## Requirements

- ansible-core 2.16 or later. Nothing else needs installing.
- A Cloudflare API token in `cloudflare_api_token` or the `CLOUDFLARE_API_TOKEN` environment variable. Read permissions are enough.

## Example

```yaml
- name: Export a zone
  hosts: example.com
  connection: local
  gather_facts: false
  vars:
    cloudflare_zone_id: "{{ inventory_hostname }}"
  roles:
    - talorh.cloudflare.export
```

This writes `host_vars/example.com/dns.yml`, `host_vars/example.com/security.yml` and so on beside your playbook. A role with nothing to manage gets no file.

Then check the files against Cloudflare. Nothing should change:

```bash
ansible-playbook site.yml --limit example.com --check --diff
```

To export an account, leave out the zone and set `cloudflare_account_id`. The account and each of its zones are separate exports, so give each one its own host in the inventory.

## Before you use the files

The last task lists two things:

- **Secrets to add:** Cloudflare never returns some secrets, such as the client secret of an identity provider. The vars file has a comment for each one. Add them from a vault. Existing objects keep their secrets until you do.
- **Not readable:** things that the plan or the token doesn't cover. Give the token more read permissions if you expected them.

Read the files before you commit them. Worker scripts, the text of a Worker's variables and similar settings are written as they are, and can hold values you'd rather keep in a vault. Only you can read the files (mode `0600`).

Objects that Cloudflare makes itself, such as its managed lists, are left out.

## Variables

| Variable | Type | Default | What it does |
| --- | --- | --- | --- |
| `export_directory` | path | `host_vars/<host>` beside the playbook | The folder to write to. Files with the same names are replaced |
| `export_roles` | list | all of them | The roles to write files for, such as `dns` |
| `export_kv_values` | bool | `false` | Whether to also write every value in Workers KV. They are data, and often hold secrets |
| `export_hide_secrets` | bool | `true` | Set it to `false` for a moment to see full results while you look into a problem |

These say where to connect. Each falls back to a variable that all roles share:

| Variable | Falls back to | What it is |
| --- | --- | --- |
| `export_api_token` | `cloudflare_api_token` | A Cloudflare API token. |
| `export_api_base_url` | `cloudflare_api_base_url` | The address of the Cloudflare API, when it isn't the usual one. |
| `export_ca_path` | `cloudflare_ca_path` | Path to a file of CA certificates to trust. |
| `export_account_id` | `cloudflare_account_id` | The ID or name of the account. |
| `export_zone_id` | `cloudflare_zone_id` | The ID or name of the zone. When it is set, the role exports the zone and not its account. |

## Good to know

- Ansible ignores `host_vars/example.com.yml` once there is a folder called `host_vars/example.com`. The role stops and tells you if that would happen.
- It writes files on the machine that runs Ansible. In AAP the files disappear with the job, so run it from the command line or Navigator.
- To read one kind of object without writing files, use the `resource_info` module.

## Licence

GPL-3.0-or-later
