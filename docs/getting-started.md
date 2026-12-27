# Getting started

This page takes you from a clone to your first change in about 15 minutes. You need a Cloudflare account, one zone in it and a computer with Python 3.

Use a zone that doesn't matter for your first run.

## 1. Install Ansible

Skip this if `ansible --version` already shows core 2.16 or later.

```bash
python3 -m venv ~/.venvs/ansible
source ~/.venvs/ansible/bin/activate
python3 -m pip install ansible-core
```

On RHEL with AAP, use `ansible-navigator` and skip the install. See [navigator.md](navigator.md).

## 2. Clone the project

```bash
git clone https://github.com/talorh/ansible-collection-cloudflare.git
cd ansible-collection-cloudflare
```

The collection is in `collections/`, and `ansible.cfg` points at it. There is nothing to download from Ansible Galaxy.

## 3. Make a token

Make an API token that can read and edit the zone. [tokens.md](tokens.md) has the steps. Then put it in your shell:

```bash
export CLOUDFLARE_API_TOKEN='your-token'
```

## 4. Say which account and zone

Three small edits:

| File | Change |
| --- | --- |
| `group_vars/cloudflare.yml` | Set `cloudflare_account_id` to the name or ID of your account |
| `inventory/hosts.yml` | Replace `example.com` with your zone |
| `host_vars/example.com/` | Rename the folder to your zone |

The folder holds two sample files, `dns.yml` and `zone.yml`. The export in step 5 replaces them with what your zone has. If either still shows the sample afterwards, delete it before step 6.

Check that Ansible sees them:

```bash
ansible-inventory --graph
```

## 5. Read what is there

```bash
ansible-playbook export.yml --limit your-zone.com
```

This only reads. It writes a vars file for each area that has something in it, such as `host_vars/your-zone.com/dns.yml`. Open that file: it is your zone's DNS as Ansible variables.

## 6. Make a change

Add this item to the `dns_records` list in `host_vars/your-zone.com/dns.yml`. Don't repeat the `dns_records:` line, or YAML keeps only the last list:

```yaml
  - name: hello.your-zone.com
    type: TXT
    content: managed by Ansible
```

Look at the change, then make it:

```bash
ansible-playbook site.yml --limit your-zone.com --check --diff
ansible-playbook site.yml --limit your-zone.com
```

Run the second command again. It reports `changed=0`, because Cloudflare already matches the file.

## 7. Remove it

Removing the record from the file doesn't delete it. Ansible only stops managing it. To delete it, add `state: absent` to the item:

```yaml
  - name: hello.your-zone.com
    type: TXT
    content: managed by Ansible
    state: absent
```

Run `site.yml` again, then take the entry out of the file.

## What to add next

| To manage | Copy from | Into |
| --- | --- | --- |
| Zone settings, such as TLS versions | `examples/zone.yml` | `host_vars/your-zone.com/zone.yml` |
| WAF rules and rate limits | `examples/security.yml` | `host_vars/your-zone.com/security.yml` |
| Tunnels, Access and Gateway | `examples/tunnels.yml`, `examples/access.yml`, `examples/gateway.yml` | `host_vars/my-account/` |
| Anything else | The file in `examples/` named after its role | The host it belongs to |

Each example file labels the parts that need a paid plan. Commit your changes to Git as you go: the repository is the record of what your Cloudflare setup should be.

## Useful commands

| Command | What it does |
| --- | --- |
| `ansible-playbook site.yml --check --diff` | Shows every change without making it |
| `ansible-playbook site.yml --limit your-zone.com` | Applies one zone |
| `ansible-playbook site.yml --tags dns` | Applies one area |
| `ansible-playbook site.yml --tags dns_records` | Applies one kind of object |
| `ansible-doc talorh.cloudflare.dns_record` | Shows a module's options and examples |
| `ansible-doc -t role talorh.cloudflare.dns` | Shows a role's variables |
