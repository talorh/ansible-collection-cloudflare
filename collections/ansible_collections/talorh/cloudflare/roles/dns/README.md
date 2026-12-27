# dns

DNS records, DNSSEC, zone and account DNS settings, internal DNS views, DNS Firewall and secondary DNS.

You describe what you want in variables, and the role creates, updates or removes it. It leaves everything you don't list alone.

## Requirements

- ansible-core 2.16 or later. Nothing else needs installing.
- A Cloudflare API token in `cloudflare_api_token` or the `CLOUDFLARE_API_TOKEN` environment variable.

The token needs the permissions for the parts you use:

- Account DNS Settings Write
- Account Settings Write
- DNS Firewall Write
- DNS View Write
- DNS Write
- Zone DNS Settings Write

## Example

```yaml
- name: Manage DNS
  hosts: localhost
  connection: local
  gather_facts: false
  vars:
    cloudflare_account_id: Example Company
    cloudflare_zone_id: example.com
    dns_records:
      - name: www.example.com
        type: A
        content: 192.0.2.10
        ttl: 1
        proxied: true
        comment: Public website
    dns_dnssec:
      status: active
  roles:
    - talorh.cloudflare.dns
```

[examples/dns.yml](https://github.com/talorh/ansible-cloudflare/blob/main/examples/dns.yml) has an example of everything in the table.

## Variables

| Variable | Type | What it holds | Module | Plans |
| --- | --- | --- | --- | --- |
| `dns_account_settings` | dict | Account DNS settings | `account_dns_settings` | - |
| `dns_internal_views` | list | Internal DNS views | `account_dns_settings_internal_view` | Enterprise |
| `dns_settings` | dict | Zone DNS settings | `zone_dns_settings` | - |
| `dns_records` | list | DNS records | `dns_record` | - |
| `dns_dnssec` | dict | DNSSEC | `zone_dnssec` | - |
| `dns_firewalls` | list | DNS Firewall clusters | `dns_firewall` | Enterprise |
| `dns_transfer_tsigs` | list | TSIG keys | `dns_zone_transfers_tsig` | Enterprise |
| `dns_transfer_acls` | list | Secondary DNS access lists | `dns_zone_transfers_acl` | Enterprise |
| `dns_transfer_peers` | list | Secondary DNS peers | `dns_zone_transfers_peer` | Enterprise |
| `dns_transfer_incoming` | dict | Incoming zone transfers | `dns_zone_transfers_incoming` | Enterprise |
| `dns_transfer_outgoing` | dict | Outgoing zone transfers | `dns_zone_transfers_outgoing` | Enterprise |

The options of each object are the options of its module, so read them with `ansible-doc talorh.cloudflare.dns_record`. A dash under plans means it isn't tied to one.

These say where to connect. Each falls back to a variable that all roles share:

| Variable | Falls back to | What it is |
| --- | --- | --- |
| `dns_api_token` | `cloudflare_api_token` | A Cloudflare API token. |
| `dns_api_base_url` | `cloudflare_api_base_url` | The address of the Cloudflare API, when it isn't the usual one. |
| `dns_ca_path` | `cloudflare_ca_path` | Path to a file of CA certificates to trust. |
| `dns_account_id` | `cloudflare_account_id` | The ID or name of the account. |
| `dns_zone_id` | `cloudflare_zone_id` | The ID or name of the zone. |

## Good to know

- DNS records go to Cloudflare together, with the `dns_records` module. A zone with a thousand records takes a handful of requests, and a change that Cloudflare refuses changes nothing.
- To delete something, set `state: absent` on it. Removing it from the list only makes Ansible stop managing it.
- An object can have its own `zone_id`, so one list can cover several zones.
- Results are in `<variable>_result`. For example, `dns_records_result.results[0].records[0].id` is the ID of the first object. A run that also removes something from that list leaves the removals there instead.
- Tasks that handle secrets hide their output. Set `dns_hide_secrets: false` for a moment to see why one fails.
- To run one part, use its variable as a tag, such as `--tags dns_records`.

## License

GPL-3.0-or-later
