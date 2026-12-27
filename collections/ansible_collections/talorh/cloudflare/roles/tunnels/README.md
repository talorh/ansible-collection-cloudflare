# tunnels

Cloudflare Tunnel, WARP Connector, private network routes and virtual networks.

You describe what you want in variables, and the role creates, updates or removes it. It leaves everything you don't list alone.

## Requirements

- ansible-core 2.16 or later. Nothing else needs installing.
- A Cloudflare API token in `cloudflare_api_token` or the `CLOUDFLARE_API_TOKEN` environment variable.

The token needs the permissions for the parts you use:

- Cloudflare One Connector: WARP Write
- Cloudflare Tunnel Write
- Zero Trust Write

## Example

```yaml
- name: Manage Tunnels and private networks
  hosts: localhost
  connection: local
  gather_facts: false
  vars:
    cloudflare_account_id: Example Company
    tunnels_cloudflared:
      - name: sydney-dc1
        include_token: true
    tunnels_cloudflared_configurations:
      - tunnel_id: sydney-dc1
        config:
          ingress:
            - hostname: intranet.example.com
              service: https://10.20.0.5:8443
              origin_request:
                origin_server_name: intranet.example.internal
            - service: http_status:404
    tunnels_routes:
      - network: 10.20.0.0/16
        tunnel_id: sydney-dc1
        comment: Sydney data centre
  roles:
    - talorh.cloudflare.tunnels
```

[examples/tunnels.yml](https://github.com/talorh/ansible-cloudflare/blob/main/examples/tunnels.yml) has an example of everything in the table.

## Variables

| Variable | Type | What it holds | Module | Plans |
| --- | --- | --- | --- | --- |
| `tunnels_connectivity_settings` | dict | Private network settings | `zero_trust_connectivity_settings` | - |
| `tunnels_virtual_networks` | list | Virtual networks | `zero_trust_tunnel_cloudflared_virtual_network` | - |
| `tunnels_cloudflared` | list | Cloudflare Tunnels | `zero_trust_tunnel_cloudflared` | - |
| `tunnels_cloudflared_configurations` | list | Cloudflare Tunnel settings | `zero_trust_tunnel_cloudflared_config` | - |
| `tunnels_warp_connectors` | list | WARP Connector tunnels | `zero_trust_tunnel_warp_connector` | - |
| `tunnels_warp_connector_configurations` | list | WARP Connector settings | `zero_trust_tunnel_warp_connector_config` | - |
| `tunnels_routes` | list | Private network routes | `zero_trust_tunnel_cloudflared_route` | - |
| `tunnels_hostname_routes` | list | Private hostname routes | `zero_trust_network_hostname_route` | - |
| `tunnels_device_subnets` | list | Device address ranges | `zero_trust_device_subnet` | - |

The options of each object are the options of its module, so read them with `ansible-doc talorh.cloudflare.zero_trust_tunnel_cloudflared`. A dash under plans means it isn't tied to one.

These say where to connect. Each falls back to a variable that all roles share:

| Variable | Falls back to | What it is |
| --- | --- | --- |
| `tunnels_api_token` | `cloudflare_api_token` | A Cloudflare API token. |
| `tunnels_api_base_url` | `cloudflare_api_base_url` | The address of the Cloudflare API, when it isn't the usual one. |
| `tunnels_ca_path` | `cloudflare_ca_path` | Path to a file of CA certificates to trust. |
| `tunnels_account_id` | `cloudflare_account_id` | The ID or name of the account. |

## Good to know

- To delete something, set `state: absent` on it. Removing it from the list only makes Ansible stop managing it.
- Results are in `<variable>_result`. For example, `tunnels_cloudflared_result.results[0].id` is the ID of the first object. A run that also removes something from that list leaves the removals there instead.
- Tasks that handle secrets hide their output. Set `tunnels_hide_secrets: false` for a moment to see why one fails.
- To run one part, use its variable as a tag, such as `--tags tunnels_cloudflared`.

## License

GPL-3.0-or-later
