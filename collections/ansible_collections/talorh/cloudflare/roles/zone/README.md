# zone

Zones, their settings, plans and holds, and custom error pages.

You describe what you want in variables, and the role creates, updates or removes it. It leaves everything you don't list alone.

## Requirements

- ansible-core 2.16 or later. Nothing else needs installing.
- A Cloudflare API token in `cloudflare_api_token` or the `CLOUDFLARE_API_TOKEN` environment variable.

The token needs the permissions for the parts you use:

- Account Custom Pages Write
- Billing Write
- Custom Pages Write
- Zone Settings Write
- Zone Write

## Example

```yaml
- name: Manage Zones
  hosts: localhost
  connection: local
  gather_facts: false
  vars:
    cloudflare_account_id: Example Bank
    cloudflare_zone_id: example.com
    zone_settings:
      ssl: strict
      min_tls_version: '1.2'
      always_use_https: "on"
  roles:
    - talorh.cloudflare.zone
```

[examples/zone.yml](https://github.com/talorh/ansible-cloudflare/blob/main/examples/zone.yml) has an example of everything in the table.

## Variables

| Variable | Type | What it holds | Module | Plans |
| --- | --- | --- | --- | --- |
| `zone_zones` | list | Zones | `zone` | - |
| `zone_subscription` | dict | Zone plans | `zone_subscription` | - |
| `zone_settings` | dict | Zone settings | `zone_setting` | - |
| `zone_hold` | dict | Zone holds | `zone_hold` | Enterprise |
| `zone_page_assets` | list | Custom error assets | `custom_page_asset` | Pro, Business, Enterprise |
| `zone_pages` | list | Custom error and challenge pages | `custom_pages` | Pro, Business, Enterprise |

The options of each object are the options of its module, so read them with `ansible-doc talorh.cloudflare.zone_setting`. A dash under plans means it isn't tied to one.

These say where to connect. Each falls back to a variable that all roles share:

| Variable | Falls back to | What it is |
| --- | --- | --- |
| `zone_api_token` | `cloudflare_api_token` | A Cloudflare API token. |
| `zone_api_base_url` | `cloudflare_api_base_url` | The address of the Cloudflare API, when it isn't the usual one. |
| `zone_ca_path` | `cloudflare_ca_path` | Path to a file of CA certificates to trust. |
| `zone_account_id` | `cloudflare_account_id` | The ID or name of the account. |
| `zone_zone_id` | `cloudflare_zone_id` | The ID or name of the zone. |

## Good to know

- To delete something, set `state: absent` on it. Removing it from the list only makes Ansible stop managing it.
- Some objects can belong to an account or a zone. They go in the zone when `zone_zone_id` is set. Put `account_id` on an object to send it to the account.
- Results are in `<variable>_result`. For example, `zone_zones_result.results[0].id` is the ID of the first object.
- Tasks that handle secrets hide their output. Set `zone_hide_secrets: false` for a moment to see why one fails.
- To run one part, use its variable as a tag, such as `--tags zone_settings`.

## License

GPL-3.0-or-later

## Author

Talor Holloway (@talorh)
