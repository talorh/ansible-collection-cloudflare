# storage

R2, D1, Hyperdrive, Workers KV, Queues and Pipelines.

You describe what you want in variables, and the role creates, updates or removes it. It leaves everything you don't list alone.

## Requirements

- ansible-core 2.16 or later. Nothing else needs installing.
- A Cloudflare API token in `cloudflare_api_token` or the `CLOUDFLARE_API_TOKEN` environment variable.

The token needs the permissions for the parts you use:

- D1 Write
- Hyperdrive Write
- Pipelines Write
- Queues Write
- Workers KV Storage Write
- Workers R2 Data Catalog Write
- Workers R2 Storage Write

## Example

```yaml
- name: Manage Storage and databases
  hosts: localhost
  connection: local
  gather_facts: false
  vars:
    cloudflare_account_id: Example Company
    cloudflare_zone_id: example.com
    storage_r2_buckets:
      - name: example-logs
        jurisdiction: eu
    storage_d1_databases:
      - name: orders
        primary_location_hint: oc
  roles:
    - talorh.cloudflare.storage
```

[examples/storage.yml](https://github.com/talorh/ansible-cloudflare/blob/main/examples/storage.yml) has an example of everything in the table.

## Variables

| Variable | Type | What it holds | Module | Plans |
| --- | --- | --- | --- | --- |
| `storage_queues` | list | Queues | `queue` | - |
| `storage_r2_buckets` | list | R2 buckets | `r2_bucket` | - |
| `storage_r2_cors` | list | R2 CORS policies | `r2_bucket_cors` | - |
| `storage_r2_lifecycles` | list | R2 lifecycle rules | `r2_bucket_lifecycle` | - |
| `storage_r2_locks` | list | R2 bucket locks | `r2_bucket_lock` | - |
| `storage_r2_notifications` | list | R2 event notifications | `r2_bucket_event_notification` | - |
| `storage_r2_migrations` | list | R2 incremental migration (Sippy) | `r2_bucket_sippy` | - |
| `storage_r2_custom_domains` | list | R2 custom domains | `r2_custom_domain` | - |
| `storage_r2_public_addresses` | list | The public r2.dev address of a bucket | `r2_managed_domain` | - |
| `storage_r2_catalogs` | list | Basin Catalog | `r2_data_catalog` | - |
| `storage_d1_databases` | list | D1 databases | `d1_database` | - |
| `storage_hyperdrive_configurations` | list | Hyperdrive configurations | `hyperdrive_config` | - |
| `storage_kv_namespaces` | list | Workers KV namespaces | `workers_kv_namespace` | - |
| `storage_kv_values` | list | Workers KV values | `workers_kv` | - |
| `storage_pipeline_streams` | list | Pipelines streams | `pipeline_stream` | - |
| `storage_pipeline_sinks` | list | Pipelines sinks | `pipeline_sink` | - |
| `storage_pipelines` | list | Pipelines | `pipeline` | - |
| `storage_queue_consumers` | list | Queue consumers | `queue_consumer` | - |

The options of each object are the options of its module, so read them with `ansible-doc talorh.cloudflare.r2_bucket`. A dash under plans means it isn't tied to one.

These say where to connect. Each falls back to a variable that all roles share:

| Variable | Falls back to | What it is |
| --- | --- | --- |
| `storage_api_token` | `cloudflare_api_token` | A Cloudflare API token. |
| `storage_api_base_url` | `cloudflare_api_base_url` | The address of the Cloudflare API, when it isn't the usual one. |
| `storage_ca_path` | `cloudflare_ca_path` | Path to a file of CA certificates to trust. |
| `storage_account_id` | `cloudflare_account_id` | The ID or name of the account. |
| `storage_zone_id` | `cloudflare_zone_id` | The ID or name of the zone. |

## Good to know

- To delete something, set `state: absent` on it. Removing it from the list only makes Ansible stop managing it.
- An object can have its own `zone_id`, so one list can cover several zones.
- Results are in `<variable>_result`. For example, `storage_r2_buckets_result.results[0].id` is the ID of the first object. A run that also removes something from that list leaves the removals there instead.
- Tasks that handle secrets hide their output. Set `storage_hide_secrets: false` for a moment to see why one fails.
- To run one part, use its variable as a tag, such as `--tags storage_r2_buckets`.

## License

GPL-3.0-or-later
