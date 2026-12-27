# Examples

Copy what you need into `group_vars` or `host_vars`. Each file is valid on its own, and the tests apply every one of them to a stand-in for the Cloudflare API.

| File or folder | What it is |
| --- | --- |
| `<role>.yml` | An example of every kind of object the role manages, such as `dns.yml` for the `dns` role. Comments say which plan a part needs and where its options are documented |
| `files/` | Files that the examples upload, such as a Worker script and an OpenAPI schema |
| [multi-account](multi-account) | An inventory and vars for several accounts, shared baselines and two environments |

The files are generated from the same catalogue as the modules. Change them in `tools/generator/catalog`, not here.

Names, addresses and IDs are made up. Addresses come from the ranges kept for documentation, such as `192.0.2.0/24`.
