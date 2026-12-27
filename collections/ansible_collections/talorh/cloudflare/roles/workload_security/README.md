# workload_security

Policies for the API requests that your servers and pipelines send to cloud providers.

You describe what you want in variables, and the role creates, updates or removes it. It leaves everything you don't list alone.

## Requirements

- ansible-core 2.16 or later. Nothing else needs installing.
- A Cloudflare API token in `cloudflare_api_token` or the `CLOUDFLARE_API_TOKEN` environment variable.

The token needs the permissions for the parts you use:

- Cloud Workload Security Write

## Example

```yaml
- name: Manage Cloud Workload Security
  hosts: localhost
  connection: local
  gather_facts: false
  vars:
    cloudflare_account_id: Example Company
    workload_security_domain_lists:
      - name: cloud-apis
        default_action: BLOCK
        entries:
          - domain: .amazonaws.com
            action: ALLOW
          - domain: api.cloudflare.com
            action: ALLOW
    workload_security_policies:
      - name: r2-no-public-access
        filter: application.name == "Cloudflare" and application.service == "r2" and application.operation ==
          "r2-put-bucket-public-policy"
        entrypoint: valid
        rego_source: |
          package policy.r2_no_public_access

          default valid := false

          valid if {
            input.http.request.body.enabled == false
          }
  roles:
    - talorh.cloudflare.workload_security
```

[examples/workload_security.yml](https://github.com/talorh/ansible-cloudflare/blob/main/examples/workload_security.yml) has an example of everything in the table.

## Variables

| Variable | Type | What it holds | Module | Plans |
| --- | --- | --- | --- | --- |
| `workload_security_credentials` | list | Cloud Workload Security credentials | `zero_trust_cws_basic_auth_credential` | - |
| `workload_security_passwords` | list | Cloud Workload Security passwords | `zero_trust_cws_basic_auth_secret` | - |
| `workload_security_domain_lists` | list | Cloud Workload Security domain lists | `zero_trust_cws_domain_acl` | - |
| `workload_security_rego_modules` | list | Cloud Workload Security Rego modules | `zero_trust_cws_rego_module` | - |
| `workload_security_rego_metadata` | list | Cloud Workload Security metadata | `zero_trust_cws_rego_metadata` | - |
| `workload_security_workloads` | list | Cloud Workload Security workloads | `zero_trust_cws_workload` | - |
| `workload_security_policies` | list | Cloud Workload Security policies | `zero_trust_cws_policy` | - |
| `workload_security_policy_sets` | list | Cloud Workload Security policy sets | `zero_trust_cws_policy_set` | - |
| `workload_security_deployments` | list | Cloud Workload Security deployments | `zero_trust_cws_deployment` | - |
| `workload_security_tenant_structures` | list | Cloud Workload Security tenant structures | `zero_trust_cws_tenant_structure` | - |
| `workload_security_tenant_structure_nodes` | list | Cloud Workload Security tenant structure nodes | `zero_trust_cws_tenant_structure_node` | - |

The options of each object are the options of its module, so read them with `ansible-doc talorh.cloudflare.zero_trust_cws_domain_acl`. A dash under plans means it isn't tied to one.

These say where to connect. Each falls back to a variable that all roles share:

| Variable | Falls back to | What it is |
| --- | --- | --- |
| `workload_security_api_token` | `cloudflare_api_token` | A Cloudflare API token. |
| `workload_security_api_base_url` | `cloudflare_api_base_url` | The address of the Cloudflare API, when it isn't the usual one. |
| `workload_security_ca_path` | `cloudflare_ca_path` | Path to a file of CA certificates to trust. |
| `workload_security_account_id` | `cloudflare_account_id` | The ID or name of the account. |

## Good to know

- To delete something, set `state: absent` on it. Removing it from the list only makes Ansible stop managing it.
- Results are in `<variable>_result`. For example, `workload_security_domain_lists_result.results[0].id` is the ID of the first object. A run that also removes something from that list leaves the removals there instead.
- Tasks that handle secrets hide their output. Set `workload_security_hide_secrets: false` for a moment to see why one fails.
- To run one part, use its variable as a tag, such as `--tags workload_security_domain_lists`.

## License

GPL-3.0-or-later
