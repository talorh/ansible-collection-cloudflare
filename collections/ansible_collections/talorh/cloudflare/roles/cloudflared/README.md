# cloudflared

Installs cloudflared and runs any number of Cloudflare Tunnels on Linux and Windows hosts. Each tunnel runs as its own locked-down service, `cloudflared-<name>`.

The other roles in this collection talk to the Cloudflare API from your control node. This one runs on your servers.

A tunnel makes outbound connections only, so your firewall needs no inbound rule. There are two kinds:

- **Remotely managed:** you give the role a token. Hostnames and routes are set in Cloudflare, with the `tunnels` role or the dashboard.
- **Locally managed:** you give the role a credentials file and `ingress` rules, and it writes them to `config.yml`.

## Requirements

| Where | Needs |
| --- | --- |
| Control node or AAP | ansible-core 2.16 or later. For Windows hosts, also the `ansible.windows` collection and `pywinrm` |
| Linux hosts | A supported distribution, systemd 249 or later, Python 3 and `become`. Fedora also needs `python3-libdnf5` |
| Windows hosts | Build 17763 or later, and WinRM over HTTPS (5986) |
| Cloudflare | A token for each remotely managed tunnel, or credentials JSON for each locally managed one |

| Platform | Versions |
| --- | --- |
| Debian | 12, 13 |
| Ubuntu | 22.04, 24.04, 26.04 |
| RHEL, Rocky Linux, AlmaLinux, CentOS Stream | 9, 10 |
| Fedora | 43, 44, 45 |
| Windows | Server 2019+, Windows 10 1809+ |

Architectures: Linux x86_64, aarch64, armv7l, armv6l, i386/i686; Windows x86_64, i386, arm64
(runs the x64 build under emulation).

Hosts must reach:

| Destination | Port | When |
| --- | --- | --- |
| `region1.v2.argotunnel.com`, `region2.v2.argotunnel.com` | TCP and UDP 7844 | Always |
| `us-region1.v2.argotunnel.com`, `us-region2.v2.argotunnel.com` | TCP and UDP 7844 | `region: us` |
| `pkg.cloudflare.com` or your mirror | TCP 443 | Package install, unless `cloudflared_package_source: host` |
| `github.com`, `*.githubusercontent.com` | TCP 443 | Binary install, and always on Windows |

See Cloudflare's [firewall guide](https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/configure-tunnels/tunnel-with-firewall/)
for SNI-filtering firewalls.

## Example

This creates a tunnel in Cloudflare and runs it on your servers. The token goes straight from one to the other, so you never have to copy it.

```yaml
- name: Create the tunnel and get its token
  hosts: localhost
  connection: local
  gather_facts: false
  tasks:
    - name: Create the tunnel
      talorh.cloudflare.zero_trust_tunnel_cloudflared:
        account_id: Example Company
        name: sydney-dc1
        config_src: cloudflare
        include_token: true
      register: tunnel
      no_log: true

- name: Run the tunnel on two servers
  hosts: tunnel_servers
  become: true
  gather_facts: false
  vars:
    cloudflared_tunnels:
      - name: sydney-dc1
    cloudflared_tunnel_tokens:
      sydney-dc1: "{{ hostvars['localhost'].tunnel.resource.token }}"
  roles:
    - talorh.cloudflare.cloudflared
```

If you already have a token, encrypt it and put the result in `group_vars`:

```bash
ansible-vault encrypt_string --stdin-name cloudflared_tunnel_tokens
# Type {"sydney-dc1": "<token>"} and press Ctrl-D twice
```

- **One tunnel on several hosts:** give each host the same token. Each host is a replica.
- **Several tunnels on one host:** list them all. Each gets its own service, configuration, secret and metrics port.
- **Services on other machines:** point an ingress rule or a private route at their address. They don't need cloudflared.

To check a tunnel on Linux, run `systemctl status cloudflared-<name>` or `curl -fsS http://127.0.0.1:20241/ready`. On Windows, run `Get-Service cloudflared-*`.

## More tunnel settings

