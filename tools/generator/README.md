# The generator

`cfgen` writes the resource modules, the roles, the example vars files and the coverage page. It reads three things:

| Input | What it gives |
| --- | --- |
| The source of Cloudflare's resource definitions, which `make inputs` downloads | Which resources exist, their options and which API calls create, read, update and delete each one |
| Cloudflare's OpenAPI schema | Descriptions, types, limits, plans and token permissions |
| `catalog/`, `descriptions.yml`, `roles.yml`, `references.yml` and `coverage.yml` here | Everything a person has to decide |

The Makefile at the top of the repository pins the versions and runs it:

```bash
make inputs      # download the resource definitions, the Go SDK and the schema into .cache/
make facts       # read the Go sources into .cache/facts.json
make generate    # write the files
```

`make generate` stops and lists the problems when the inputs and the catalogue disagree. Nothing is written until they are fixed.

## How it fits together

| Step | Code | Does |
| --- | --- | --- |
| Extract | `extract/main.go` | Parses the downloaded sources. It builds and runs nothing |
| Define | `cfgen/define.py`, `calls.py`, `openapi.py` | Works out each resource's fields and its API paths |
| Apply | `cfgen/apply.py`, `catalog.py` | Lays the catalogue entry over what was worked out |
| Link | `cfgen/references.py` | Finds options that take another object's ID, so they can take its name |
| Render | `cfgen/render.py`, `bulk.py`, `registry.py` | Writes each module, `dns_records` and the registry that `resource_info` reads |
| Roles | `cfgen/roles.py` | Writes each role, its Molecule scenario and its example vars file |
| Coverage | `cfgen/coverage.py` | Writes `docs/coverage.md` and checks it against the schema |

## A catalogue entry

One file for each area, which is also the role. Each entry is one resource, under the name its module gets.

```yaml
dns_record:
  title: DNS records            # used in "Manage Cloudflare DNS records"
  singular: DNS record
  about: Creates, updates and deletes DNS records in a zone.
  docs: dns/manage-dns-records/ # page on developers.cloudflare.com
  match: [name, type, content]  # the options that identify an existing object
  required: [name, type]        # needed to create one
  options:
    name: {description: "The name of the record.", nocase: true}
  examples:
    - name: Send www through Cloudflare to a web server
      options: {name: www.example.com, type: A, content: 192.0.2.10, proxied: true}
```

| Key | Meaning |
| --- | --- |
| `match` | Options that identify an object when `id` isn't given. Get this wrong and a module changes the wrong object, so the unit tests check every one |
| `query` | Options that Cloudflare can filter its list by, to save reading every page |
| `options` | Changes to single options: wording, and how to compare values. `plugins/module_utils/fields.py` lists the comparison keys, such as `nocase`, `unordered` and `secret` |
| `handler` | A class in `plugins/module_utils` for a resource that needs its own code |
| `plans`, `permissions` | Used when the schema is wrong or silent |
| `exclude` | The reason a resource has no module. It appears on the coverage page |
| `examples` | Become the module's EXAMPLES, the role's example vars file and its Molecule test. They have to work as a set, because people copy them together. `hint` adds a comment for what a reader can't guess, such as what a number stands for. `existing: true` keeps one out of the set |
| `complete_list` | The list has everything about each object, so an export doesn't read them one by one |
| `sensitive` | Secrets that Cloudflare makes and returns, which the output has to hide |

Other files:

| File | Holds |
| --- | --- |
| `roles.yml` | The variable each resource gets in its role, and the order the role applies them in |
| `references.yml` | Which options hold the ID of which other resource |
| `coverage.yml` | Products that have no module, for the coverage page |
| `descriptions.yml` | What an option means, when none of Cloudflare's sources says |

## After a change

Run `make generate units roles`. Read the diff of at least one generated module before you commit.
