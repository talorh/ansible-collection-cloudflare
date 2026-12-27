# account

Accounts, members, groups, API tokens, single sign-on, notifications, shared configuration and secrets.

You describe what you want in variables, and the role creates, updates or removes it. It leaves everything you don't list alone.

## Requirements

- ansible-core 2.16 or later. Nothing else needs installing.
- A Cloudflare API token in `cloudflare_api_token` or the `CLOUDFLARE_API_TOKEN` environment variable.

The token needs the permissions for the parts you use:

- API Tokens Write
- Account API Tokens Write
- Account Security Center Insights Write
- Account Settings Write
- Billing Write
- Notifications Write
- OAuth Client Write
- Resource Sharing Read
- SSO Connector Write
- Secrets Store Write
- User Details Write

## Example

```yaml
- name: Manage Account
  hosts: localhost
  connection: local
  gather_facts: false
  vars:
    cloudflare_account_id: Example Company
    account_members:
      - email: auditor@example.com
        roles:
          - Administrator Read Only
    account_notifications:
      - name: Tunnel health
        alert_type: tunnel_health_event
        enabled: true
        mechanisms:
          email:
            - id: netops@example.com
  roles:
    - talorh.cloudflare.account
```

[examples/account.yml](https://github.com/talorh/ansible-cloudflare/blob/main/examples/account.yml) has an example of everything in the table.

## Variables

| Variable | Type | What it holds | Module | Plans |
| --- | --- | --- | --- | --- |
| `account_accounts` | list | Accounts | `account` | - |
| `account_subscriptions` | list | Account subscriptions | `account_subscription` | - |
| `account_organizations` | list | Organizations | `organization` | Enterprise |
| `account_organization_profiles` | list | Organization profiles | `organization_profile` | Enterprise |
| `account_user` | dict | User profiles | `user` | - |
| `account_user_groups` | list | User groups | `user_group` | - |
| `account_members` | list | Account members | `account_member` | - |
| `account_user_group_members` | list | User group members | `user_group_members` | - |
| `account_tokens` | list | Account API tokens | `account_token` | - |
| `account_user_tokens` | list | User API tokens | `api_token` | - |
| `account_oauth_clients` | list | OAuth clients | `oauth_client` | - |
| `account_sso_connectors` | list | Dashboard single sign-on connectors | `sso_connector` | - |
| `account_notification_webhooks` | list | Notification webhooks | `notification_policy_webhooks` | Pro, Business, Enterprise |
| `account_notifications` | list | Notification policies | `notification_policy` | - |
| `account_secrets_stores` | list | Secrets stores | `secrets_store` | - |
| `account_secrets` | list | Secrets store secrets | `secrets_store_secret` | - |
| `account_shares` | list | Resource shares | `share` | Enterprise |
| `account_share_recipients` | list | Share recipients | `share_recipient` | Enterprise |
| `account_share_resources` | list | Shared resources | `share_resource` | Enterprise |
| `account_security_insights` | dict | Security Insights scans | `security_insights_configuration` | - |

The options of each object are the options of its module, so read them with `ansible-doc talorh.cloudflare.account_member`. A dash under plans means it isn't tied to one.

These say where to connect. Each falls back to a variable that all roles share:

| Variable | Falls back to | What it is |
| --- | --- | --- |
| `account_api_token` | `cloudflare_api_token` | A Cloudflare API token. |
| `account_api_base_url` | `cloudflare_api_base_url` | The address of the Cloudflare API, when it isn't the usual one. |
| `account_ca_path` | `cloudflare_ca_path` | Path to a file of CA certificates to trust. |
| `account_account_id` | `cloudflare_account_id` | The ID or name of the account. |

## Good to know

- To delete something, set `state: absent` on it. Removing it from the list only makes Ansible stop managing it.
- Results are in `<variable>_result`. For example, `account_members_result.results[0].id` is the ID of the first object. A run that also removes something from that list leaves the removals there instead.
- Tasks that handle secrets hide their output. Set `account_hide_secrets: false` for a moment to see why one fails.
- To run one part, use its variable as a tag, such as `--tags account_members`.

## License

GPL-3.0-or-later