```yaml
cloudflared_tunnel_defaults:
  loglevel: warn

cloudflared_tunnels:
  - name: example-com                 # remotely managed, token from cloudflared_tunnel_tokens

  - name: intranet                    # locally managed, credentials from cloudflared_tunnel_credentials
    tunnel_id: 11111111-2222-4333-8444-555555555555
    ingress:
      - hostname: wiki.intranet.example.net
        service: http://127.0.0.1:8080
      - service: http_status:404      # last rule must match everything

  - name: example-org
    protocol: http2
    post_quantum: false               # post-quantum needs QUIC
    metrics: 127.0.0.1:20250
    extra_config:                     # any cloudflared config key, merged last
      retries: 10

  - name: paused
    enabled: false                    # keep files, stop the service

  - name: old-site
    state: absent                     # stop the service and remove its files
```

A tunnel without `metrics` gets `cloudflared_metrics_base_port` plus its position in the list,
so reordering the list moves ports.

To restart replicas one at a time, set `serial: 1` on the play.

## Common tasks

| To | Do |
| --- | --- |
| Rotate a token | Re-encrypt `cloudflared_tunnel_tokens` and run. The service restarts |
| Remove tunnels dropped from the list | `cloudflared_purge_unmanaged_tunnels: true`. Only touches services this role created |
| Replace `cloudflared service install` | Add the same token as a tunnel and set `cloudflared_remove_legacy_service: true`. Expect a short gap |
| Upgrade cloudflared | Run again. With `cloudflared_version: latest` each run installs the newest release |
| Hold a release | Set `cloudflared_version` to an exact release. Cloudflare only supports releases less than a year older than the newest. With the package method this needs Satellite or a mirror, as Cloudflare's repository only keeps the newest. With Satellite you can instead keep `latest` and hold the release in the content view |
| Install from Satellite | Sync Cloudflare's repository into a Satellite product with Cloudflare's signing key attached, then set `cloudflared_package_source: host`. Add `cloudflared_package_enablerepo` if the repository is off by default |
| Push config only | `--tags cloudflared.tunnels` |
| Remove everything | `-e cloudflared_state=absent`, with the same `cloudflared_install_method` as the install |

Removing a tunnel from hosts leaves it in Cloudflare. Delete it there separately.

## Troubleshooting

Start with `journalctl -u cloudflared-<name>`, or `logs\cloudflared.log` on Windows.

| Symptom | Fix |
| --- | --- |
| "well-formed token" check fails | Paste the full token. It must be base64 JSON with `a`, `t` and `s` keys |
| "protocol http2, which cannot carry post-quantum" | Set `post_quantum: false` on that tunnel, or use `quic`/`auto` |
| Service start times out, or `/ready` fails | Open TCP and UDP 7844 to the edge. TCP only: `protocol: http2`, `post_quantum: false`. Slow links: raise `cloudflared_verify_retries` |
| "Unauthorized" or "Failed to get tunnel" | Wrong, revoked or truncated token, or credentials for another tunnel |
| UDP buffer or ICMP proxy warnings | Keep `cloudflared_sysctl_manage` on. In a container, set the sysctls on the host |
| apt "Conflicting values set for option Signed-By" | Remove the duplicate `.list` file for the Cloudflare repository |
| "Two or more tunnels share a metrics address" | Give each tunnel its own `metrics` port |
| "No SHA-256 is known for ..." | Set `cloudflared_binary_checksum` |
| dnf fails on Fedora | Install `python3-libdnf5` |

## Security

- **Secrets:** `!vault` values or an AAP credential, never plaintext in git. Every task that touches a
  secret uses `no_log`.
- **No secrets in the environment or argv**, because cloudflared logs its environment. On Linux
  the secret is a `root:root 0600` file loaded with `LoadCredential=`. The service only gets a
  path. On Windows only SYSTEM, Administrators and the tunnel's service SID can read it.
- **Linux service:** runs as the `cloudflared` system user with no capabilities, a read-only
  OS, private `/tmp` and devices, and a `@system-service` syscall filter. `systemd-analyze
  security` scores it 1.3; Molecule fails above 2.0. See `templates/cloudflared.service.j2`.
- **Windows service:** `LocalService` with a per-service SID and only `SeChangeNotifyPrivilege`.
  The config directory doesn't inherit ACLs, belongs to Administrators, and is refused when it is a
  link. Access that someone gave themselves on a directory that existed before the first run is
  not removed, so check `icacls` on a host that wasn't freshly built. Each version installs as a new
  `cloudflared-<version>.exe`, so upgrades never replace a running binary.
