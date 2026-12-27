# access

Cloudflare Access applications, policies, groups, identity providers, service tokens and MCP portals.

You describe what you want in variables, and the role creates, updates or removes it. It leaves everything you don't list alone.

## Requirements

- ansible-core 2.16 or later. Nothing else needs installing.
- A Cloudflare API token in `cloudflare_api_token` or the `CLOUDFLARE_API_TOKEN` environment variable.

The token needs the permissions for the parts you use:

- Access: Apps and Policies Write
- Access: Custom Pages Write
- Access: Keys Write
- Access: Mutual TLS Certificates Write
- Access: Organizations, Identity Providers, and Groups Write
- Access: Service Tokens Write
- Access: Tags Write
- Zero Trust Write

## Example

```yaml
- name: Manage Access
  hosts: localhost
  connection: local
  gather_facts: false
  vars:
    cloudflare_account_id: Example Company
    cloudflare_zone_id: example.com
    access_policies:
      - name: Operations on managed laptops
        decision: allow
        include:
          - group:
              id: Operations
        require:
          - device_posture:
              integration_uid: Disk encryption
        session_duration: 8h
    access_applications:
      - name: Intranet
        type: self_hosted
        domain: intranet.example.com
        session_duration: 12h
        policies:
          - id: Operations on managed laptops
  roles:
    - talorh.cloudflare.access
```

[examples/access.yml](https://github.com/talorh/ansible-cloudflare/blob/main/examples/access.yml) has an example of everything in the table.

## Variables

| Variable | Type | What it holds | Module | Plans |
| --- | --- | --- | --- | --- |
| `access_organization` | dict | The Zero Trust organisation | `zero_trust_organization` | - |
| `access_trusted_accounts` | dict | Access trust between accounts | `zero_trust_organization_trust_settings` | Enterprise |
| `access_key_rotation` | dict | Access signing key rotation | `zero_trust_access_key_configuration` | - |
| `access_identity_providers` | list | Access identity providers | `zero_trust_access_identity_provider` | - |
| `access_custom_pages` | list | Access custom pages | `zero_trust_access_custom_page` | Enterprise |
| `access_tags` | list | Access tags | `zero_trust_access_tag` | - |
| `access_service_tokens` | list | Access service tokens | `zero_trust_access_service_token` | - |
| `access_mtls_certificates` | list | Access mTLS certificates | `zero_trust_access_mtls_certificate` | Enterprise |
| `access_mtls_hostnames` | dict | Access mTLS hostname settings | `zero_trust_access_mtls_hostname_settings` | Enterprise |
| `access_groups` | list | Access groups | `zero_trust_access_group` | - |
| `access_policies` | list | Access policies | `zero_trust_access_policy` | - |
| `access_targets` | list | Access infrastructure targets | `zero_trust_access_infrastructure_target` | - |
| `access_applications` | list | Access applications | `zero_trust_access_application` | - |
| `access_ssh_certificates` | list | Access SSH certificates | `zero_trust_access_short_lived_certificate` | - |
| `access_mcp_servers` | list | Access MCP servers | `zero_trust_access_ai_controls_mcp_server` | - |
| `access_mcp_portals` | list | Access MCP portals | `zero_trust_access_ai_controls_mcp_portal` | - |

The options of each object are the options of its module, so read them with `ansible-doc talorh.cloudflare.zero_trust_access_policy`. A dash under plans means it isn't tied to one.

These say where to connect. Each falls back to a variable that all roles share:

| Variable | Falls back to | What it is |
| --- | --- | --- |
| `access_api_token` | `cloudflare_api_token` | A Cloudflare API token. |
| `access_api_base_url` | `cloudflare_api_base_url` | The address of the Cloudflare API, when it isn't the usual one. |
| `access_ca_path` | `cloudflare_ca_path` | Path to a file of CA certificates to trust. |
| `access_account_id` | `cloudflare_account_id` | The ID or name of the account. |
| `access_zone_id` | `cloudflare_zone_id` | The ID or name of the zone. |

## Good to know

- To delete something, set `state: absent` on it. Removing it from the list only makes Ansible stop managing it.
- Some objects can belong to an account or a zone. They go in the account. Put `zone_id` on an object to send it to a zone instead.
- Results are in `<variable>_result`. For example, `access_policies_result.results[0].id` is the ID of the first object. A run that also removes something from that list leaves the removals there instead.
- Tasks that handle secrets hide their output. Set `access_hide_secrets: false` for a moment to see why one fails.
- To run one part, use its variable as a tag, such as `--tags access_policies`.

## License

GPL-3.0-or-later
