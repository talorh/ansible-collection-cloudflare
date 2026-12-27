# load_balancing

Load balancers, pools, monitors, standalone health checks and waiting rooms.

You describe what you want in variables, and the role creates, updates or removes it. It leaves everything you don't list alone.

## Requirements

- ansible-core 2.16 or later. Nothing else needs installing.
- A Cloudflare API token in `cloudflare_api_token` or the `CLOUDFLARE_API_TOKEN` environment variable.

The token needs the permissions for the parts you use:

- Health Checks Write
- Load Balancers Write
- Load Balancing: Monitors and Pools Write
- Waiting Rooms Write

## Example

```yaml
- name: Manage Load balancing
  hosts: localhost
  connection: local
  gather_facts: false
  vars:
    cloudflare_account_id: Example Bank
    cloudflare_zone_id: example.com
    load_balancing_monitors:
      - description: https-health
        type: https
        method: GET
        path: /healthz
        expected_codes: '200'
        interval: 60
        header:
          Host:
            - www.example.com
    load_balancing_pools:
      - name: sydney
        monitor: https-health
        minimum_origins: 1
        check_regions:
          - OC
        origins:
          - name: syd-web-1
            address: 192.0.2.11
            enabled: true
            weight: 1
          - name: syd-web-2
            address: 192.0.2.12
            enabled: true
            weight: 1
    load_balancing_load_balancers:
      - zone_id: example.com
        name: www.example.com
        proxied: true
        steering_policy: "off"
        default_pools:
          - sydney
          - melbourne
        fallback_pool: melbourne
        session_affinity: cookie
  roles:
    - talorh.cloudflare.load_balancing
```

[examples/load_balancing.yml](https://github.com/talorh/ansible-cloudflare/blob/main/examples/load_balancing.yml) has an example of everything in the table.

## Variables

| Variable | Type | What it holds | Module | Plans |
| --- | --- | --- | --- | --- |
| `load_balancing_monitors` | list | Load balancing monitors | `load_balancer_monitor` | - |
| `load_balancing_monitor_groups` | list | Load balancing monitor groups | `load_balancer_monitor_group` | Enterprise |
| `load_balancing_pools` | list | Load balancing pools | `load_balancer_pool` | - |
| `load_balancing_load_balancers` | list | Load balancers | `load_balancer` | - |
| `load_balancing_health_checks` | list | Standalone health checks | `healthcheck` | Pro, Business, Enterprise |
| `load_balancing_waiting_room_settings` | dict | Waiting room settings | `waiting_room_settings` | Business, Enterprise |
| `load_balancing_waiting_rooms` | list | Waiting rooms | `waiting_room` | Business, Enterprise |
| `load_balancing_waiting_room_events` | list | Waiting room events | `waiting_room_event` | Enterprise |
| `load_balancing_waiting_room_rules` | list | Waiting room bypass rules | `waiting_room_rules` | Enterprise |

The options of each object are the options of its module, so read them with `ansible-doc talorh.cloudflare.load_balancer_monitor`. A dash under plans means it isn't tied to one.

These say where to connect. Each falls back to a variable that all roles share:

| Variable | Falls back to | What it is |
| --- | --- | --- |
| `load_balancing_api_token` | `cloudflare_api_token` | A Cloudflare API token. |
| `load_balancing_api_base_url` | `cloudflare_api_base_url` | The address of the Cloudflare API, when it isn't the usual one. |
| `load_balancing_ca_path` | `cloudflare_ca_path` | Path to a file of CA certificates to trust. |
| `load_balancing_account_id` | `cloudflare_account_id` | The ID or name of the account. |
| `load_balancing_zone_id` | `cloudflare_zone_id` | The ID or name of the zone. |

## Good to know

- To delete something, set `state: absent` on it. Removing it from the list only makes Ansible stop managing it.
- Some objects can belong to an account or a zone. They go in the zone when `load_balancing_zone_id` is set. Put `account_id` on an object to send it to the account.
- Results are in `<variable>_result`. For example, `load_balancing_monitors_result.results[0].id` is the ID of the first object.
- Tasks that handle secrets hide their output. Set `load_balancing_hide_secrets: false` for a moment to see why one fails.
- To run one part, use its variable as a tag, such as `--tags load_balancing_monitors`.

## License

GPL-3.0-or-later

## Author

Talor Holloway (@talorh)
