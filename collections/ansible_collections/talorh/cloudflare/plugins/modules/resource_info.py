#!/usr/bin/python
# GNU General Public License v3.0+ (https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import annotations

DOCUMENTATION = r"""
module: resource_info
short_description: Read Cloudflare objects
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Reads any kind of object that this collection has a module for.
  - Returns every object, the ones that match, or one with a given ID.
  - Can return the options that would create each object, to bring an existing account under Ansible's control.
extends_documentation_fragment:
  - talorh.cloudflare.auth
  - talorh.cloudflare.attributes.info
options:
  resource:
    description:
      - What to read. Use the name of the module that manages it, such as V(dns_record) or V(load_balancer_pool).
      - Set this or O(kinds).
    type: str
  kinds:
    description:
      - Several things to read in one task, which is much faster than a task for each. Returned in RV(kinds).
      - A kind that the token or the plan doesn't cover doesn't stop the others. Its entry says why.
      - With both O(account_id) and O(zone_id) set, something that can belong to either is read from the zone.
    type: list
    elements: str
  account_id:
    description:
      - The ID or name of the account. Set it for anything that belongs to an account.
      - If you leave out both O(account_id) and O(zone_id), the module uses the E(CLOUDFLARE_ACCOUNT_ID) and
        E(CLOUDFLARE_ZONE_ID) environment variables.
    type: str
  zone_id:
    description:
      - The ID or name of the zone. Set it for anything that belongs to a zone.
    type: str
  id:
    description:
      - Read only the object with this ID.
    type: str
  inside:
    description:
      - Which object to look inside, for something that is part of another object.
      - Use the options that the resource's own module has for this, such as C(list_id) for a V(list_item).
      - A value can be an ID or a name.
      - If you leave it out, the module looks inside all of them.
    type: dict
  match:
    description:
      - Return only the objects with these values. Use the option names of the resource's own module.
    type: dict
  details:
    description:
      - Whether to read each object on its own.
      - Some lists leave out part of each object. Reading them one by one gets everything, with one request each.
      - Always on with O(as_options=true).
    type: bool
    default: false
  as_options:
    description:
      - Whether to also return the options that would create each object, in RV(resources_options).
      - IDs of other objects become names where possible, so the options work in another account too.
      - Objects that the module couldn't tell apart by name have their C(id) too.
      - Secret values are left out, and RV(secrets) says which ones to add.
      - Also leaves out what Cloudflare provides itself, such as managed rulesets and DLP detections that are off.
    type: bool
    default: false
  include_secrets:
    description:
      - Whether RV(resources) shows the secrets that Cloudflare returns, such as the secret key of a Turnstile widget.
      - Without it they read V(VALUE_HIDDEN).
      - Set C(no_log=true) on a task that uses it.
    type: bool
    default: false
seealso:
  - module: talorh.cloudflare.api
"""

EXAMPLES = r"""
- name: Read every A record of a zone
  talorh.cloudflare.resource_info:
    resource: dns_record
    zone_id: example.com
    match:
      type: A
  register: records

- name: Show them
  ansible.builtin.debug:
    msg: "{{ records.resources | map(attribute='name') }}"

- name: Read one load balancer pool
  talorh.cloudflare.resource_info:
    resource: load_balancer_pool
    account_id: Example Company
    match:
      name: sydney

- name: Read the addresses in one list
  talorh.cloudflare.resource_info:
    resource: list_item
    account_id: Example Company
    inside:
      list_id: office_addresses

- name: Get the options that would create the Gateway policies again
  talorh.cloudflare.resource_info:
    resource: zero_trust_gateway_policy
    account_id: Example Company
    as_options: true
  register: policies

- name: Read the DNS records and the settings of a zone together
  talorh.cloudflare.resource_info:
    kinds:
      - dns_record
      - zone_setting
    zone_id: example.com
  register: zone
"""

RETURN = r"""
kinds:
  description:
    - What was read for each entry of O(kinds), in the same order.
    - Each one has its O(resource), and either RV(resources) and what goes with it or a RV(ignore:msg) that says why it
      couldn't be read.
  returned: when O(kinds) is set
  type: list
  elements: dict
  sample:
    - resource: dns_record
      resources: []
    - resource: load_balancer
      msg: "Cloudflare API error 403: Authentication error (code 10000)"
      status: 403
resources:
  description:
    - The objects, with option names in place of API names.
    - See the return values of the resource's own module for what is in each one.
  returned: when O(resource) is set
  type: list
  elements: dict
  sample:
    - id: 372e67954025e0ba6aaa6d586b9e0b59
      name: www.example.com
      type: A
      content: 192.0.2.10
      ttl: 1
      proxied: true
resources_options:
  description:
    - The options that would create each object, in the same order as RV(resources).
  returned: when O(as_options=true)
  type: list
  elements: dict
  sample:
    - name: www.example.com
      type: A
      content: 192.0.2.10
      ttl: 1
      proxied: true
secrets:
  description:
    - The secret options that aren't in RV(resources_options), for each object that has any.
  returned: when O(as_options=true)
  type: list
  elements: dict
  contains:
    index:
      description: The object's position in RV(resources), counted from 0.
      returned: always
      type: int
    options:
      description: The secret options.
      returned: always
      type: list
      elements: str
  sample:
    - index: 2
      options:
        - secret
"""

