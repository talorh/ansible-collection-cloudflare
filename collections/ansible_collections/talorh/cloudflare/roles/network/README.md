# network

Magic Transit, Cloudflare WAN, Network Flow, address maps, bring your own IP and Spectrum.

You describe what you want in variables, and the role creates, updates or removes it. It leaves everything you don't list alone.

## Requirements

- ansible-core 2.16 or later. Nothing else needs installing.
- A Cloudflare API token in `cloudflare_api_token` or the `CLOUDFLARE_API_TOKEN` environment variable.

The token needs the permissions for the parts you use:

- Address Maps Write
- DLS: Write
- IP Prefixes: Write
- Magic Network Monitoring Config Write
- Magic Transit Write
- Magic WAN Write
- Zone Settings Write

## Example

```yaml
- name: Manage Network services
  hosts: localhost
  connection: local
  gather_facts: false
  vars:
    cloudflare_account_id: Example Company
    cloudflare_zone_id: example.com
    network_gre_tunnels:
      - name: syd-gre-1
        description: Sydney data centre
        cloudflare_gre_endpoint: 203.0.113.1
        customer_gre_endpoint: 198.51.100.1
        interface_address: 10.213.0.9/31
        mtu: 1476
        ttl: 64
        health_check:
          enabled: true
          rate: mid
          type: request
    network_static_routes:
      - prefix: 10.20.0.0/16
        nexthop: 10.213.0.8
        priority: 100
        description: Sydney
  roles:
    - talorh.cloudflare.network
```

[examples/network.yml](https://github.com/talorh/ansible-cloudflare/blob/main/examples/network.yml) has an example of everything in the table.

## Variables

| Variable | Type | What it holds | Module | Plans |
| --- | --- | --- | --- | --- |
| `network_bgp_filter_profiles` | list | BGP filter profiles | `magic_wan_bgp_filter_profile` | Enterprise |
| `network_gre_tunnels` | list | GRE tunnels | `magic_wan_gre_tunnel` | Enterprise |
| `network_ipsec_tunnels` | list | IPsec tunnels | `magic_wan_ipsec_tunnel` | Enterprise |
| `network_static_routes` | list | Static routes | `magic_wan_static_route` | Enterprise |
| `network_appliances` | list | Cloudflare One Appliances | `magic_transit_connector` | Enterprise |
| `network_sites` | list | Cloudflare WAN sites | `magic_transit_site` | Enterprise |
| `network_site_wans` | list | Site WANs | `magic_transit_site_wan` | Enterprise |
| `network_site_lans` | list | Site LANs | `magic_transit_site_lan` | Enterprise |
| `network_site_policies` | list | Site network policies | `magic_transit_site_acl` | Enterprise |
| `network_cloudflare_one_sites` | list | Cloudflare One sites | `magic_transit_cf1_site` | Enterprise |
| `network_flow_configuration` | dict | Network Flow configuration | `magic_network_monitoring_configuration` | - |
| `network_flow_rules` | list | Network Flow rules | `magic_network_monitoring_rule` | - |
| `network_ip_prefixes` | list | Bring your own IP prefixes | `byo_ip_prefix` | Enterprise |
| `network_regional_prefixes` | list | Regional Services prefix bindings | `dls_prefix_binding` | Enterprise |
| `network_address_maps` | list | Address maps | `address_map` | Enterprise |
| `network_spectrum_applications` | list | Spectrum applications | `spectrum_application` | Pro, Business, Enterprise |

The options of each object are the options of its module, so read them with `ansible-doc talorh.cloudflare.magic_wan_gre_tunnel`. A dash under plans means it isn't tied to one.

These say where to connect. Each falls back to a variable that all roles share:

| Variable | Falls back to | What it is |
| --- | --- | --- |
| `network_api_token` | `cloudflare_api_token` | A Cloudflare API token. |
| `network_api_base_url` | `cloudflare_api_base_url` | The address of the Cloudflare API, when it isn't the usual one. |
| `network_ca_path` | `cloudflare_ca_path` | Path to a file of CA certificates to trust. |
| `network_account_id` | `cloudflare_account_id` | The ID or name of the account. |
| `network_zone_id` | `cloudflare_zone_id` | The ID or name of the zone. |

## Good to know

- To delete something, set `state: absent` on it. Removing it from the list only makes Ansible stop managing it.
- An object can have its own `zone_id`, so one list can cover several zones.
- Results are in `<variable>_result`. For example, `network_gre_tunnels_result.results[0].id` is the ID of the first object. A run that also removes something from that list leaves the removals there instead.
- Tasks that handle secrets hide their output. Set `network_hide_secrets: false` for a moment to see why one fails.
- To run one part, use its variable as a tag, such as `--tags network_gre_tunnels`.

## License

GPL-3.0-or-later
