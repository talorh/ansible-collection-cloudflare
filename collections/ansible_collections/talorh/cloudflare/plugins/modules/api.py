#!/usr/bin/python
# GNU General Public License v3.0+ (https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import annotations

DOCUMENTATION = r"""
module: api
short_description: Call the Cloudflare API directly
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Sends one request to the Cloudflare API, for the few things that have no module.
  - Use another module where there is one. This one can't tell whether a change is needed.
extends_documentation_fragment:
  - talorh.cloudflare.auth
options:
  path:
    description:
      - The path of the request, as U(https://developers.cloudflare.com/api/) shows it.
      - It can contain C({account_id}) and C({zone_id}), which the module fills in from O(account_id) and O(zone_id).
    type: str
    required: true
  method:
    description:
      - The kind of request.
    type: str
    choices: [GET, POST, PUT, PATCH, DELETE]
    default: GET
  account_id:
    description:
      - The ID or name of the account, for a path that contains C({account_id}).
      - If you leave it out, the module uses the E(CLOUDFLARE_ACCOUNT_ID) environment variable.
    type: str
  zone_id:
    description:
      - The ID or name of the zone, for a path that contains C({zone_id}).
      - If you leave it out, the module uses the E(CLOUDFLARE_ZONE_ID) environment variable.
    type: str
  query:
    description:
      - Query parameters.
    type: dict
    default: {}
  body:
    description:
      - What to send. The module turns it into JSON.
    type: raw
  all_pages:
    description:
      - Whether to read every page of a list, and return all of them together in RV(result).
      - Only for O(method=GET).
    type: bool
    default: false
attributes:
  check_mode:
    description: Runs a request that only reads, and says what it would send for any other.
    details: A V(GET) request runs as usual. Any other request is skipped and reported as a change.
    support: partial
  diff_mode:
    description: The module doesn't know what a request changes, so it can't show the difference.
    support: none
  idempotent:
    description: Every request except a V(GET) is sent each time, and reported as a change.
    support: none
notes:
  - The module can't know which values are secret. Set C(no_log=true) on a task that sends or reads one.
seealso:
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: List the zones in an account
  talorh.cloudflare.api:
    path: /zones
    query:
      account.name: Example Company
    all_pages: true
  register: zones

- name: Purge two files from the cache
  talorh.cloudflare.api:
    method: POST
    path: /zones/{zone_id}/purge_cache
    zone_id: example.com
    body:
      files:
        - https://www.example.com/app.css
        - https://www.example.com/app.js

# A request is sent every time, so read first and only write when something is missing.
- name: Read the account's custom nameservers
  talorh.cloudflare.api:
    path: /accounts/{account_id}/custom_ns
    account_id: Example Company
  register: nameservers

- name: Add one when it isn't there
  talorh.cloudflare.api:
    method: POST
    path: /accounts/{account_id}/custom_ns
    account_id: Example Company
    body:
      ns_name: ns1.example.com
      ns_set: 1
  when: "'ns1.example.com' not in nameservers.result | map(attribute='ns_name')"
"""

RETURN = r"""
result:
  description:
    - The result from Cloudflare's reply.
    - Not set in check mode for a request that would change something.
  returned: success
  type: raw
  sample:
    id: 023e105f4ecef8ad9ca31a8372d0c353
result_info:
  description:
    - How many items and pages the list has.
  returned: when Cloudflare returns it, unless O(all_pages=true)
  type: dict
  sample:
    page: 1
    per_page: 50
    total_count: 2
messages:
  description:
    - Notes from Cloudflare about the request.
  returned: when there are any
  type: list
  elements: raw
"""

import re
import traceback

from ansible.module_utils.basic import AnsibleModule

from ansible_collections.talorh.cloudflare.plugins.module_utils.client import (
    CloudflareClient,
    CloudflareError,
    auth_argument_spec,
)
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    HOLE,
    SCOPES,
    Resource,
    ResourceError,
    scope_argument_spec,
    unexpected,
)

UNSAFE_PATH = re.compile(r"(^|/)\.\.?(/|$)|[?#\x00-\x20\x7f]")

ARGUMENT_SPEC = dict(
    dict(
        path=dict(type="str", required=True),
        method=dict(type="str", choices=["GET", "POST", "PUT", "PATCH", "DELETE"], default="GET"),
        query=dict(type="dict", default={}),
        body=dict(type="raw"),
        all_pages=dict(type="bool", default=False),
    ),
    **dict(scope_argument_spec("account_id", required=False), **scope_argument_spec("zone_id", required=False)),
)


def send(params, check_mode, client=None):
    """Send the request and return the module's result."""
    client = client or CloudflareClient.from_params(params)
    template = "/" + params["path"].lstrip("/")
    if UNSAFE_PATH.search(template):
        raise ResourceError("path can't contain .., ?, # or control characters. Put query parameters in query.")
    needed = HOLE.findall(template)
    unknown = [n for n in needed if n not in SCOPES]
    if unknown:
        raise ResourceError("path can only contain {account_id} and {zone_id}, not {%s}." % unknown[0])
    if params["all_pages"] and params["method"] != "GET":
        raise ResourceError("all_pages only works with method=GET.")
    request = Resource(client, {"name": "request"}, dict((n, params[n]) for n in needed))
    request.resolve_scopes()
    path = request.path(template)
    if params["method"] != "GET" and check_mode:
        return dict(changed=True)
    if params["all_pages"]:
        return dict(changed=False, result=list(client.paginate(path, params["query"])))
    reply = client.request(params["method"], path, query=params["query"], body=params["body"])
    result = dict(changed=params["method"] != "GET", result=reply)
    if isinstance(reply, dict) and "result" in reply:
        result["result"] = reply["result"]
        result.update((k, reply[k]) for k in ("result_info", "messages") if reply.get(k))
    return result


def main():
    module = AnsibleModule(argument_spec=dict(auth_argument_spec(), **ARGUMENT_SPEC), supports_check_mode=True)
    try:
        result = send(module.params, module.check_mode)
    except ResourceError as error:
        module.fail_json(msg=str(error))
    except CloudflareError as error:
        module.fail_json(msg=error.message, **error.as_result())
    except Exception as error:  # a reply in a shape nobody expected
        module.fail_json(msg=unexpected(error), exception=traceback.format_exc())
    module.exit_json(**result)


if __name__ == "__main__":
    main()