import traceback

from ansible.module_utils.basic import AnsibleModule, env_fallback

from ansible_collections.talorh.cloudflare.plugins.module_utils.client import (
    CloudflareClient,
    CloudflareError,
    auth_argument_spec,
)
from ansible_collections.talorh.cloudflare.plugins.module_utils.info import Reader, lookup
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import ResourceError, unexpected

ARGUMENT_SPEC = {
    "resource": dict(type="str"),
    "kinds": dict(type="list", elements="str"),
    "account_id": dict(type="str"),
    "zone_id": dict(type="str"),
    "id": dict(type="str"),
    "inside": dict(type="dict"),
    "match": dict(type="dict"),
    "details": dict(type="bool", default=False),
    "as_options": dict(type="bool", default=False),
    "include_secrets": dict(type="bool", default=False),
}


def scopes(params):
    """Return the account and zone from the options, or from the environment when neither is set."""
    found = dict((name, params[name]) for name in ("account_id", "zone_id") if params[name])
    if found:
        return found
    for name in ("account_id", "zone_id"):
        try:
            found[name] = env_fallback("CLOUDFLARE_%s" % name.upper())
        except Exception:  # nothing is set
            continue
    return found


def read_kinds(params, client=None):
    """Return the result of every kind. One that can't be read says why, so the rest are still useful."""
    client = client or CloudflareClient.from_params(params)
    given, results, warnings = scopes(params), [], []
    for name in params["kinds"]:
        entry = dict(resource=name)
        try:
            found, more = read(dict(params, resource=name, **scope_of(name, given)), client)
            entry.update((k, v) for k, v in found.items() if k != "changed")
            warnings += more
        except ResourceError as error:
            entry["msg"] = str(error)
        except CloudflareError as error:
            if error.status is None:
                raise  # nothing answered, and it won't for the next kind either
            entry.update(error.as_result(), msg=error.message)
        results.append(entry)
    return dict(changed=False, kinds=results), warnings


def scope_of(name, given):
    """Return the account and zone to read a kind with. Something that can belong to either comes from the zone."""
    definition = lookup(name)["definition"]
    path = definition.get("list") or (definition.get("read") or [None, ""])[1]
    account = None if "{scope}" in path and given.get("zone_id") else given.get("account_id")
    return dict(account_id=account, zone_id=given.get("zone_id"))


def read(params, client=None):
    """Return the module's result."""
    client = client or CloudflareClient.from_params(params)
    reader = Reader(client, params["resource"], inside=params["inside"], **scopes(params))
    details = params["details"] or params["as_options"]
    found = list(reader.read(params["id"], params["match"], details))
    result = dict(changed=False)
    if params["as_options"]:
        # A setting that is off is the same as one that was never made, so it isn't something to create.
        found = [(resource, body) for resource, body in found if reader.is_ours(body) and not resource.is_off(body)]
        options = reader.every_as_options(found)
        result["resources_options"] = [given for given, _secrets in options]
        result["secrets"] = [
            dict(index=index, options=secrets) for index, (_given, secrets) in enumerate(options) if secrets
        ]
    result["resources"] = [reader.as_result(resource, body, params["include_secrets"]) for resource, body in found]
    return result, reader.warnings


def main():
    module = AnsibleModule(
        argument_spec=dict(auth_argument_spec(), **ARGUMENT_SPEC),
        mutually_exclusive=[("resource", "kinds"), ("kinds", "id"), ("kinds", "match"), ("kinds", "inside")],
        required_one_of=[("resource", "kinds")],
        supports_check_mode=True,
    )
    try:
        result, warnings = read_kinds(module.params) if module.params["kinds"] else read(module.params)
    except ResourceError as error:
        module.fail_json(msg=str(error))
    except CloudflareError as error:
        module.fail_json(msg=error.message, **error.as_result())
    except Exception as error:  # a reply in a shape nobody expected
        module.fail_json(msg=unexpected(error), exception=traceback.format_exc())
    for warning in warnings:
        module.warn(warning)
    module.exit_json(**result)


if __name__ == "__main__":
    main()
