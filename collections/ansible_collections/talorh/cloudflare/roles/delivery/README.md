# delivery

Caching, Argo, transforms, Snippets, Cloud Connector, Web Analytics, tracing and other settings that change how content is delivered.

You describe what you want in variables, and the role creates, updates or removes it. It leaves everything you don't list alone.

## Requirements

- ansible-core 2.16 or later. Nothing else needs installing.
- A Cloudflare API token in `cloudflare_api_token` or the `CLOUDFLARE_API_TOKEN` environment variable.

The token needs the permissions for the parts you use:

- Account Settings Write
- Cloud Connector Write
- DNS Write
- Managed headers Write
- Snippets Write
- Transform Rules Write
- Zone Settings Write

## Example

```yaml
- name: Manage Performance and delivery
  hosts: localhost
  connection: local
  gather_facts: false
  vars:
    cloudflare_account_id: Example Bank
    cloudflare_zone_id: example.com
    delivery_managed_transforms:
      managed_request_headers:
        - id: add_visitor_location_headers
          enabled: true
      managed_response_headers:
        - id: add_security_headers
          enabled: true
        - id: remove_x-powered-by_header
          enabled: true
    delivery_smart_tiered_cache:
      value: "on"
  roles:
    - talorh.cloudflare.delivery
```

[examples/delivery.yml](https://github.com/talorh/ansible-cloudflare/blob/main/examples/delivery.yml) has an example of everything in the table.

## Variables

| Variable | Type | What it holds | Module | Plans |
| --- | --- | --- | --- | --- |
| `delivery_managed_transforms` | dict | Managed Transforms | `managed_transforms` | - |
| `delivery_url_normalization` | dict | URL normalization | `url_normalization_settings` | - |
| `delivery_argo_smart_routing` | dict | Argo Smart Routing | `argo_smart_routing` | - |
| `delivery_tiered_cache` | dict | Tiered Cache | `argo_tiered_caching` | - |
| `delivery_smart_tiered_cache` | dict | Smart Tiered Cache | `tiered_cache` | - |
| `delivery_regional_tiered_cache` | dict | Regional Tiered Cache | `regional_tiered_cache` | Enterprise |
| `delivery_cache_reserve` | dict | Cache Reserve | `zone_cache_reserve` | - |
| `delivery_cache_variants` | dict | Vary for Images | `zone_cache_variants` | Pro, Business, Enterprise |
| `delivery_origin_cloud_regions` | list | Origin cloud regions | `origin_cloud_region` | - |
| `delivery_cloud_connector_rules` | dict | Cloud Connector rules | `cloud_connector_rules` | - |
| `delivery_snippets` | list | Snippets | `snippet` | Pro, Business, Enterprise |
| `delivery_snippet_rules` | dict | Snippet rules | `snippet_rules` | Pro, Business, Enterprise |
| `delivery_regional_hostnames` | list | Regional hostnames | `regional_hostname` | Enterprise |
| `delivery_speed_tests` | list | Scheduled speed tests | `observatory_scheduled_test` | - |
| `delivery_web_analytics_sites` | list | Web Analytics sites | `web_analytics_site` | - |
| `delivery_web_analytics_rules` | list | Web Analytics rules | `web_analytics_rule` | - |
| `delivery_google_tag_gateway` | dict | Google tag gateway | `google_tag_gateway` | - |
| `delivery_network_error_logging` | dict | Network Error Logging | `nel_setting` | - |
| `delivery_tracing` | dict | Zone tracing settings | `zone_tracing` | - |
| `delivery_tracing_rules` | dict | Zone tracing rules | `zone_tracing_rules` | - |

The options of each object are the options of its module, so read them with `ansible-doc talorh.cloudflare.managed_transforms`. A dash under plans means it isn't tied to one.

These say where to connect. Each falls back to a variable that all roles share:

| Variable | Falls back to | What it is |
| --- | --- | --- |
| `delivery_api_token` | `cloudflare_api_token` | A Cloudflare API token. |
| `delivery_api_base_url` | `cloudflare_api_base_url` | The address of the Cloudflare API, when it isn't the usual one. |
| `delivery_ca_path` | `cloudflare_ca_path` | Path to a file of CA certificates to trust. |
| `delivery_account_id` | `cloudflare_account_id` | The ID or name of the account. |
| `delivery_zone_id` | `cloudflare_zone_id` | The ID or name of the zone. |

## Good to know

- To delete something, set `state: absent` on it. Removing it from the list only makes Ansible stop managing it.
- An object can have its own `zone_id`, so one list can cover several zones.
- Results are in `<variable>_result`. For example, `delivery_origin_cloud_regions_result.results[0].id` is the ID of the first object.
- Tasks that handle secrets hide their output. Set `delivery_hide_secrets: false` for a moment to see why one fails.
- To run one part, use its variable as a tag, such as `--tags delivery_managed_transforms`.

## License

GPL-3.0-or-later

## Author

Talor Holloway (@talorh)
