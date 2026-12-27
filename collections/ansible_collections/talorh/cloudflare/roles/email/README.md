# email

Email Routing, Email Sending and Email security.

You describe what you want in variables, and the role creates, updates or removes it. It leaves everything you don't list alone.

## Requirements

- ansible-core 2.16 or later. Nothing else needs installing.
- A Cloudflare API token in `cloudflare_api_token` or the `CLOUDFLARE_API_TOKEN` environment variable.

The token needs the permissions for the parts you use:

- Cloud Email Security: Write
- Email Routing Addresses Write
- Email Routing Rules Write
- Email Sending Write
- Zone Settings Write

## Example

```yaml
- name: Manage Email
  hosts: localhost
  connection: local
  gather_facts: false
  vars:
    cloudflare_account_id: Example Bank
    cloudflare_zone_id: example.com
    email_routing:
      zone_id: example.com
    email_routing_rules:
      - name: support
        enabled: true
        matchers:
          - type: literal
            field: to
            value: support@example.com
        actions:
          - type: forward
            value:
              - servicedesk@example.net
  roles:
    - talorh.cloudflare.email
```

[examples/email.yml](https://github.com/talorh/ansible-cloudflare/blob/main/examples/email.yml) has an example of everything in the table.

## Variables

| Variable | Type | What it holds | Module | Plans |
| --- | --- | --- | --- | --- |
| `email_routing` | dict | Email Routing | `email_routing_dns` | - |
| `email_routing_settings` | dict | Email Routing settings | `email_routing_settings` | - |
| `email_routing_addresses` | list | Email Routing destination addresses | `email_routing_address` | - |
| `email_routing_rules` | list | Email Routing rules | `email_routing_rule` | - |
| `email_routing_catch_all` | dict | The Email Routing catch-all rule | `email_routing_catch_all` | - |
| `email_sending_domains` | list | Email Sending domains | `email_sending_subdomain` | - |
| `email_security_domains` | list | Email security domains | `email_security_domain` | Enterprise |
| `email_security_allow_policies` | list | Email security allow policies | `email_security_allow_policy` | Enterprise |
| `email_security_blocked_senders` | list | Email security blocked senders | `email_security_block_sender` | Enterprise |
| `email_security_trusted_domains` | list | Email security trusted domains | `email_security_trusted_domains` | Enterprise |
| `email_security_impersonation_registry` | list | The Email security impersonation registry | `email_security_impersonation_registry` | Enterprise |

The options of each object are the options of its module, so read them with `ansible-doc talorh.cloudflare.email_routing_dns`. A dash under plans means it isn't tied to one.

These say where to connect. Each falls back to a variable that all roles share:

| Variable | Falls back to | What it is |
| --- | --- | --- |
| `email_api_token` | `cloudflare_api_token` | A Cloudflare API token. |
| `email_api_base_url` | `cloudflare_api_base_url` | The address of the Cloudflare API, when it isn't the usual one. |
| `email_ca_path` | `cloudflare_ca_path` | Path to a file of CA certificates to trust. |
| `email_account_id` | `cloudflare_account_id` | The ID or name of the account. |
| `email_zone_id` | `cloudflare_zone_id` | The ID or name of the zone. |

## Good to know

- To delete something, set `state: absent` on it. Removing it from the list only makes Ansible stop managing it.
- An object can have its own `zone_id`, so one list can cover several zones.
- Results are in `<variable>_result`. For example, `email_routing_rules_result.results[0].id` is the ID of the first object.
- Tasks that handle secrets hide their output. Set `email_hide_secrets: false` for a moment to see why one fails.
- To run one part, use its variable as a tag, such as `--tags email_routing`.

## License

GPL-3.0-or-later

## Author

Talor Holloway (@talorh)
