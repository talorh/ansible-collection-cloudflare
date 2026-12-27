# workers

Workers scripts, versions, routes, cron triggers, Workflows, Pages, Workers VPC, Flagship and Web3 gateways.

You describe what you want in variables, and the role creates, updates or removes it. It leaves everything you don't list alone.

## Requirements

- ansible-core 2.16 or later. Nothing else needs installing.
- A Cloudflare API token in `cloudflare_api_token` or the `CLOUDFLARE_API_TOKEN` environment variable.

The token needs the permissions for the parts you use:

- Connectivity Directory Admin
- Flagship Write
- Pages Write
- Web3 Hostnames Write
- Workers Routes Write
- Workers Scripts Write

## Example

```yaml
- name: Manage Workers and Pages
  hosts: localhost
  connection: local
  gather_facts: false
  vars:
    cloudflare_account_id: Example Company
    cloudflare_zone_id: example.com
    workers_scripts:
      - script_name: orders-api
        files:
          - name: index.js
            src: '{{ playbook_dir }}/files/orders-api/index.js'
        compatibility_date: '2026-12-01'
        observability:
          enabled: true
          logs:
            enabled: true
            invocation_logs: true
        bindings:
          - type: plain_text
            name: ENVIRONMENT
            text: production
          - type: secret_text
            name: API_KEY
            secret: '{{ vault_worker_api_key }}'
          - type: kv_namespace
            name: SETTINGS
            namespace_id: app-settings
        note: Deployed by Ansible
    workers_routes:
      - zone_id: example.com
        pattern: www.example.com/api/*
        script: orders-api
  roles:
    - talorh.cloudflare.workers
```

[examples/workers.yml](https://github.com/talorh/ansible-cloudflare/blob/main/examples/workers.yml) has an example of everything in the table.

## Variables

| Variable | Type | What it holds | Module | Plans |
| --- | --- | --- | --- | --- |
| `workers_dispatch_namespaces` | list | Workers for Platforms namespaces | `workers_for_platforms_dispatch_namespace` | Enterprise |
| `workers_vpc_services` | list | Workers VPC services | `connectivity_directory_service` | - |
| `workers_flagship_apps` | list | Flagship apps | `flagship_app` | - |
| `workers_flagship_flags` | list | Flagship feature flags | `flagship_flag` | - |
| `workers_scripts` | list | Workers | `workers_script` | - |
| `workers_workers` | list | Workers without code | `worker` | - |
| `workers_subdomains` | list | The workers.dev address of a Worker | `workers_script_subdomain` | - |
| `workers_cron_triggers` | list | Workers cron triggers | `workers_cron_trigger` | - |
| `workers_custom_domains` | list | Workers custom domains | `workers_custom_domain` | - |
| `workers_routes` | list | Workers routes | `workers_route` | - |
| `workers_workflows` | list | Workflows | `workflow` | - |
| `workers_pages_projects` | list | Pages projects | `pages_project` | - |
| `workers_pages_domains` | list | Pages custom domains | `pages_domain` | - |
| `workers_web3_hostnames` | list | Web3 gateways | `web3_hostname` | - |

The options of each object are the options of its module, so read them with `ansible-doc talorh.cloudflare.workers_script`. A dash under plans means it isn't tied to one.

These say where to connect. Each falls back to a variable that all roles share:

| Variable | Falls back to | What it is |
| --- | --- | --- |
| `workers_api_token` | `cloudflare_api_token` | A Cloudflare API token. |
| `workers_api_base_url` | `cloudflare_api_base_url` | The address of the Cloudflare API, when it isn't the usual one. |
| `workers_ca_path` | `cloudflare_ca_path` | Path to a file of CA certificates to trust. |
| `workers_account_id` | `cloudflare_account_id` | The ID or name of the account. |
| `workers_zone_id` | `cloudflare_zone_id` | The ID or name of the zone. |

## Good to know

- To delete something, set `state: absent` on it. Removing it from the list only makes Ansible stop managing it.
- An object can have its own `zone_id`, so one list can cover several zones.
- Results are in `<variable>_result`. For example, `workers_scripts_result.results[0].id` is the ID of the first object. A run that also removes something from that list leaves the removals there instead.
- Tasks that handle secrets hide their output. Set `workers_hide_secrets: false` for a moment to see why one fails.
- To run one part, use its variable as a tag, such as `--tags workers_scripts`.

## License

GPL-3.0-or-later
