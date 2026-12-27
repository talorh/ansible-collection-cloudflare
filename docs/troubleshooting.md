# Troubleshooting

Find the message, then the fix. Run again with `-vvv` to see the request that failed: every error from Cloudflare includes the method, the path, the status and a `ray_id` that Cloudflare Support can look up.

## Signing in

| Message | Cause | Fix |
| --- | --- | --- |
| `No Cloudflare credentials` | No token reached the module | Set `CLOUDFLARE_API_TOKEN`, or `cloudflare_api_token` in group vars. In Navigator, check that the variable is passed to the container |
| `Cloudflare API error 401` | The token is wrong, expired or rolled | Verify it with the `curl` command in [tokens.md](tokens.md#make-a-token) |
| `Cloudflare API error 403` | The token lacks a permission, or isn't scoped to this account or zone | Add the permission named in the module's notes: `ansible-doc talorh.cloudflare.<module>` |
| `403` only from one network | The token has client IP filtering | Add the address your run comes from |
| `account_id: found no accounts named '...'` | The name is wrong, or the token can't read the account | Use the 32-character ID, or fix the name |
| `zone_id: found 2 zones named '...'` | The token sees the zone in two accounts | Use the zone's ID |

## Finding objects

| Message | Cause | Fix |
| --- | --- | --- |
| `2 ... objects match name=...` | Two objects have the same name | Set `id` on yours, or add options to `match_on` |
| `Set id or ... so the module can tell which ... you mean` | Nothing identifies the object | Give the options it names |
| `This ... doesn't exist yet, and creating it needs: ...` | An option that is only needed for a new object is missing | Add it |
| A new object on every run | Cloudflare can't list this kind of object | Keep the returned `id` and pass it next time. The module's notes say when this applies |
| A warning that a name wasn't found, in `--check` | An earlier task in the same run creates it | Nothing. A real run creates it first |

## Changing objects

| Message | Cause | Fix |
| --- | --- | --- |
| `Cloudflare can't change ... on an existing ...` | The option is fixed once the object exists | Set `recreate: true` to delete and create it. It gets a new ID |
| `To change this ..., set ... too` | Cloudflare wants a secret again that it never returns | Add the secret from your vault |
| `Cloudflare API error 400` with a message from Cloudflare | Cloudflare refused the values | Read the message. The plan may not include the feature: each example file labels what needs a paid plan |
| `The old ... has already been deleted, and creating the new one failed` | `recreate: true` deleted the object, and Cloudflare refused the new one | Fix what the rest of the message says and run again. Nothing is there until you do |
| `records[3] (www A 192.0.2.1) has no zone` | A DNS record names no zone, and there is no `zone_id` for the rest | Set `cloudflare_zone_id` for the host, or `zone_id` on the record |
| `records[3] and records[7] are the same record` | A DNS record is listed twice | Remove one |
| `Cloudflare can't change a ... once it exists` | Cloudflare has no way to update this kind of object | Delete it with `state: absent`, then create it again |
| `There is no ... with the id ...` | The `id` in your vars points at something that was deleted | Remove `id` to create a new one |
| `changed` on every run | A value that Cloudflare stores in another form, or `update_secrets: always` | Compare `--diff` with what you wrote. If the two mean the same thing, please [open an issue](https://github.com/talorh/ansible-collection-cloudflare/issues) |
| A rule or list item disappeared | A list inside an object is the whole list | Put every rule in the variable. The option's description in `ansible-doc` says when a list works this way |

## Rate limits and timeouts

| Message | Cause | Fix |
| --- | --- | --- |
| Tasks pause for a minute or more | Cloudflare's limit of 1,200 requests in five minutes was reached, and the module is waiting | Nothing. To avoid it, see [how many requests a run makes](how-it-works.md#how-many-requests-a-run-makes) |
| `Cloudflare API error 429` | The limit was still in force after every retry | Raise `cloudflare_api_retries`, or split the run with `--limit` or `--tags` |
| `... answered with a web page, not the Cloudflare API` | A proxy, a sign-in page or a wrong `api_base_url` | Check `HTTPS_PROXY` and `cloudflare_api_base_url` |
| `Could not reach the Cloudflare API` | No route, a proxy or TLS inspection | Set `HTTPS_PROXY`. If a proxy re-signs TLS, point `cloudflare_ca_path` at its CA certificate |

## Inventory and variables

| Symptom | Cause | Fix |
| --- | --- | --- |
| `Unable to parse ... as an inventory source` and the run stops | A mistyped inventory path. The project refuses to continue with an empty inventory | Fix the path |
| A role does nothing | Its variable is empty for that host, or lives under the wrong host | `ansible-inventory --host example.com` shows what the host has |
| A baseline setting is missing on one zone | A host or group set the same variable, which replaces it | Use the `_extra` pattern in [multiple-accounts.md](multiple-accounts.md#a-baseline-with-exceptions) |
| An exported file is ignored | A file named `host_vars/example.com.yml` exists beside the folder | Keep one or the other |

## Noise that isn't a problem

| Symptom | Cause |
| --- | --- |
| `Using a mapping for 'action' is deprecated` on ansible-core 2.18 | ansible-core's own check of role variables prints it. Other versions don't |
| A mistake in one item prints the whole list of options | ansible-core prints the role's argument spec. The message is in `argument_errors`, near the top and again near the end |
| `--tags dns` still shows "Validating arguments" for other roles | ansible-core checks every role's variables before it filters by tag |

## Secrets in output

A task whose result holds a secret prints `censored` in its place. To see why one fails, set the role's `<role>_hide_secrets: false` for one run on a terminal you trust, then set it back.

## Connectors

The `cloudflared` role has its own table in its [README](../collections/ansible_collections/talorh/cloudflare/roles/cloudflared/README.md#troubleshooting).

## Still stuck

Open an issue with the task's output at `-vvv`, the module and the ansible-core version. Remove tokens and account IDs first. This project isn't supported by Cloudflare, so Cloudflare Support can't help with it.
