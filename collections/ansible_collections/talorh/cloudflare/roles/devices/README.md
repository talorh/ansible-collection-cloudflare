# devices

Cloudflare One Client profiles, posture checks, managed networks and Digital Experience Monitoring.

You describe what you want in variables, and the role creates, updates or removes it. It leaves everything you don't list alone.

## Requirements

- ansible-core 2.16 or later. Nothing else needs installing.
- A Cloudflare API token in `cloudflare_api_token` or the `CLOUDFLARE_API_TOKEN` environment variable.

The token needs the permissions for the parts you use:

- Access: Device Posture Write
- Cloudflare DEX Write
- SSL and Certificates Write
- Zero Trust Write

## Example

```yaml
- name: Manage Devices
  hosts: localhost
  connection: local
  gather_facts: false
  vars:
    cloudflare_account_id: Example Company
    cloudflare_zone_id: example.com
    devices_posture_checks:
      - name: Disk encryption
        type: disk_encryption
        schedule: 15m
        match:
          - platform: windows
          - platform: mac
        input:
          require_all: true
    devices_profiles:
      - name: Contractors
        match: any(identity.groups.name[*] in {"Contractors"})
        precedence: 100
        include:
          - address: 10.20.0.0/16
            description: Sydney data centre
        switch_locked: true
  roles:
    - talorh.cloudflare.devices
```

[examples/devices.yml](https://github.com/talorh/ansible-cloudflare/blob/main/examples/devices.yml) has an example of everything in the table.

## Variables

| Variable | Type | What it holds | Module | Plans |
| --- | --- | --- | --- | --- |
| `devices_settings` | dict | Device settings | `zero_trust_device_settings` | - |
| `devices_managed_networks` | list | Managed networks | `zero_trust_device_managed_networks` | - |
| `devices_posture_integrations` | list | Device posture integrations | `zero_trust_device_posture_integration` | - |
| `devices_posture_checks` | list | Device posture checks | `zero_trust_device_posture_rule` | - |
| `devices_ip_profiles` | list | Device address profiles | `zero_trust_device_ip_profile` | - |
| `devices_default_profile` | dict | The default device profile | `zero_trust_device_default_profile` | - |
| `devices_default_local_domains` | dict | The default local domain list | `zero_trust_device_default_profile_local_domain_fallback` | - |
| `devices_client_certificates` | dict | Client certificates for devices | `zero_trust_device_default_profile_certificates` | Enterprise |
| `devices_profiles` | list | Device profiles | `zero_trust_device_custom_profile` | - |
| `devices_profile_local_domains` | list | The local domain list of a device profile | `zero_trust_device_custom_profile_local_domain_fallback` | - |
| `devices_deployment_groups` | list | Client version groups | `zero_trust_device_deployment_groups` | - |
| `devices_dex_rules` | list | Digital Experience Monitoring rules | `zero_trust_dex_rule` | - |
| `devices_dex_tests` | list | Digital Experience Monitoring tests | `zero_trust_dex_test` | - |

The options of each object are the options of its module, so read them with `ansible-doc talorh.cloudflare.zero_trust_device_posture_rule`. A dash under plans means it isn't tied to one.

These say where to connect. Each falls back to a variable that all roles share:

| Variable | Falls back to | What it is |
| --- | --- | --- |
| `devices_api_token` | `cloudflare_api_token` | A Cloudflare API token. |
| `devices_api_base_url` | `cloudflare_api_base_url` | The address of the Cloudflare API, when it isn't the usual one. |
| `devices_ca_path` | `cloudflare_ca_path` | Path to a file of CA certificates to trust. |
| `devices_account_id` | `cloudflare_account_id` | The ID or name of the account. |
| `devices_zone_id` | `cloudflare_zone_id` | The ID or name of the zone. |

## Good to know

- To delete something, set `state: absent` on it. Removing it from the list only makes Ansible stop managing it.
- An object can have its own `zone_id`, so one list can cover several zones.
- Results are in `<variable>_result`. For example, `devices_posture_checks_result.results[0].id` is the ID of the first object. A run that also removes something from that list leaves the removals there instead.
- Tasks that handle secrets hide their output. Set `devices_hide_secrets: false` for a moment to see why one fails.
- To run one part, use its variable as a tag, such as `--tags devices_posture_checks`.

## License

GPL-3.0-or-later
