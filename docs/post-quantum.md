# Post-quantum cryptography

This project turns on post-quantum cryptography (PQC) wherever Cloudflare offers a setting for it. This page lists each connection, what the project sets, and what can't be post-quantum yet.

Cloudflare's side was checked against its documentation on 27 December 2026. It changes often: [PQC in Cloudflare products](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-cloudflare-products/) has the current state.

## Two things to protect

| Part | What it stops | Algorithm Cloudflare uses |
| --- | --- | --- |
| Key agreement | Someone recording traffic today and decrypting it once quantum computers can | `X25519MLKEM768`, a hybrid of X25519 and ML-KEM |
| Signatures | Someone with a quantum computer pretending to be a server or client | ML-DSA |

Key agreement is the urgent one, and it only exists in TLS 1.3.

## What the project sets

| Connection | Default here | Where | What you still have to do |
| --- | --- | --- | --- |
| Visitor to Cloudflare | Minimum TLS 1.3 | `zone_settings` in the starter `host_vars` and the multi-account baseline | Nothing. Cloudflare offers hybrid key agreement to every TLS 1.3 visitor. Old clients that can't use TLS 1.3 are refused |
| Cloudflare to your origin, key agreement | Automatic key exchange on | `tls_origin_key_exchange` | Make your origin offer `X25519MLKEM768`, for example with OpenSSL 3.5 or later |
| Cloudflare to your origin, hybrid only | On for the `strict_zones` group of the multi-account example | `tls_origin_compliance_modes` with `pqh` | Check every origin first. One that only offers classical key exchange fails with error 525 |
| Cloudflare to your origin, signatures | The example certificates for Authenticated Origin Pulls and the origin trust store are ML-DSA-44 | `examples/tls.yml`, `examples/files/origin-pull.pem`, `api-pull.pem` and `internal-ca.pem` | Create your own with OpenSSL 3.5 or later. Keys must be in the seed-only form |
| Tunnel connector to Cloudflare | `post_quantum: true` for every tunnel | `cloudflared_tunnel_defaults` in the `cloudflared` role | Allow QUIC (UDP 7844) out. With cloudflared 2026.12.2 or later this also checks Cloudflare's ML-DSA-44 certificate, which is in beta and needs `api.cftunnel.com` on port 443 |
| Device to Cloudflare | `tunnel_protocol: masque` in the example device profiles | `devices_default_profile`, `devices_profiles` | Keep the Cloudflare One Client current. WireGuard has no post-quantum key agreement |
| Hostnames on R2 and for SaaS customers | Minimum TLS 1.3 in the examples | `storage_r2_custom_domains`, `tls_custom_hostnames` | Nothing |

The Logpush examples send `ClientTLSKeyExchangeGroup` and `OriginTLSKeyExchangeGroup`, so your logs show which connections really used `X25519MLKEM768`.

## Check an origin

```bash
openssl s_client -connect 192.0.2.1:443 -servername origin.example.com -groups X25519MLKEM768 </dev/null | grep -i 'negotiated\|group'
```

This needs OpenSSL 3.5 or later on your machine. A handshake failure means the origin doesn't offer the hybrid group yet.

## Make an ML-DSA certificate

For Authenticated Origin Pulls or the origin trust store:

```bash
openssl genpkey -algorithm mldsa44 -provparam ml-dsa.output_formats=seed-only -out origin-pull.key
openssl req -new -x509 -key origin-pull.key -out origin-pull.pem -days 3650 -subj "/CN=origin-pull"
```

Keep the key in a vault. Cloudflare refuses a key in the expanded form.

## What can't be post-quantum yet

| What | Why | What the project uses |
| --- | --- | --- |
| Certificates that visitors see: custom, origin CA, client and mTLS certificates | Cloudflare and browsers don't accept post-quantum signatures here yet. Cloudflare plans to use Merkle Tree Certificates | ECDSA P-256 in the examples. The origin CA example asks for `origin-ecc` |
| DNSSEC | Cloudflare signs with ECDSA P-256. There is no setting | Nothing to set |
| SSH host keys and short-lived certificates in Access for Infrastructure | Not available yet. The SSH key agreement is already post-quantum | Nothing to set |
| IPsec signatures | Not available yet. Key agreement is post-quantum when your device offers ML-KEM in IKEv2 | Nothing to set |
| Downloading cloudflared | The download and its package keys rest on today's web certificates | A pinned SHA-256 for each release |
| The API token | It is a shared secret, which quantum computers don't break. It is only as safe as the TLS connection that carries it | See below |

## The connection from Ansible to Cloudflare

The modules call `api.cloudflare.com` with Python's TLS library, and Cloudflare's API offers hybrid key agreement. Whether your run uses it depends on the OpenSSL that Python was built with:

```bash
python3 -c "import ssl; print(ssl.OPENSSL_VERSION)"
```

| OpenSSL | Key agreement to the API |
| --- | --- |
| 3.5 or later | `X25519MLKEM768`, by default |
| Earlier | Classical. Update the control node or use a newer execution environment image |

The modules don't choose TLS groups themselves, so they use whatever the platform's policy allows. Run the same command inside your execution environment to check AAP.

## If you need an exception

Lower a setting for the one zone or hostname that needs it, not in the baseline. For example, a hostname with clients that can't use TLS 1.3:

```yaml
tls_hostname_settings:
  - hostname: legacy.example.com
    setting_id: min_tls_version
    value: "1.2"
```

Write down why in a comment beside it, and remove it when the clients are gone.
