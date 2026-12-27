# Security

## Report a vulnerability

Report it privately with [GitHub's private vulnerability reporting](https://github.com/talorh/ansible-cloudflare/security/advisories/new). Don't open a public issue.

Include what you found, how to reproduce it and which version you used.

This project isn't a Cloudflare product. For a vulnerability in Cloudflare itself, use [Cloudflare's own programme](https://www.cloudflare.com/disclosure/).

## What the project does to protect you

- Tokens and other secret options are marked `no_log`, and role tasks that handle secrets hide their output.
- `--diff` output shows `VALUE_HIDDEN` in place of secret values.
- Requests go only to `https://api.cloudflare.com/client/v4`, unless you set `api_base_url`. TLS certificates are always checked unless you turn that off.
- Modules don't follow redirects, so a token is never sent to another host.
- The modules use only Python's standard library. There are no third-party packages to audit.

## What you need to do

- Keep tokens out of Git. [docs/tokens.md](docs/tokens.md) shows where to keep them.
- Scope each token to the accounts, zones and permissions it needs, and set an expiry.
- Read exported vars files before you commit them. They can hold values you'd rather keep in a vault.
- Review changes to shared `group_vars` as carefully as code. They apply to every zone.
