# ai

AI Gateway and AI Search.

You describe what you want in variables, and the role creates, updates or removes it. It leaves everything you don't list alone.

## Requirements

- ansible-core 2.16 or later. Nothing else needs installing.
- A Cloudflare API token in `cloudflare_api_token` or the `CLOUDFLARE_API_TOKEN` environment variable.

The token needs the permissions for the parts you use:

- AI Gateway Write
- AI Search Write

## Example

```yaml
- name: Manage AI
  hosts: localhost
  connection: local
  gather_facts: false
  vars:
    cloudflare_account_id: Example Company
    ai_gateways:
      - id: customer-service
        cache_ttl: 300
        rate_limiting_interval: 60
        rate_limiting_limit: 500
        rate_limiting_technique: sliding
        authentication: true
  roles:
    - talorh.cloudflare.ai
```

[examples/ai.yml](https://github.com/talorh/ansible-cloudflare/blob/main/examples/ai.yml) has an example of everything in the table.

## Variables

| Variable | Type | What it holds | Module | Plans |
| --- | --- | --- | --- | --- |
| `ai_gateways` | list | AI gateways | `ai_gateway` | - |
| `ai_gateway_routes` | list | AI Gateway dynamic routes | `ai_gateway_dynamic_routing` | - |
| `ai_search_tokens` | list | AI Search tokens | `ai_search_token` | - |
| `ai_search_namespaces` | list | AI Search namespaces | `ai_search_namespace` | - |
| `ai_search_instances` | list | AI Search instances | `ai_search_instance` | - |

The options of each object are the options of its module, so read them with `ansible-doc talorh.cloudflare.ai_gateway`. A dash under plans means it isn't tied to one.

These say where to connect. Each falls back to a variable that all roles share:

| Variable | Falls back to | What it is |
| --- | --- | --- |
| `ai_api_token` | `cloudflare_api_token` | A Cloudflare API token. |
| `ai_api_base_url` | `cloudflare_api_base_url` | The address of the Cloudflare API, when it isn't the usual one. |
| `ai_ca_path` | `cloudflare_ca_path` | Path to a file of CA certificates to trust. |
| `ai_account_id` | `cloudflare_account_id` | The ID or name of the account. |

## Good to know

- To delete something, set `state: absent` on it. Removing it from the list only makes Ansible stop managing it.
- Results are in `<variable>_result`. For example, `ai_gateways_result.results[0].id` is the ID of the first object. A run that also removes something from that list leaves the removals there instead.
- Tasks that handle secrets hide their output. Set `ai_hide_secrets: false` for a moment to see why one fails.
- To run one part, use its variable as a tag, such as `--tags ai_gateways`.

## License

GPL-3.0-or-later
