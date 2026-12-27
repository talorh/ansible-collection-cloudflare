# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later

from __future__ import annotations


class ModuleDocFragment:
    """Options for signing in to the Cloudflare API."""

    DOCUMENTATION = r"""
options:
  api_token:
    description:
      - A Cloudflare API token.
      - If you leave it out, the module uses the E(CLOUDFLARE_API_TOKEN) environment variable.
      - Use a token rather than O(api_key), because you can limit what a token can do.
    type: str
  api_key:
    description:
      - A Global API Key. It has full access to everything its user can reach.
      - Only a few endpoints that don't accept tokens need it. Set O(api_email) as well.
      - If you leave it out, the module uses the E(CLOUDFLARE_API_KEY) environment variable.
      - Ignored when O(api_token) is set.
    type: str
  api_email:
    description:
      - The email address of the user who owns O(api_key).
      - If you leave it out, the module uses the E(CLOUDFLARE_EMAIL) environment variable.
    type: str
  api_base_url:
    description:
      - The address of the Cloudflare API.
      - If you leave it out, the module uses the E(CLOUDFLARE_BASE_URL) environment variable, then the default.
    type: str
    default: https://api.cloudflare.com/client/v4
  api_timeout:
    description:
      - How many seconds to wait for each API reply.
    type: int
    default: 60
  api_retries:
    description:
      - How many times to retry a request that was rate limited or failed for a temporary reason.
      - The module waits for as long as Cloudflare asks before it tries again.
      - A request that creates an object is only retried when it was rate limited, so nothing is created twice.
    type: int
    default: 5
  ca_path:
    description:
      - Path to a file of CA certificates to trust, for networks that inspect TLS traffic.
    type: path
  validate_certs:
    description:
      - Whether to check the API's TLS certificate.
      - Leave this on. To trust a private CA, set O(ca_path) instead.
    type: bool
    default: true
requirements:
  - An API token from U(https://dash.cloudflare.com/profile/api-tokens) with the permissions the module needs.
notes:
  - Modules run on the control node or in an execution environment, so use C(connection=local) or C(delegate_to=localhost).
  - The module uses the standard proxy environment variables, such as E(HTTPS_PROXY).
"""
