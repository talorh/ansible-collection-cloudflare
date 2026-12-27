# media

Cloudflare Stream videos and live inputs, Cloudflare Images, Realtime and Media over QUIC.

You describe what you want in variables, and the role creates, updates or removes it. It leaves everything you don't list alone.

## Requirements

- ansible-core 2.16 or later. Nothing else needs installing.
- A Cloudflare API token in `cloudflare_api_token` or the `CLOUDFLARE_API_TOKEN` environment variable.

The token needs the permissions for the parts you use:

- Calls Write
- Images Write
- MoQ Write
- Stream Write

## Example

```yaml
- name: Manage Media
  hosts: localhost
  connection: local
  gather_facts: false
  vars:
    cloudflare_account_id: Example Company
    media_live_inputs:
      - name: Town hall
        recording:
          mode: automatic
          timeout_seconds: 30
        delete_recording_after_days: 45
    media_image_variants:
      - id: thumbnail
        options:
          fit: cover
          width: 200
          height: 200
          metadata: none
  roles:
    - talorh.cloudflare.media
```

[examples/media.yml](https://github.com/talorh/ansible-cloudflare/blob/main/examples/media.yml) has an example of everything in the table.

## Variables

| Variable | Type | What it holds | Module | Plans |
| --- | --- | --- | --- | --- |
| `media_watermarks` | list | Stream watermarks | `stream_watermark` | - |
| `media_stream_webhook` | dict | The Stream webhook | `stream_webhook` | - |
| `media_videos` | list | Stream videos | `stream` | - |
| `media_audio_tracks` | list | Stream audio tracks | `stream_audio_track` | - |
| `media_captions` | list | Stream captions | `stream_caption_language` | - |
| `media_downloads` | list | Stream downloads | `stream_download` | - |
| `media_live_inputs` | list | Stream live inputs | `stream_live_input` | - |
| `media_image_variants` | list | Image variants | `image_variant` | - |
| `media_images` | list | Images | `image` | - |
| `media_realtime_apps` | list | Realtime SFU apps | `calls_sfu_app` | - |
| `media_realtime_turn_keys` | list | Realtime TURN keys | `calls_turn_app` | - |
| `media_relays` | list | Media over QUIC relays | `moq_relay` | - |

The options of each object are the options of its module, so read them with `ansible-doc talorh.cloudflare.stream_live_input`. A dash under plans means it isn't tied to one.

These say where to connect. Each falls back to a variable that all roles share:

| Variable | Falls back to | What it is |
| --- | --- | --- |
| `media_api_token` | `cloudflare_api_token` | A Cloudflare API token. |
| `media_api_base_url` | `cloudflare_api_base_url` | The address of the Cloudflare API, when it isn't the usual one. |
| `media_ca_path` | `cloudflare_ca_path` | Path to a file of CA certificates to trust. |
| `media_account_id` | `cloudflare_account_id` | The ID or name of the account. |

## Good to know

- To delete something, set `state: absent` on it. Removing it from the list only makes Ansible stop managing it.
- Results are in `<variable>_result`. For example, `media_live_inputs_result.results[0].id` is the ID of the first object. A run that also removes something from that list leaves the removals there instead.
- Tasks that handle secrets hide their output. Set `media_hide_secrets: false` for a moment to see why one fails.
- To run one part, use its variable as a tag, such as `--tags media_live_inputs`.

## License

GPL-3.0-or-later
