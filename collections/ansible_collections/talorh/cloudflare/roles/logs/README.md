# logs

Logpush jobs, log retention and Log Explorer.

You describe what you want in variables, and the role creates, updates or removes it. It leaves everything you don't list alone.

## Requirements

- ansible-core 2.16 or later. Nothing else needs installing.
- A Cloudflare API token in `cloudflare_api_token` or the `CLOUDFLARE_API_TOKEN` environment variable.

The token needs the permissions for the parts you use:

- Logs Write

## Example

```yaml
- name: Manage Logs
  hosts: localhost
  connection: local
  gather_facts: false
  vars:
    cloudflare_account_id: Example Company
    cloudflare_zone_id: example.com
    logs_logpush_jobs:
      - zone_id: example.com
        name: http-to-r2
        dataset: http_requests
        enabled: true
        destination_conf: '{{ vault_logpush_r2_destination }}'
        output_options:
          field_names:
            - ClientIP
            - ClientRequestHost
            - ClientRequestMethod
            - ClientRequestURI
            - EdgeResponseStatus
            - EdgeStartTimestamp
            - RayID
          timestamp_format: rfc3339
  roles:
    - talorh.cloudflare.logs
```

[examples/logs.yml](https://github.com/talorh/ansible-cloudflare/blob/main/examples/logs.yml) has an example of everything in the table.

## Variables

| Variable | Type | What it holds | Module | Plans |
| --- | --- | --- | --- | --- |
| `logs_retention` | dict | Log retention | `logpull_retention` | Enterprise |
| `logs_logpush_jobs` | list | Logpush jobs | `logpush_job` | Enterprise |
| `logs_explorer_datasets` | list | Log Explorer datasets | `log_explorer_dataset` | - |

The options of each object are the options of its module, so read them with `ansible-doc talorh.cloudflare.logpush_job`. A dash under plans means it isn't tied to one.

These say where to connect. Each falls back to a variable that all roles share:

| Variable | Falls back to | What it is |
| --- | --- | --- |
| `logs_api_token` | `cloudflare_api_token` | A Cloudflare API token. |
| `logs_api_base_url` | `cloudflare_api_base_url` | The address of the Cloudflare API, when it isn't the usual one. |
| `logs_ca_path` | `cloudflare_ca_path` | Path to a file of CA certificates to trust. |
| `logs_account_id` | `cloudflare_account_id` | The ID or name of the account. |
| `logs_zone_id` | `cloudflare_zone_id` | The ID or name of the zone. |

## Good to know

- To delete something, set `state: absent` on it. Removing it from the list only makes Ansible stop managing it.
- Some objects can belong to an account or a zone. They go in the zone when `logs_zone_id` is set. Put `account_id` on an object to send it to the account.
- Results are in `<variable>_result`. For example, `logs_logpush_jobs_result.results[0].id` is the ID of the first object. A run that also removes something from that list leaves the removals there instead.
- Tasks that handle secrets hide their output. Set `logs_hide_secrets: false` for a moment to see why one fails.
- To run one part, use its variable as a tag, such as `--tags logs_logpush_jobs`.

## License

GPL-3.0-or-later
