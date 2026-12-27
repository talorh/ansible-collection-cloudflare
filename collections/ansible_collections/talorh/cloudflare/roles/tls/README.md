# tls

Edge, custom, origin and client certificates, and the TLS settings of hostnames.

You describe what you want in variables, and the role creates, updates or removes it. It leaves everything you don't list alone.

## Requirements

- ansible-core 2.16 or later. Nothing else needs installing.
- A Cloudflare API token in `cloudflare_api_token` or the `CLOUDFLARE_API_TOKEN` environment variable.

The token needs the permissions for the parts you use:

- Account: SSL and Certificates Write
- SSL and Certificates Write
- Zone Settings Write

## Example

```yaml
- name: Manage SSL/TLS
  hosts: localhost
  connection: local
  gather_facts: false
  vars:
    cloudflare_account_id: Example Company
    cloudflare_zone_id: example.com
    tls_certificates:
      - type: advanced
        hosts:
          - example.com
          - '*.example.com'
          - '*.api.example.com'
        certificate_authority: google
        validation_method: txt
        validity_days: 90
    tls_origin_certificates:
      - csr: '{{ lookup(''ansible.builtin.file'', ''files/origin.csr'') }}'
        hostnames:
          - example.com
          - '*.example.com'
        request_type: origin-rsa
        requested_validity: 365
  roles:
    - talorh.cloudflare.tls
```

[examples/tls.yml](https://github.com/talorh/ansible-cloudflare/blob/main/examples/tls.yml) has an example of everything in the table.

## Variables

| Variable | Type | What it holds | Module | Plans |
| --- | --- | --- | --- | --- |
| `tls_universal_ssl` | dict | Universal SSL | `universal_ssl_setting` | - |
| `tls_total_tls` | dict | Total TLS | `total_tls` | - |
| `tls_origin_trust_stores` | list | Custom origin trust stores | `custom_origin_trust_store` | - |
| `tls_signing_requests` | list | Certificate signing requests | `custom_csr` | Enterprise |
| `tls_certificates` | list | Advanced certificates | `certificate_pack` | - |
| `tls_custom_certificates` | list | Custom certificates | `custom_ssl` | Business, Enterprise |
| `tls_keyless_certificates` | list | Keyless SSL certificates | `keyless_certificate` | Enterprise |
| `tls_origin_certificates` | list | Origin CA certificates | `origin_ca_certificate` | - |
| `tls_mtls_certificates` | list | MTLS certificates | `mtls_certificate` | - |
| `tls_mtls_hostnames` | dict | Hostnames that ask for client certificates | `certificate_authorities_hostname_associations` | - |
| `tls_client_certificates` | list | Client certificates | `client_certificate` | - |
| `tls_origin_pull_certificates` | list | Zone certificates for Authenticated Origin Pulls | `authenticated_origin_pulls_certificate` | - |
| `tls_origin_pulls` | dict | Zone-level Authenticated Origin Pulls | `authenticated_origin_pulls_settings` | - |
| `tls_origin_pull_hostname_certificates` | list | Hostname certificates for Authenticated Origin Pulls | `authenticated_origin_pulls_hostname_certificate` | - |
| `tls_origin_pull_hostnames` | list | Hostname-level Authenticated Origin Pulls | `authenticated_origin_pulls` | - |
| `tls_fallback_origin` | dict | Fallback origins for custom hostnames | `custom_hostname_fallback_origin` | - |
| `tls_custom_hostnames` | list | Custom hostnames | `custom_hostname` | - |
| `tls_hostname_settings` | list | TLS settings of a hostname | `hostname_tls_setting` | - |
| `tls_origin_compliance_modes` | dict | Origin TLS compliance modes | `origin_tls_compliance_modes` | - |
| `tls_origin_key_exchange` | dict | Automatic origin key exchange | `zone_auto_origin_tls_kex` | - |
| `tls_transparency_alerts` | dict | Certificate Transparency alerts | `ct_alerting` | - |

The options of each object are the options of its module, so read them with `ansible-doc talorh.cloudflare.certificate_pack`. A dash under plans means it isn't tied to one.

These say where to connect. Each falls back to a variable that all roles share:

| Variable | Falls back to | What it is |
| --- | --- | --- |
| `tls_api_token` | `cloudflare_api_token` | A Cloudflare API token. |
| `tls_api_base_url` | `cloudflare_api_base_url` | The address of the Cloudflare API, when it isn't the usual one. |
| `tls_ca_path` | `cloudflare_ca_path` | Path to a file of CA certificates to trust. |
| `tls_account_id` | `cloudflare_account_id` | The ID or name of the account. |
| `tls_zone_id` | `cloudflare_zone_id` | The ID or name of the zone. |

## Good to know

- To delete something, set `state: absent` on it. Removing it from the list only makes Ansible stop managing it.
- Some objects can belong to an account or a zone. They go in the zone when `tls_zone_id` is set. Put `account_id` on an object to send it to the account.
- Results are in `<variable>_result`. For example, `tls_certificates_result.results[0].id` is the ID of the first object. A run that also removes something from that list leaves the removals there instead.
- Tasks that handle secrets hide their output. Set `tls_hide_secrets: false` for a moment to see why one fails.
- To run one part, use its variable as a tag, such as `--tags tls_certificates`.

## License

GPL-3.0-or-later
