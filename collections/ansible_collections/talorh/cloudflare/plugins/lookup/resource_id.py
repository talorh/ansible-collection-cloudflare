# GNU General Public License v3.0+ (https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import annotations

DOCUMENTATION = r"""
name: resource_id
short_description: Look up the ID of a Cloudflare object from its name
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Returns the ID of the object with a name.
  - Modules in this collection accept a name wherever they need an ID, so most tasks don't need this lookup.
  - Use it where an ID is part of a longer text, such as a list in a Gateway policy's expression.
options:
  _terms:
    description: The names to look up.
    type: list
    elements: str
    required: true
  resource:
    description:
      - What to look for. Use the name of the module that manages it, such as V(zero_trust_list).
    type: str
    required: true
  name_option:
    description:
      - The option that holds the name.
      - If you leave it out, the lookup uses the option that the resource's module finds objects by.
    type: str
  account_id:
    description: The ID or name of the account. Set it for anything that belongs to an account.
    type: str
    env:
      - name: CLOUDFLARE_ACCOUNT_ID
    vars:
      - name: cloudflare_account_id
  zone_id:
    description: The ID or name of the zone. Set it for anything that belongs to a zone.
    type: str
    env:
      - name: CLOUDFLARE_ZONE_ID
    vars:
      - name: cloudflare_zone_id
  inside:
    description:
      - Which object to look inside, for something that is part of another object.
      - Works like the option with the same name in M(talorh.cloudflare.resource_info).
    type: dict
    default: {}
  api_token:
    description: A Cloudflare API token.
    type: str
    env:
      - name: CLOUDFLARE_API_TOKEN
    vars:
      - name: cloudflare_api_token
  api_key:
    description: A Global API Key. Use O(api_token) instead if you can.
    type: str
    env:
      - name: CLOUDFLARE_API_KEY
    vars:
      - name: cloudflare_api_key
  api_email:
    description: The email address of the user who owns O(api_key).
    type: str
    env:
      - name: CLOUDFLARE_EMAIL
    vars:
      - name: cloudflare_api_email
  api_base_url:
    description: The address of the Cloudflare API.
    type: str
    default: https://api.cloudflare.com/client/v4
    env:
      - name: CLOUDFLARE_BASE_URL
    vars:
      - name: cloudflare_api_base_url
  ca_path:
    description: Path to a file of CA certificates to trust, for networks that inspect TLS traffic.
    type: path
    vars:
      - name: cloudflare_ca_path
notes:
  - Ansible runs a lookup before the task, so the object has to exist by then.
  - In check mode an object that an earlier task would create isn't there yet. The lookup then warns and returns the
    name, so the run can go on.
seealso:
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Block the domains in a Gateway list
  talorh.cloudflare.zero_trust_gateway_policy:
    account_id: Example Company
    name: Block risky domains
    action: block
    filters:
      - dns
    traffic: any(dns.domains[*] in ${{ list_id }})
  vars:
    list_id: >-
      {{ lookup('talorh.cloudflare.resource_id', 'Risky domains',
                resource='zero_trust_list', account_id='Example Company') }}
"""

RETURN = r"""
_raw:
  description: The IDs, in the order of the names.
  type: list
  elements: str
"""

from ansible.errors import AnsibleLookupError
from ansible.plugins.lookup import LookupBase
from ansible.utils.display import Display

from ansible_collections.talorh.cloudflare.plugins.module_utils.client import CloudflareClient, CloudflareError
from ansible_collections.talorh.cloudflare.plugins.module_utils.info import Reader
from ansible_collections.talorh.cloudflare.plugins.module_utils.registry import REGISTRY
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import SCOPES, ResourceError

display = Display()

CONNECTION = ("api_token", "api_key", "api_email", "api_base_url", "ca_path")


def find_ids(client, names, resource, name_option=None, inside=None, account_id=None, zone_id=None, missing=None):
    """Return the ID of the one object with each name.

    missing is called with the name of each one that isn't there, and the name stands in for its ID.
    """
    scope = dict((k, v) for k, v in dict(account_id=account_id, zone_id=zone_id).items() if v)
    reader = Reader(client, resource, inside=inside, **needed(resource, scope))
    option = name_option or (reader.definition.get("match") or ["name"])[0]
    everything = [
        (owner.identify(body), reader.as_result(owner, body, True).get(option)) for owner, body in reader.read()
    ]
    found = []
    for name in names:
        ids = [object_id for object_id, known in everything if known == name]
        if not ids and missing is not None:
            missing(name)
            ids = [name]
        if len(ids) != 1:
            raise ResourceError("%s: found %d with %s=%s, and need exactly one." % (resource, len(ids), option, name))
        found.append(ids[0])
    return found


def needed(resource, scope):
    """Drop the zone for something that can be in either, when both are set as variables."""
    if len(scope) < len(SCOPES) or resource not in REGISTRY:
        return scope
    source = REGISTRY[resource]["definition"].get("list") or ""
    return dict(account_id=scope["account_id"]) if "{scope}" in source else scope


class LookupModule(LookupBase):
    """Look up IDs from names."""

    def run(self, terms, variables=None, **kwargs):
        self.set_options(var_options=variables, direct=kwargs)
        given = dict((name, self.get_option(name)) for name in CONNECTION)
        resource = self.get_option("resource")

        def not_yet(name):
            display.warning(
                "resource_id: there is no %s called %s yet, so check mode uses the name in place of its ID. "
                "This is fine if an earlier task creates it." % (resource, name)
            )

        try:
            return find_ids(
                CloudflareClient.from_params(given),
                terms,
                self.get_option("resource"),
                self.get_option("name_option"),
                self.get_option("inside"),
                self.get_option("account_id"),
                self.get_option("zone_id"),
                not_yet if (variables or {}).get("ansible_check_mode") else None,
            )
        except (CloudflareError, ResourceError) as error:
            raise AnsibleLookupError("resource_id: %s" % error) from error
