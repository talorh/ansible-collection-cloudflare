# security

WAF and other rulesets, custom lists, IP access rules, bots, API Shield, Turnstile, client-side security and threat intelligence.

You describe what you want in variables, and the role creates, updates or removes it. It leaves everything you don't list alone.

## Requirements

- ansible-core 2.16 or later. Nothing else needs installing.
- A Cloudflare API token in `cloudflare_api_token` or the `CLOUDFLARE_API_TOKEN` environment variable.

The token needs the permissions for the parts you use:

- Account API Gateway
- Account API Gateway Read
- Account Filter Lists Edit
- Account Firewall Access Rules Write
- Account Rulesets Write
- Account WAF Write
- Bot Management Write
- Cache Settings Write
- Cloudforce One Write
- Config Settings Write
- Domain API Gateway
- Domain API Gateway Read
- Dynamic URL Redirects Write
- Firewall Services Write
- HTTP DDoS Managed Ruleset Write
- Origin Write
- Page Rules Write
- Page Shield Write
- Precursor Write
- Transform Rules Write
- Turnstile Sites Write
- Zone Settings Write
- Zone WAF Write

## Example

```yaml
- name: Manage Security
  hosts: localhost
  connection: local
  gather_facts: false
  vars:
    cloudflare_account_id: Example Company
    cloudflare_zone_id: example.com
    security_rulesets:
      - zone_id: example.com
        phase: http_request_firewall_custom
        rules:
          - ref: sign_in_geo
            description: Sign in from Australia and New Zealand only
            expression: (http.request.uri.path eq "/login" and not ip.src.country in {"AU" "NZ"})
            action: block
    security_turnstile_widgets:
      - name: Sign-up form
        mode: managed
        domains:
          - example.com
  roles:
    - talorh.cloudflare.security
```

[examples/security.yml](https://github.com/talorh/ansible-cloudflare/blob/main/examples/security.yml) has an example of everything in the table.

## Variables

| Variable | Type | What it holds | Module | Plans |
| --- | --- | --- | --- | --- |
| `security_lists` | list | Custom lists | `list` | - |
| `security_list_items` | list | Custom list items | `list_item` | - |
| `security_field_extractors` | list | Field extractors | `field_extractor` | Enterprise |
| `security_leaked_credentials` | dict | Leaked credentials detection | `leaked_credential_check` | - |
| `security_leaked_credentials_locations` | list | Leaked credentials detection locations | `leaked_credential_check_rule` | Enterprise |
| `security_upload_scanning` | dict | Malicious upload scanning | `content_scanning` | Enterprise |
| `security_upload_scanning_locations` | list | Malicious upload scanning locations | `content_scanning_expression` | Enterprise |
| `security_ai` | dict | AI Security for Apps | `ai_security` | Enterprise |
| `security_ai_topics` | dict | AI Security custom topics | `ai_security_custom_topics` | Enterprise |
| `security_bots` | dict | Bot settings | `bot_management` | - |
| `security_precursor` | dict | Precursor | `precursor` | - |
| `security_payload_logging_key` | dict | WAF payload logging keys | `waf_payload_logging_key` | Enterprise |
| `security_rulesets` | list | Rulesets | `ruleset` | - |
| `security_monetization_rules` | dict | AI crawler payment rules | `monetization_rules` | - |
| `security_ip_access_rules` | list | IP Access rules | `access_rule` | - |
| `security_zone_lockdowns` | list | Zone lockdown rules | `zone_lockdown` | Pro, Business, Enterprise |
| `security_user_agent_rules` | list | User Agent Blocking rules | `user_agent_blocking_rule` | - |
| `security_page_rules` | list | Page Rules | `page_rule` | - |
| `security_client_side_rules` | list | Client-side security rules | `page_shield_policy` | Enterprise |
| `security_turnstile_widgets` | list | Turnstile widgets | `turnstile_widget` | - |
| `security_security_txt` | dict | Security.txt files | `security_txt` | - |
| `security_api_session_identifiers` | dict | API Shield session identifiers | `api_shield` | Enterprise |
| `security_api_endpoints` | list | API Shield endpoints | `api_shield_operation` | Enterprise |
| `security_api_discovered_endpoints` | list | Discovered API endpoints | `api_shield_discovery_operation` | Enterprise |
| `security_api_schemas` | list | API schemas | `schema_validation_schemas` | - |
| `security_api_schema_settings` | dict | API schema validation settings | `schema_validation_settings` | - |
| `security_api_endpoint_settings` | list | Schema validation settings of an API endpoint | `schema_validation_operation_settings` | - |
| `security_jwt_configurations` | list | JWT validation configurations | `token_validation_config` | Enterprise |
| `security_jwt_rules` | list | JWT validation rules | `token_validation_rules` | Enterprise |
| `security_scanner_credential_sets` | list | Vulnerability scanner credential sets | `vulnerability_scanner_credential_set` | Enterprise |
| `security_scanner_credentials` | list | Vulnerability scanner credentials | `vulnerability_scanner_credential` | Enterprise |
| `security_scanner_targets` | list | Vulnerability scanner targets | `vulnerability_scanner_target_environment` | Enterprise |
| `security_cloudforce_one_requests` | list | Cloudforce One requests | `cloudforce_one_request` | Enterprise |
| `security_cloudforce_one_messages` | list | Cloudforce One request messages | `cloudforce_one_request_message` | Enterprise |
| `security_cloudforce_one_priorities` | list | Cloudforce One priority intelligence requirements | `cloudforce_one_request_priority` | Enterprise |

The options of each object are the options of its module, so read them with `ansible-doc talorh.cloudflare.ruleset`. A dash under plans means it isn't tied to one.

These say where to connect. Each falls back to a variable that all roles share:

| Variable | Falls back to | What it is |
| --- | --- | --- |
| `security_api_token` | `cloudflare_api_token` | A Cloudflare API token. |
| `security_api_base_url` | `cloudflare_api_base_url` | The address of the Cloudflare API, when it isn't the usual one. |
| `security_ca_path` | `cloudflare_ca_path` | Path to a file of CA certificates to trust. |
| `security_account_id` | `cloudflare_account_id` | The ID or name of the account. |
| `security_zone_id` | `cloudflare_zone_id` | The ID or name of the zone. |

## Good to know

- To delete something, set `state: absent` on it. Removing it from the list only makes Ansible stop managing it.
- Some objects can belong to an account or a zone. They go in the zone when `security_zone_id` is set. Put `account_id` on an object to send it to the account.
- Results are in `<variable>_result`. For example, `security_rulesets_result.results[0].id` is the ID of the first object. A run that also removes something from that list leaves the removals there instead.
- Tasks that handle secrets hide their output. Set `security_hide_secrets: false` for a moment to see why one fails.
- To run one part, use its variable as a tag, such as `--tags security_rulesets`.

## License

GPL-3.0-or-later