- **Downloads:** repository keys are checked by SHA-256, and on RPM also by fingerprint.
  Binaries are checked against a SHA-256 pinned in the role. For newer releases the role asks
  the GitHub API, which only catches a broken download; set an exact `cloudflared_version` and
  `cloudflared_binary_checksum` if that matters.
- **Installing from Satellite (`cloudflared_package_source: host`):** the role can't check the
  repository key itself, so on Red Hat family hosts it fails before installing unless dnf checks
  package signatures (`gpgcheck`) for every repository that offers cloudflared. apt checks the
  repository's signature unless the source is marked `trusted=yes`; the role doesn't check for
  that.
- `--no-autoupdate` is always set.

## Variables

`ansible-doc -t role talorh.cloudflare.cloudflared` shows these too.

| Variable | Default | Description |
| --- | --- | --- |
| `cloudflared_state` | `present` | `absent` removes everything the role manages |
| `cloudflared_install_method` | `package` | `package` (Cloudflare's apt/dnf repository) or `binary`. Windows always uses the binary |
| `cloudflared_version` | `latest` | `latest` or an exact release such as `2026.12.0`. For the binary, `latest` is looked up on GitHub from the controller |
| `cloudflared_package_source` | `cloudflare` | `cloudflare` adds Cloudflare's repository (or the mirror below). `host` installs from repositories the host already has, such as Satellite, and removes Cloudflare's. Not used by the binary method or on Windows |
| `cloudflared_package_enablerepo` | `[]` | Repository IDs or globs to enable for the install. dnf with `host` only |
| `cloudflared_repo_base_url` | `https://pkg.cloudflare.com` | Cloudflare's repository, or a mirror with the same layout |
| `cloudflared_repo_gpg_fingerprint` | `CC94B39C77AE7342A68B89628A682D308D4E5E73` | RPM signing key fingerprint |
| `cloudflared_repo_apt_key_checksum` | `sha256:1bd95f4082b320d541bee351560fc2765aa9f9cd8efa4c9e32135e63f252721d` | Checksum of `cloudflare-main.gpg` |
| `cloudflared_repo_rpm_key_checksum` | `sha256:13cd7aecdf37b445eb5135e967c7913c7fd66f3bd7408a97630e2db257b86281` | Checksum of `cloudflare-ascii-pubkey.gpg` |
| `cloudflared_binary_base_url` | `https://github.com/cloudflare/cloudflared/releases/download` | Release binary URL |
| `cloudflared_binary_checksum` | `""` | SHA-256 of the asset. Empty uses the pinned value, then the GitHub lookup |
| `cloudflared_binary_checksum_lookup` | `true` | Ask the GitHub API which release is newest, and for checksums the role doesn't pin |
| `cloudflared_user` | `cloudflared` | Linux account the tunnels run as |
| `cloudflared_group` | `cloudflared` | Linux group the tunnels run as |
| `cloudflared_config_dir` | `/etc/cloudflared` | Linux config directory, one subdirectory per tunnel |
| `cloudflared_tunnels` | `[]` | Tunnels to manage. See [Tunnel keys](#tunnel-keys) |
| `cloudflared_tunnel_tokens` | `{}` | Tokens keyed by tunnel name, dict or JSON string |
| `cloudflared_tunnel_credentials` | `{}` | Credentials JSON keyed by tunnel name, dict or JSON string |
| `cloudflared_tunnel_defaults` | `{protocol: auto, loglevel: info, edge_ip_version: auto, grace_period: 30s, post_quantum: true}` | Settings every tunnel inherits |
| `cloudflared_metrics_base_port` | `20241` | First port for tunnels without `metrics` |
| `cloudflared_purge_unmanaged_tunnels` | `false` | Remove role-created tunnels no longer listed |
| `cloudflared_remove_legacy_service` | `false` | Remove the `cloudflared service install` service and update timer |
| `cloudflared_service_wait` | `true` | Linux: wait for systemd to report each tunnel connected |
| `cloudflared_verify_ready` | `true` | Poll each enabled tunnel's `/ready` |
| `cloudflared_verify_retries` | `30` | `/ready` polls before failing |
| `cloudflared_verify_delay` | `2` | Seconds between polls |
| `cloudflared_systemd_timeout_start_sec` | `60` | Seconds to wait for the first edge connection |
| `cloudflared_systemd_timeout_stop_sec` | `45` | Seconds to wait for a clean stop. Keep above the grace period |
| `cloudflared_systemd_restart_sec` | `5` | Seconds between restarts after a failure |
| `cloudflared_systemd_limit_nofile` | `65536` | Open file limit per tunnel |
| `cloudflared_log_to_file` | `false` | Also log to `/var/log/cloudflared/<name>` |
| `cloudflared_sysctl_manage` | `true` | Manage the kernel settings below, in `/etc/sysctl.d/90-cloudflared.conf` |
| `cloudflared_udp_buffer_size` | `7500000` | Minimum `net.core.rmem_max`/`wmem_max`. Larger values are kept |
| `cloudflared_icmp_proxy` | `true` | Add the `cloudflared` group to `net.ipv4.ping_group_range` |
| `cloudflared_sysctl_apply` | `auto` | Apply now: `true`, `false` or `auto` (skips containers) |
| `cloudflared_windows_install_dir` | `C:\Program Files\cloudflared` | Versioned executables |
| `cloudflared_windows_config_dir` | `C:\ProgramData\cloudflared` | One subdirectory per tunnel |
| `cloudflared_windows_service_account` | `NT AUTHORITY\LocalService` | Service account |
| `cloudflared_windows_service_privileges` | `[SeChangeNotifyPrivilege]` | The only privileges each service keeps |
| `cloudflared_windows_start_mode` | `delayed` | `auto`, `delayed` or `manual` |

### Tunnel keys

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| `name` | str | required | Service name suffix. Lower-case letters, digits, `.`, `-`, `_`; at most 63 characters; unique |
| `state` | str | `present` | `present` or `absent` |
| `enabled` | bool | `true` | `false` stops and disables the service, keeping its files |
| `token` | str | from `cloudflared_tunnel_tokens` | Remotely managed token. Must be `!vault` |
| `tunnel_id` | str | `TunnelID` from the credentials | Locally managed tunnel UUID |
| `credentials` | raw | from `cloudflared_tunnel_credentials` | Credentials JSON, dict or string |
| `ingress` | list of dict | none | Locally managed ingress rules. The last must match everything |
| `origin_request` | dict | none | Default `originRequest` for every rule |
| `metrics` | str | `127.0.0.1:<base port + index>` | Metrics and `/ready` address |
| `protocol` | str | `auto` | `auto`, `quic` or `http2` |
| `loglevel` | str | `info` | `debug`, `info`, `warn`, `error` or `fatal` |
| `edge_ip_version` | str | `auto` | `auto`, `"4"` or `"6"` |
| `region` | str | global | For example `us` |
| `grace_period` | str | `30s` | Drain time on shutdown |
| `post_quantum` | bool | `true` | Require post-quantum key agreement. Needs QUIC |
| `tags` | dict | none | Tags reported with the connector |
| `extra_config` | dict | none | Further `config.yml` settings, merged last |

`protocol` through `post_quantum` default from `cloudflared_tunnel_defaults`.

### Tags

| Tag | Covers |
| --- | --- |
| `cloudflared` | Everything |
| `cloudflared.install` | Repository, package or binary, service account |
| `cloudflared.sysctl` | Kernel settings (Linux) |
| `cloudflared.service` | Retiring the `cloudflared service install` service |
| `cloudflared.configure` | Top-level config directory and its ACL |
| `cloudflared.tunnels` | Per-tunnel config, secrets and services, absent tunnels, purge |
| `cloudflared.verify` | `/ready` checks |
| `cloudflared.remove` | Removal when `cloudflared_state: absent` |
| `install`, `configure`, `deploy` | Grouped by phase |

Facts, platform checks and validation run with any of these tags. With a tag of another role, this role does nothing.

## Licence

This role is MIT, unlike the rest of the collection. See [LICENSE](https://github.com/talorh/ansible-collection-cloudflare/blob/main/collections/ansible_collections/talorh/cloudflare/roles/cloudflared/LICENSE).

cloudflared itself is Apache 2.0, from [cloudflare/cloudflared](https://github.com/cloudflare/cloudflared). The role downloads it to each host. This collection doesn't contain it.
