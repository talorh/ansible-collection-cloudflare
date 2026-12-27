# Cloudflare collection for Ansible

Manage Cloudflare accounts, zones, security, networking, Zero Trust and developer services with Ansible.

> **Not a Cloudflare product, and not supported by Cloudflare.** This is a community project. Cloudflare Support can't help with it. The Support section below says where to get help.

## Description

The collection gives Ansible users the same reach as the Cloudflare Terraform provider, with no state file and nothing to install besides the collection.

| Content | Count | What it does |
| --- | --- | --- |
| Resource modules | 283 | One for each resource of version 5.30.0 of the Cloudflare Terraform provider, with the same name, such as `dns_record` and `zero_trust_access_application` |
| `dns_records` | 1 | Applies a whole list of DNS records, in one zone or several, in a few requests |
| `resource_info` | 1 | Reads any object that has a module, or many kinds in one task |
| `api` | 1 | Sends any request to the Cloudflare API, for products without a module |
| Roles | 22 | One for each area, such as `dns`, `security` and `access`, plus `cloudflared` to run tunnel connectors and `export` to read an existing account into vars files |
| `resource_id` lookup | 1 | Turns the name of an object into its ID |
| `to_vars` filter | 1 | Formats exported objects as vars files |

Every resource module supports check mode and diff mode. `api` skips anything but a GET in check mode and can't show a diff. A module finds an object by name or ID, changes only the options you set and deletes only with `state: absent`.

