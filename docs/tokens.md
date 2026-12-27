# Tokens

Ansible signs in to Cloudflare with an API token. This page covers how to make one, which permissions it needs and where to keep it.

## Which kind of token

| Kind | Starts with | Use it for |
| --- | --- | --- |
| Account API token | `cfat_` | Automation. It belongs to the account, so it keeps working when the person who made it leaves |
| User API token | `cfut_` | Trying things out as yourself |
| Global API Key | `cfk_` | Nothing here. It has all of your access and can't be scoped. A few old endpoints need it, and the modules take it as `api_key` for those |

Tokens and keys made before 2026 have no prefix and still work.

Use an account API token for anything that runs unattended. A few services don't accept them yet. Cloudflare keeps a [compatibility list](https://developers.cloudflare.com/fundamentals/api/get-started/account-owned-tokens/#compatibility-matrix).

## Make a token

These steps were checked against Cloudflare's documentation on 27 December 2026.

1. In the Cloudflare dashboard, go to **Manage account** > **Settings** > **Access management** > **Account API tokens**. For a user token, select your profile icon > **Settings** > **API credentials** > **API tokens**.
2. Select **Create token**.
3. Give it a name that says what uses it, such as `ansible-production`.
4. Choose a template or **Start from scratch**, then choose the scope: the entire account, all domains or specified domains.
5. Select an access level for each permission. The next section says which ones.
6. Set an expiry under **Token expiration**. Under **Client IP address filtering**, allow only the addresses your Ansible runs come from.
7. Select **Create token** and copy it. Cloudflare shows it once.

Check that it works. For an account token:

```bash
curl "https://api.cloudflare.com/client/v4/accounts/$ACCOUNT_ID/tokens/verify" \
  --header "Authorization: Bearer $CLOUDFLARE_API_TOKEN"
```

A user token uses `https://api.cloudflare.com/client/v4/user/tokens/verify`.

## Which permissions

Give the token what its roles need and nothing more.

- Each role's README lists the permissions for the parts you use.
- Each module lists its own under **Notes** in `ansible-doc`.
- `--check` and `export.yml` only read, so a token with **Read** on the same permissions is enough for a job that looks for drift.

A reasonable split for a team:

| Token | Permissions | Used by |
| --- | --- | --- |
| Read only | Read on everything you manage | Scheduled `--check` runs and `export.yml` |
| Zone changes | Edit on DNS, Zone Settings, WAF and the other zone permissions you use, for specified domains | The team that owns those zones |
| Account changes | Edit on the account permissions you use, such as Cloudflare Tunnel and Access | The platform team |

When a task fails with status 403, the error names the request. The module's notes say which permission that needs.

## Where to keep it

Never commit a token. Three places work.

### The environment

The starter project reads `CLOUDFLARE_API_TOKEN`. This is the simplest way on your own machine and in a pipeline that has a secret store.

```bash
export CLOUDFLARE_API_TOKEN='your-token'
```

Every module falls back to that variable, so you can also delete the `cloudflare_api_token` line from `group_vars/cloudflare.yml`.

### Ansible Vault

Use this when the token has to travel with the repository.

1. Turn `group_vars/cloudflare.yml` into a folder.

   ```bash
   mkdir group_vars/cloudflare
   git mv group_vars/cloudflare.yml group_vars/cloudflare/vars.yml
   ```

2. Create the encrypted file.

   ```bash
   ansible-vault create group_vars/cloudflare/vault.yml
   ```

   ```yaml
   vault_cloudflare_api_token: your-token
   ```

3. Point the variable at it in `group_vars/cloudflare/vars.yml`.

   ```yaml
   cloudflare_api_token: "{{ vault_cloudflare_api_token }}"
   ```

4. Run with the vault password.

   ```bash
   ansible-playbook site.yml --ask-vault-pass
   ```

In the multi-account layout, turn `group_vars/production.yml` into a folder the same way first.

Other secrets go in the same file with the same `vault_` prefix: tunnel tokens, Logpush destinations that hold credentials, identity provider client secrets. Give production and staging different vault passwords with vault IDs:

```bash
ansible-vault create --vault-id production@prompt group_vars/production/vault.yml
ansible-playbook site.yml -i inventory/production.yml --vault-id production@prompt
```

### An AAP credential

In AAP the token is a credential, and nobody who runs the job can read it. [aap.md](aap.md) has the credential type.

## Tokens for cloudflared

Servers that run Cloudflare Tunnel need a different secret: the tunnel's own token. The `tunnels` role creates the tunnel, and the `cloudflared` role installs the connector with that token.

Keep tunnel tokens in a vault as `vault_cloudflared_tunnel_tokens`, a dictionary of tunnel name and token. The [cloudflared role README](../collections/ansible_collections/talorh/cloudflare/roles/cloudflared/README.md) shows how to fetch a token and the ways to hand it to a server.

## Rotate a token

1. Create the new token with the same permissions.
2. Replace the old one in your environment, vault or AAP credential.
3. Run `ansible-playbook site.yml --check`. It must finish without a 401 or 403.
4. Delete the old token in the dashboard.

In the dashboard you can also **Roll** a token, which gives it a new secret and keeps its permissions. The old secret stops working straight away.
