# Ansible Navigator

`ansible-navigator` runs the playbooks inside an execution environment, the same way AAP does. Use it to check that a change works in your platform's image before it reaches AAP.

## Run it

```bash
export CLOUDFLARE_API_TOKEN='your-token'
ansible-navigator run site.yml --check --diff
ansible-navigator run site.yml --limit example.com
ansible-navigator run export.yml --limit example.com
```

The settings are in `ansible-navigator.yml` at the top of the project:

| Setting | Value | Why |
| --- | --- | --- |
| `execution-environment.image` | `ghcr.io/ansible-community/community-ee-minimal:2.22.1-1` | A public image with ansible-core and nothing else. Replace it with your platform's `ee-minimal` or `ee-supported` |
| `execution-environment.environment-variables.pass` | `CLOUDFLARE_API_TOKEN` | Hands the token to the container without writing it down |
| `mode` | `stdout` | Prints like `ansible-playbook`. Use `interactive` to browse results |
| `playbook-artifact.enable` | `false` | Artifacts record task results. Turn them on only where that is acceptable |

Navigator mounts the project into the container, so the collection in `collections/` and your vars files are all there.

## Good to know

- `--penv` on the command line replaces the `pass` list in the settings file. To pass another variable, name both: `--penv CLOUDFLARE_API_TOKEN --penv HTTPS_PROXY`.
- Put values with spaces in a vars file. `-e` with a space in the value is split before it reaches the container.
- The multi-account example reads one variable for each account. Add them to the `pass` list.
- Connectors on Windows servers need `ansible.windows` in the image. The Linux connector role and everything that talks to Cloudflare's API need nothing extra.

## Read the documentation in the image

```bash
ansible-navigator doc talorh.cloudflare.dns_record
ansible-navigator collections
```
