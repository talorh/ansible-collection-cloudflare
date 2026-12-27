# data_protection

Data Loss Prevention, Cloud Access Security Broker, user risk scores and the application library.

You describe what you want in variables, and the role creates, updates or removes it. It leaves everything you don't list alone.

## Requirements

- ansible-core 2.16 or later. Nothing else needs installing.
- A Cloudflare API token in `cloudflare_api_token` or the `CLOUDFLARE_API_TOKEN` environment variable.

The token needs the permissions for the parts you use:

- CASB Write
- Resource Library Write
- Zero Trust Write

## Example

```yaml
- name: Manage Data protection
  hosts: localhost
  connection: local
  gather_facts: false
  vars:
    cloudflare_account_id: Example Company
    data_protection_dlp_detections:
      - name: Employee number
        enabled: true
        pattern:
          regex: EMP-[0-9]{6}
    data_protection_dlp_profiles:
      - name: Employee data
        confidence_threshold: medium
        shared_entries:
          - enabled: true
            entry_id: Employee number
            entry_type: custom
  roles:
    - talorh.cloudflare.data_protection
```

[examples/data_protection.yml](https://github.com/talorh/ansible-cloudflare/blob/main/examples/data_protection.yml) has an example of everything in the table.

## Variables

| Variable | Type | What it holds | Module | Plans |
| --- | --- | --- | --- | --- |
| `data_protection_dlp_settings` | dict | DLP settings | `zero_trust_dlp_settings` | - |
| `data_protection_dlp_datasets` | list | DLP datasets | `zero_trust_dlp_dataset` | Enterprise |
| `data_protection_dlp_word_checks` | list | DLP word checks | `zero_trust_dlp_proximity_validator` | - |
| `data_protection_dlp_detections` | list | Custom DLP detections | `zero_trust_dlp_custom_entry` | - |
| `data_protection_dlp_predefined_detections` | list | Predefined DLP detections | `zero_trust_dlp_predefined_entry` | - |
| `data_protection_dlp_integration_detections` | list | DLP detections from other services | `zero_trust_dlp_integration_entry` | - |
| `data_protection_dlp_tag_groups` | list | DLP data tag groups | `zero_trust_dlp_data_tag_category` | - |
| `data_protection_dlp_tags` | list | DLP data tags | `zero_trust_dlp_data_tag` | - |
| `data_protection_dlp_sensitivity_schemas` | list | DLP sensitivity schemas | `zero_trust_dlp_sensitivity_group` | - |
| `data_protection_dlp_sensitivity_levels` | list | DLP sensitivity levels | `zero_trust_dlp_sensitivity_level` | - |
| `data_protection_dlp_sensitivity_orders` | list | The order of DLP sensitivity levels | `zero_trust_dlp_sensitivity_level_order` | - |
| `data_protection_dlp_data_classes` | list | DLP data classes | `zero_trust_dlp_data_class` | - |
| `data_protection_dlp_profiles` | list | Custom DLP profiles | `zero_trust_dlp_custom_profile` | - |
| `data_protection_dlp_predefined_profiles` | list | Predefined DLP profiles | `zero_trust_dlp_predefined_profile` | - |
| `data_protection_casb_integrations` | list | CASB integrations | `zero_trust_casb_integration` | Enterprise |
| `data_protection_casb_finding_types` | list | Custom CASB finding types | `zero_trust_casb_finding_type` | Enterprise |
| `data_protection_casb_webhooks` | list | CASB webhooks | `zero_trust_casb_webhook` | Enterprise |
| `data_protection_casb_policies` | list | CASB policies | `zero_trust_casb_policy` | Enterprise |
| `data_protection_risk_behaviours` | dict | Risk behaviours | `zero_trust_risk_behavior` | Enterprise |
| `data_protection_risk_score_integrations` | list | Risk score sharing | `zero_trust_risk_scoring_integration` | Enterprise |
| `data_protection_applications` | list | Applications in the application library | `zero_trust_resource_library_application` | - |

The options of each object are the options of its module, so read them with `ansible-doc talorh.cloudflare.zero_trust_dlp_custom_entry`. A dash under plans means it isn't tied to one.

These say where to connect. Each falls back to a variable that all roles share:

| Variable | Falls back to | What it is |
| --- | --- | --- |
| `data_protection_api_token` | `cloudflare_api_token` | A Cloudflare API token. |
| `data_protection_api_base_url` | `cloudflare_api_base_url` | The address of the Cloudflare API, when it isn't the usual one. |
| `data_protection_ca_path` | `cloudflare_ca_path` | Path to a file of CA certificates to trust. |
| `data_protection_account_id` | `cloudflare_account_id` | The ID or name of the account. |

## Good to know

- To delete something, set `state: absent` on it. Removing it from the list only makes Ansible stop managing it.
- Results are in `<variable>_result`. For example, `data_protection_dlp_detections_result.results[0].id` is the ID of the first object. A run that also removes something from that list leaves the removals there instead.
- Tasks that handle secrets hide their output. Set `data_protection_hide_secrets: false` for a moment to see why one fails.
- To run one part, use its variable as a tag, such as `--tags data_protection_dlp_detections`.

## License

GPL-3.0-or-later
