# gateway

Cloudflare Gateway policies, lists, DNS locations, certificates and settings.

You describe what you want in variables, and the role creates, updates or removes it. It leaves everything you don't list alone.

## Requirements

- ansible-core 2.16 or later. Nothing else needs installing.
- A Cloudflare API token in `cloudflare_api_token` or the `CLOUDFLARE_API_TOKEN` environment variable.

The token needs the permissions for the parts you use:

- Cloudflare Zero Trust Secure DNS Locations Write
- Zero Trust Write

## Example

```yaml
- name: Manage Gateway
  hosts: localhost
  connection: local
  gather_facts: false
  vars:
    cloudflare_account_id: Example Bank
    gateway_lists:
      - name: Banking domains
        type: DOMAIN
        items:
          - value: bank.example.com
            description: Main bank
          - value: bank.example.net
    gateway_policies:
      - name: Block security risks
        action: block
        enabled: true
        filters:
          - dns
        traffic: any(dns.security_category[*] in {68 178 80 83 176 175 117 131 134 151 153})
        precedence: 10
        rule_settings:
          block_page_enabled: true
          block_reason: This site is a security risk
  roles:
    - talorh.cloudflare.gateway
```

[examples/gateway.yml](https://github.com/talorh/ansible-cloudflare/blob/main/examples/gateway.yml) has an example of everything in the table.

## Variables

| Variable | Type | What it holds | Module | Plans |
| --- | --- | --- | --- | --- |
| `gateway_settings` | dict | Gateway settings | `zero_trust_gateway_settings` | - |
| `gateway_logging` | dict | Gateway logging settings | `zero_trust_gateway_logging` | - |
| `gateway_lists` | list | Gateway lists | `zero_trust_list` | - |
| `gateway_dns_locations` | list | Gateway DNS locations | `zero_trust_dns_location` | - |
| `gateway_proxy_endpoints` | list | Gateway proxy endpoints | `zero_trust_gateway_proxy_endpoint` | Enterprise |
| `gateway_pac_files` | list | Gateway PAC files | `zero_trust_gateway_pacfile` | - |
| `gateway_policies` | list | Gateway policies | `zero_trust_gateway_policy` | - |

The options of each object are the options of its module, so read them with `ansible-doc talorh.cloudflare.zero_trust_list`. A dash under plans means it isn't tied to one.

These say where to connect. Each falls back to a variable that all roles share:

| Variable | Falls back to | What it is |
| --- | --- | --- |
| `gateway_api_token` | `cloudflare_api_token` | A Cloudflare API token. |
| `gateway_api_base_url` | `cloudflare_api_base_url` | The address of the Cloudflare API, when it isn't the usual one. |
| `gateway_ca_path` | `cloudflare_ca_path` | Path to a file of CA certificates to trust. |
| `gateway_account_id` | `cloudflare_account_id` | The ID or name of the account. |

## Good to know

- To delete something, set `state: absent` on it. Removing it from the list only makes Ansible stop managing it.
- Results are in `<variable>_result`. For example, `gateway_lists_result.results[0].id` is the ID of the first object.
- Tasks that handle secrets hide their output. Set `gateway_hide_secrets: false` for a moment to see why one fails.
- To run one part, use its variable as a tag, such as `--tags gateway_lists`.

## License

GPL-3.0-or-later

## Author

Talor Holloway (@talorh)