It is for platform, network and security teams who already run Ansible or Ansible Automation Platform and want Cloudflare in the same workflow. [The coverage page](https://github.com/talorh/ansible-collection-cloudflare/blob/main/docs/coverage.md) lists every product and its module.

## Requirements

- ansible-core 2.16 or later.
- Python 3.9 or later on the host that runs the modules. They call the Cloudflare API from there, so that is normally the control node or execution environment.
- No Python packages. The modules use only the standard library.
- A Cloudflare API token with the permissions for what you manage. Each module lists its permissions under Notes.
- The `ansible.windows` collection, version 2.5.0 or later. It is installed with this collection, and only the `cloudflared` role uses it, for connectors on Windows servers.

## Installation

Red Hat customers install certified collections from Red Hat Ansible Automation Hub. Everyone else installs from Ansible Galaxy.

Install this collection with the Ansible Galaxy command-line tool:

```bash
ansible-galaxy collection install talorh.cloudflare
```

You can also include it in a `requirements.yml` file and install it with `ansible-galaxy collection install -r requirements.yml`:

```yaml
collections:
  - name: talorh.cloudflare
```

To install version 1.0.0:

```bash
ansible-galaxy collection install talorh.cloudflare:==1.0.0
```

To upgrade to the latest version:

```bash
ansible-galaxy collection install talorh.cloudflare --upgrade
```

See [using Ansible collections](https://docs.ansible.com/ansible/devel/user_guide/collections_using.html) for more details.

### Authentication

Set the token once for every module with `module_defaults`, or export `CLOUDFLARE_API_TOKEN`:

```yaml
- name: Manage Cloudflare
  hosts: localhost
  gather_facts: false
  module_defaults:
    group/talorh.cloudflare.all:
      api_token: "{{ cloudflare_api_token }}"
  tasks:
    - name: Send www through Cloudflare to a web server
      talorh.cloudflare.dns_record:
        zone_id: example.com
        name: www.example.com
        type: A
        content: 192.0.2.10
        proxied: true
```

## Use cases

### Keep a zone's DNS in Git

```yaml
- name: Apply the DNS records of a zone
  talorh.cloudflare.dns_records:
    zone_id: example.com
    records:
      - {name: www, type: A, content: 192.0.2.10, proxied: true}
      - {name: "@", type: MX, content: mail.example.com, priority: 10}
      - {name: old, type: CNAME, content: www.example.com, state: absent}
```

### Apply a security baseline to every zone

The roles take variables, so a baseline is a group vars file:

```yaml
zone_settings:
  ssl: strict
  min_tls_version: "1.3"
  always_use_https: "on"
security_rulesets:
  - phase: http_request_firewall_custom
    rules:
      - ref: admin_from_offices
        description: Admin pages from the offices only
        expression: (starts_with(http.request.uri.path, "/admin") and not ip.src in $offices)
        action: block
```

Each zone is an inventory host named after its domain:

```yaml
- name: Manage Cloudflare zones
  hosts: cloudflare_zones
  connection: local
  gather_facts: false
  vars:
    cloudflare_zone_id: "{{ inventory_hostname }}"
  roles:
    - talorh.cloudflare.zone
    - talorh.cloudflare.security
```

### Publish a private application with Zero Trust

```yaml
- name: Create a tunnel
  talorh.cloudflare.zero_trust_tunnel_cloudflared:
    account_id: Example Company
    name: sydney-dc1

- name: Say who can reach it
  talorh.cloudflare.zero_trust_access_policy:
    account_id: Example Company
    name: Staff on managed laptops
    decision: allow
    include:
      - email_domain:
          domain: example.com

- name: Let staff reach the intranet
  talorh.cloudflare.zero_trust_access_application:
    account_id: Example Company
    name: Intranet
    type: self_hosted
    domain: intranet.example.com
    policies:
      - id: Staff on managed laptops
```

The `cloudflared` role then installs the connector on your Linux and Windows servers.

### Bring an existing account under Ansible

```yaml
- name: Export a zone to vars files
  hosts: example.com
  connection: local
  gather_facts: false
  vars:
    cloudflare_zone_id: "{{ inventory_hostname }}"
  roles:
    - talorh.cloudflare.export
```

### Find drift

Run any playbook with `--check --diff` on a schedule, with a read-only token. A task that reports a change shows what differs between Git and Cloudflare.

## Testing

| Check | Versions | Result on 28 December 2026 |
| --- | --- | --- |
| `ansible-test sanity` | ansible-core 2.16, 2.18 and 2.20 on Python 3.12, and 2.22 on Python 3.13 | Passes with no ignore files |
| Unit tests | ansible-core 2.18 on Python 3.12 and 2.22 on Python 3.14 | 1,853 pass |
| Molecule, every role against a stand-in for the Cloudflare API | ansible-core 2.22 | 21 scenarios pass |
| Starter project, end to end against the stand-in | ansible-core 2.16 and 2.22 | Passes |
| `ansible-lint`, production profile | ansible-lint 26.4 | Passes |
| Reading back everything a role makes, and searching its output for secrets | ansible-core 2.22 | 20 roles pass |
| Live, against a real account and a Free zone | Cloudflare API on 27 December 2026 | See below. Changes made on 28 December were tested against the stand-in only |
| `cloudflared` role | 16 Linux distributions in containers, with cloudflared 2026.12.2 | Passes. The Windows scenario needs a Windows host and was not run |

Live tests create, change, read back and delete objects in a real account. They cover what a Free zone and a pay-as-you-go account allow. A read-only pass over an Enterprise zone checked that the modules find nothing to change in what is already there.

Not tested live, because the test account's plan or token doesn't include them: Magic Transit and Cloudflare WAN, Spectrum, load balancing, waiting rooms, Logpush, Snippets, regional hostnames, account and member management and connectors on Windows. Their modules are generated from the same API schema and tested against the stand-in. Try them on a non-production account first.

Known limits:

- Cloudflare doesn't return most secrets, so a changed secret is only sent when you ask. See the `update_secrets` option.
- A few kinds of object can't be listed, so their modules need the `id` that the first run returns. Each of those modules says so in its notes.
- The `api` module sends its request on every run.

## Contributing

Issues and pull requests are welcome in the [source repository](https://github.com/talorh/ansible-collection-cloudflare). [CONTRIBUTING.md](https://github.com/talorh/ansible-collection-cloudflare/blob/main/CONTRIBUTING.md) explains how the modules are generated and how to run the tests. Contributors follow the [Ansible Community Code of Conduct](https://docs.ansible.com/ansible/devel/community/code_of_conduct.html).

Questions about Ansible itself are welcome on the [Ansible Forum](https://forum.ansible.com/).

## Support

This collection is a community project. It is not a Cloudflare product, and Cloudflare Support does not cover it.

- It is maintained in the source repository, and issues are answered as time allows.
- Report a problem or ask for a feature in the [issue tracker](https://github.com/talorh/ansible-collection-cloudflare/issues).
- Report a vulnerability privately, as [SECURITY.md](https://github.com/talorh/ansible-collection-cloudflare/blob/main/SECURITY.md) describes.
- If you obtained the collection from Red Hat Ansible Automation Hub, use the **Create issue** button on its page there.

## Release notes and roadmap

See the [changelog](https://github.com/talorh/ansible-collection-cloudflare/blob/main/collections/ansible_collections/talorh/cloudflare/CHANGELOG.rst). The collection follows semantic versioning.

New modules arrive when the Cloudflare Terraform provider adds resources. [The coverage page](https://github.com/talorh/ansible-collection-cloudflare/blob/main/docs/coverage.md#not-covered-yet) lists the products that have no module yet.

For the support timeline of the platform you run it on, see the [Red Hat Ansible Automation Platform Life Cycle](https://access.redhat.com/support/policy/updates/ansible-automation-platform).

## Related information

- [A starter project with playbooks, inventory and examples](https://github.com/talorh/ansible-collection-cloudflare)
- [Guides for this collection](https://github.com/talorh/ansible-collection-cloudflare/blob/main/docs/README.md)
- [Cloudflare API documentation](https://developers.cloudflare.com/api/)
- [Cloudflare product documentation](https://developers.cloudflare.com/)
- [Create a Cloudflare API token](https://developers.cloudflare.com/fundamentals/api/get-started/create-token/)
- [Cloudflare Terraform provider](https://registry.terraform.io/providers/cloudflare/cloudflare/latest/docs)

## License information

GNU General Public License v3.0 or later. See [LICENSE](https://github.com/talorh/ansible-collection-cloudflare/blob/main/collections/ansible_collections/talorh/cloudflare/LICENSE).

The `cloudflared` role is under the MIT License. See its [LICENSE](https://github.com/talorh/ansible-collection-cloudflare/blob/main/collections/ansible_collections/talorh/cloudflare/roles/cloudflared/LICENSE).
