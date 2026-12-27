#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: magic_wan_ipsec_tunnel
short_description: Manage Cloudflare IPsec tunnels
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Connects one of your routers to Cloudflare with an encrypted IPsec tunnel, for Magic Transit or Cloudflare
    WAN.
extends_documentation_fragment:
  - talorh.cloudflare.auth
  - talorh.cloudflare.attributes
options:
  account_id:
    description:
      - The ID or name of the account.
      - If you leave it out, the module uses the E(CLOUDFLARE_ACCOUNT_ID) environment variable.
    type: str
    required: true
  id:
    description:
      - The ID of an existing IPsec tunnel.
      - You only need it to change O(name), or when more than one object matches O(match_on).
    type: str
  automatic_return_routing:
    description:
      - True if automatic stateful return routing should be enabled for a tunnel, false otherwise. Requires
        the V(coupler_integration) account flag to be enabled; requests setting this to V(true) without that
        flag will be rejected.
    type: bool
  bgp:
    description:
      - The BGP.
    type: dict
    suboptions:
      customer_asn:
        description:
          - ASN used on the customer end of the BGP session.
        type: int
        required: true
      export_filter_id:
        description:
          - ID of the BGP filter profile applied to routes advertised to the customer.
          - You can use a name in place of an ID.
        type: str
      extra_prefixes:
        description:
          - Prefixes in this list will be advertised to the customer device, in addition to the routes in the
            Magic routing table.
        type: list
        elements: str
      import_filter_id:
        description:
          - ID of the BGP filter profile applied to routes received from the customer.
          - You can use a name in place of an ID.
        type: str
      md5_key:
        description:
          - MD5 key to use for session authentication.
          - Note that *this is not a security measure*. MD5 is not a valid security mechanism, and the key is
            not treated as a secret value. This is *only* supported for preventing misconfiguration, not for
            defending against malicious attacks.
          - 'The MD5 key, if set, must be of non-zero length and consist only of the following types of
            character:'
          - 'ASCII alphanumerics: V([a-zA-Z0-9]).'
          - Special characters in the set "'!@#$%^&*()+[]{}<>/.,;:_-~"= \|`.
          - In other words, MD5 keys may contain any printable ASCII character aside from newline (0x0A),
            quotation mark (V(")), vertical tab (0x0B), carriage return (0x0D), tab (0x09), form feed (0x0C),
            and the question mark (V(?)). Requests specifying an MD5 key with one or more of these disallowed
            characters will be rejected.
        type: str
  cloudflare_endpoint:
    description:
      - The address Cloudflare assigned to its end of the tunnel.
      - Required when the object doesn't exist yet.
    type: str
  custom_remote_identities:
    description:
      - The custom remote identities.
    type: dict
    suboptions:
      fqdn_id:
        description:
          - A custom IKE ID of type FQDN that may be used to identity the IPsec tunnel. The generated IKE IDs
            can still be used even if this custom value is specified.
          - Must be of the form V(<custom label>.<account ID>.custom.ipsec.cloudflare.com).
          - This custom ID does not need to be unique. Two IPsec tunnels may have the same custom fqdn_id.
            However, if another IPsec tunnel has the same value then the two tunnels cannot have the same
            cloudflare_endpoint.
        type: str
  customer_endpoint:
    description:
      - The public address of your router.
    type: str
  description:
    description:
      - An optional description forthe IPsec tunnel.
    type: str
  health_check:
    description:
      - The health check.
    type: dict
    suboptions:
      direction:
        description:
          - The direction of the flow of the healthcheck. Either unidirectional, where the probe comes to you
            via the tunnel and the result comes back to Cloudflare via the open Internet, or bidirectional
            where both the probe and result come and go via the tunnel.
        type: str
        choices:
          - unidirectional
          - bidirectional
      enabled:
        description:
          - Determines whether to run healthchecks for a tunnel.
          - Cloudflare uses V(true) if you never set it.
        type: bool
      rate:
        description:
          - How frequent the health check is run. The default value is V(mid).
        type: str
        choices:
          - low
          - mid
          - high
      target:
        description:
          - The destination address in a request type health check. After the healthcheck is decapsulated at
            the customer end of the tunnel, the ICMP echo will be forwarded to this address. This field
            defaults to V(customer_gre_endpoint address). This field is ignored for bidirectional healthchecks
            as the interface_address (not assigned to the Cloudflare side of the tunnel) is used as the
            target. Must be in object form if the x-magic-new-hc-target header is set to true and string form
            if x-magic-new-hc-target is absent or set to false.
        type: dict
        suboptions:
          saved:
            description:
              - The saved health check target. Setting the value to the empty string indicates that the
                calculated default value will be used.
            type: str
      type:
        description:
          - The type of healthcheck to run, reply or request. The default value is V(reply).
        type: str
        choices:
          - reply
          - request
  interface_address:
    description:
      - The private address of Cloudflare's end inside the tunnel, such as V(10.213.0.11/31). Your router uses
        the other address in the range.
      - Required when the object doesn't exist yet.
    type: str
  interface_address6:
    description:
      - A 127 bit IPV6 prefix from within the virtual_subnet6 prefix space with the address being the first IP
        of the subnet and not same as the address of virtual_subnet6. Eg if virtual_subnet6 is
        2606:54c1:7:0:a9fe:12d2::/127 , interface_address6 could be 2606:54c1:7:0:a9fe:12d2:1:200/127.
    type: str
  name:
    description:
      - The name of the tunnel. Use at most 15 letters, numbers and hyphens.
      - Required when the object doesn't exist yet.
    type: str
  psk:
    description:
      - The pre-shared key. Cloudflare never returns it.
    type: str
  replay_protection:
    description:
      - If V(true), then IPsec replay protection will be supported in the Cloudflare-to-customer direction.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  match_on:
    description:
      - The options that identify an existing IPsec tunnel when O(id) isn't set.
      - The module fails rather than guess when more than one object matches.
    type: list
    elements: str
    choices:
      - name
    default:
      - name
  update_secrets:
    description:
      - When to send values that Cloudflare doesn't show again, such as passwords and keys.
      - With V(on_create) they are sent when the object is created, and may be sent along with other changes.
      - With V(always) they are sent on every run, which always reports a change.
    type: str
    choices:
      - on_create
      - always
    default: on_create
  state:
    description:
      - Whether the IPsec tunnel should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs at least one of these permissions, depending on what you manage - C(Magic Transit
    Write), C(Magic WAN Write).
  - Available on these zone plans - Enterprise.
seealso:
  - name: Cloudflare documentation for IPsec tunnels
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/cloudflare-wan/configuration/how-to/configure-tunnel-endpoints/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Connect the Melbourne router
  talorh.cloudflare.magic_wan_ipsec_tunnel:
    account_id: Example Bank
    name: mel-ipsec-1
    cloudflare_endpoint: 203.0.113.1
    customer_endpoint: 198.51.100.2
    interface_address: 10.213.0.11/31
    psk: '{{ vault_mel_ipsec_psk }}'
    health_check:
      enabled: true
      rate: mid
      type: request
      direction: bidirectional
    state: present
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - Empty when O(state=absent).
  returned: success
  type: dict
  contains:
    account_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
    allow_null_cipher:
      description:
        - When V(true), the tunnel can use a null-cipher (V(ENCR_NULL)) in the ESP tunnel (Phase 2).
      returned: when Cloudflare returns it
      type: bool
      sample: true
    automatic_return_routing:
      description:
        - True if automatic stateful return routing should be enabled for a tunnel, false otherwise. Requires
          the V(coupler_integration) account flag to be enabled; requests setting this to V(true) without that
          flag will be rejected.
      returned: when Cloudflare returns it
      type: bool
      sample: true
    bgp:
      description:
        - The BGP.
      returned: when Cloudflare returns it
      type: dict
      contains:
        customer_asn:
          description:
            - ASN used on the customer end of the BGP session.
          returned: when Cloudflare returns it
          type: int
        export_filter_id:
          description:
            - ID of the BGP filter profile applied to routes advertised to the customer.
          returned: when Cloudflare returns it
          type: str
        extra_prefixes:
          description:
            - Prefixes in this list will be advertised to the customer device, in addition to the routes in
              the Magic routing table.
          returned: when Cloudflare returns it
          type: list
          elements: str
        import_filter_id:
          description:
            - ID of the BGP filter profile applied to routes received from the customer.
          returned: when Cloudflare returns it
          type: str
        md5_key:
          description:
            - MD5 key to use for session authentication.
            - Note that *this is not a security measure*. MD5 is not a valid security mechanism, and the key
              is not treated as a secret value. This is *only* supported for preventing misconfiguration, not
              for defending against malicious attacks.
          returned: when Cloudflare returns it
          type: str
    bgp_status:
      description:
        - The BGP status.
      returned: when Cloudflare returns it
      type: dict
      contains:
        bgp_state:
          description:
            - The BGP state.
          returned: when Cloudflare returns it
          type: str
        cf_speaker_ip:
          description:
            - The cf speaker IP.
          returned: when Cloudflare returns it
          type: str
        cf_speaker_port:
          description:
            - The cf speaker port.
          returned: when Cloudflare returns it
          type: int
        customer_speaker_ip:
          description:
            - The customer speaker IP.
          returned: when Cloudflare returns it
          type: str
        customer_speaker_port:
          description:
            - The customer speaker port.
          returned: when Cloudflare returns it
          type: int
        state:
          description:
            - The state.
          returned: when Cloudflare returns it
          type: str
        tcp_established:
          description:
            - The TCP established.
          returned: when Cloudflare returns it
          type: bool
        updated_at:
          description:
            - The updated at.
          returned: when Cloudflare returns it
          type: str
    cloudflare_endpoint:
      description:
        - The address Cloudflare assigned to its end of the tunnel.
      returned: when Cloudflare returns it
      type: str
      sample: 203.0.113.1
    created_on:
      description:
        - The date and time the tunnel was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2017-06-14T00:00:00Z'
    custom_remote_identities:
      description:
        - The custom remote identities.
      returned: when Cloudflare returns it
      type: dict
      contains:
        fqdn_id:
          description:
            - A custom IKE ID of type FQDN that may be used to identity the IPsec tunnel. The generated IKE
              IDs can still be used even if this custom value is specified.
            - Must be of the form V(<custom label>.<account ID>.custom.ipsec.cloudflare.com).
          returned: when Cloudflare returns it
          type: str
    customer_endpoint:
      description:
        - The public address of your router.
      returned: when Cloudflare returns it
      type: str
      sample: 203.0.113.1
    description:
      description:
        - An optional description forthe IPsec tunnel.
      returned: when Cloudflare returns it
      type: str
      sample: Tunnel for ISP X
    health_check:
      description:
        - The health check.
      returned: when Cloudflare returns it
      type: dict
      contains:
        direction:
          description:
            - The direction of the flow of the healthcheck. Either unidirectional, where the probe comes to
              you via the tunnel and the result comes back to Cloudflare via the open Internet, or
              bidirectional where both the probe and result come and go via the tunnel.
          returned: when Cloudflare returns it
          type: str
        enabled:
          description:
            - Determines whether to run healthchecks for a tunnel.
          returned: when Cloudflare returns it
          type: bool
        rate:
          description:
            - How frequent the health check is run. The default value is V(mid).
          returned: when Cloudflare returns it
          type: str
        target:
          description:
            - The destination address in a request type health check. After the healthcheck is decapsulated at
              the customer end of the tunnel, the ICMP echo will be forwarded to this address. This field
              defaults to V(customer_gre_endpoint address). This field is ignored for bidirectional
              healthchecks as the interface_address (not assigned to the Cloudflare side of the tunnel) is
              used as the target. Must be in object form if the x-magic-new-hc-target header is set to true
              and string form if x-magic-new-hc-target is absent or set to false.
          returned: when Cloudflare returns it
          type: dict
          contains:
            effective:
              description:
                - The effective health check target. If 'saved' is empty, then this field will be populated
                  with the calculated default value on GET requests. Ignored in POST, PUT, and PATCH requests.
              returned: when Cloudflare returns it
              type: str
            saved:
              description:
                - The saved health check target. Setting the value to the empty string indicates that the
                  calculated default value will be used.
              returned: when Cloudflare returns it
              type: str
        type:
          description:
            - The type of healthcheck to run, reply or request. The default value is V(reply).
          returned: when Cloudflare returns it
          type: str
    id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
      sample: c4a7362d577a6c3019a474fd6f485821
    interface_address:
      description:
        - The private address of Cloudflare's end inside the tunnel, such as V(10.213.0.11/31). Your router
          uses the other address in the range.
      returned: when Cloudflare returns it
      type: str
      sample: 192.0.2.0/31
    interface_address6:
      description:
        - A 127 bit IPV6 prefix from within the virtual_subnet6 prefix space with the address being the first
          IP of the subnet and not same as the address of virtual_subnet6. Eg if virtual_subnet6 is
          2606:54c1:7:0:a9fe:12d2::/127 , interface_address6 could be 2606:54c1:7:0:a9fe:12d2:1:200/127.
      returned: when Cloudflare returns it
      type: str
      sample: 2606:54c1:7:0:a9fe:12d2:1:200/127
    ipsec_tunnel:
      description:
        - The IPsec tunnel.
      returned: when Cloudflare returns it
      type: dict
      contains:
        allow_null_cipher:
          description:
            - When V(true), the tunnel can use a null-cipher (V(ENCR_NULL)) in the ESP tunnel (Phase 2).
          returned: when Cloudflare returns it
          type: bool
        automatic_return_routing:
          description:
            - True if automatic stateful return routing should be enabled for a tunnel, false otherwise.
              Requires the V(coupler_integration) account flag to be enabled; requests setting this to V(true)
              without that flag will be rejected.
          returned: when Cloudflare returns it
          type: bool
        bgp:
          description:
            - The BGP.
          returned: when Cloudflare returns it
          type: dict
          contains:
            customer_asn:
              description:
                - ASN used on the customer end of the BGP session.
              returned: when Cloudflare returns it
              type: int
            export_filter_id:
              description:
                - ID of the BGP filter profile applied to routes advertised to the customer.
              returned: when Cloudflare returns it
              type: str
            extra_prefixes:
              description:
                - Prefixes in this list will be advertised to the customer device, in addition to the routes
                  in the Magic routing table.
              returned: when Cloudflare returns it
              type: list
              elements: str
            import_filter_id:
              description:
                - ID of the BGP filter profile applied to routes received from the customer.
              returned: when Cloudflare returns it
              type: str
            md5_key:
              description:
                - MD5 key to use for session authentication.
                - Note that *this is not a security measure*. MD5 is not a valid security mechanism, and the
                  key is not treated as a secret value. This is *only* supported for preventing
                  misconfiguration, not for defending against malicious attacks.
              returned: when Cloudflare returns it
              type: str
        bgp_status:
          description:
            - The BGP status.
          returned: when Cloudflare returns it
          type: dict
          contains:
            bgp_state:
              description:
                - The BGP state.
              returned: when Cloudflare returns it
              type: str
            cf_speaker_ip:
              description:
                - The cf speaker IP.
              returned: when Cloudflare returns it
              type: str
            cf_speaker_port:
              description:
                - The cf speaker port.
              returned: when Cloudflare returns it
              type: int
            customer_speaker_ip:
              description:
                - The customer speaker IP.
              returned: when Cloudflare returns it
              type: str
            customer_speaker_port:
              description:
                - The customer speaker port.
              returned: when Cloudflare returns it
              type: int
            state:
              description:
                - The state.
              returned: when Cloudflare returns it
              type: str
            tcp_established:
              description:
                - The TCP established.
              returned: when Cloudflare returns it
              type: bool
            updated_at:
              description:
                - The updated at.
              returned: when Cloudflare returns it
              type: str
        cloudflare_endpoint:
          description:
            - The IP address assigned to the Cloudflare side of the IPsec tunnel.
          returned: when Cloudflare returns it
          type: str
        created_on:
          description:
            - The date and time the tunnel was created.
          returned: when Cloudflare returns it
          type: str
        custom_remote_identities:
          description:
            - The custom remote identities.
          returned: when Cloudflare returns it
          type: dict
          contains:
            fqdn_id:
              description:
                - A custom IKE ID of type FQDN that may be used to identity the IPsec tunnel. The generated
                  IKE IDs can still be used even if this custom value is specified.
                - Must be of the form V(<custom label>.<account ID>.custom.ipsec.cloudflare.com).
              returned: when Cloudflare returns it
              type: str
        customer_endpoint:
          description:
            - The IP address assigned to the customer side of the IPsec tunnel. Not required, but must be set
              for proactive traceroutes to work.
          returned: when Cloudflare returns it
          type: str
        description:
          description:
            - An optional description forthe IPsec tunnel.
          returned: when Cloudflare returns it
          type: str
        health_check:
          description:
            - The health check.
          returned: when Cloudflare returns it
          type: dict
          contains:
            direction:
              description:
                - The direction of the flow of the healthcheck. Either unidirectional, where the probe comes
                  to you via the tunnel and the result comes back to Cloudflare via the open Internet, or
                  bidirectional where both the probe and result come and go via the tunnel.
              returned: when Cloudflare returns it
              type: str
            enabled:
              description:
                - Determines whether to run healthchecks for a tunnel.
              returned: when Cloudflare returns it
              type: bool
            rate:
              description:
                - How frequent the health check is run. The default value is V(mid).
              returned: when Cloudflare returns it
              type: str
            target:
              description:
                - The destination address in a request type health check. After the healthcheck is
                  decapsulated at the customer end of the tunnel, the ICMP echo will be forwarded to this
                  address. This field defaults to V(customer_gre_endpoint address). This field is ignored for
                  bidirectional healthchecks as the interface_address (not assigned to the Cloudflare side of
                  the tunnel) is used as the target. Must be in object form if the x-magic-new-hc-target
                  header is set to true and string form if x-magic-new-hc-target is absent or set to false.
              returned: when Cloudflare returns it
              type: dict
              contains:
                effective:
                  description:
                    - The effective health check target. If 'saved' is empty, then this field will be
                      populated with the calculated default value on GET requests. Ignored in POST, PUT, and
                      PATCH requests.
                  returned: when Cloudflare returns it
                  type: str
                saved:
                  description:
                    - The saved health check target. Setting the value to the empty string indicates that the
                      calculated default value will be used.
                  returned: when Cloudflare returns it
                  type: str
            type:
              description:
                - The type of healthcheck to run, reply or request. The default value is V(reply).
              returned: when Cloudflare returns it
              type: str
        id:
          description:
            - Identifier.
          returned: when Cloudflare returns it
          type: str
        interface_address:
          description:
            - 'A 31-bit prefix (/31 in CIDR notation) supporting two hosts, one for each side of the tunnel.
              Select the subnet from the following private IP space: 10.0.0.0–10.255.255.255,
              172.16.0.0–172.31.255.255, 192.168.0.0–192.168.255.255.'
          returned: when Cloudflare returns it
          type: str
        interface_address6:
          description:
            - A 127 bit IPV6 prefix from within the virtual_subnet6 prefix space with the address being the
              first IP of the subnet and not same as the address of virtual_subnet6. Eg if virtual_subnet6 is
              2606:54c1:7:0:a9fe:12d2::/127 , interface_address6 could be 2606:54c1:7:0:a9fe:12d2:1:200/127.
          returned: when Cloudflare returns it
          type: str
        modified_on:
          description:
            - The date and time the tunnel was last modified.
          returned: when Cloudflare returns it
          type: str
        name:
          description:
            - The name of the IPsec tunnel. The name cannot share a name with other tunnels.
          returned: when Cloudflare returns it
          type: str
        psk_metadata:
          description:
            - The PSK metadata that includes when the PSK was generated.
          returned: when Cloudflare returns it
          type: dict
          contains:
            last_generated_on:
              description:
                - The date and time the tunnel was last modified.
              returned: when Cloudflare returns it
              type: str
        replay_protection:
          description:
            - If V(true), then IPsec replay protection will be supported in the Cloudflare-to-customer
              direction.
          returned: when Cloudflare returns it
          type: bool
    modified:
      description:
        - The modified.
      returned: when Cloudflare returns it
      type: bool
    modified_ipsec_tunnel:
      description:
        - The modified IPsec tunnel.
      returned: when Cloudflare returns it
      type: dict
      contains:
        allow_null_cipher:
          description:
            - When V(true), the tunnel can use a null-cipher (V(ENCR_NULL)) in the ESP tunnel (Phase 2).
          returned: when Cloudflare returns it
          type: bool
        automatic_return_routing:
          description:
            - True if automatic stateful return routing should be enabled for a tunnel, false otherwise.
              Requires the V(coupler_integration) account flag to be enabled; requests setting this to V(true)
              without that flag will be rejected.
          returned: when Cloudflare returns it
          type: bool
        bgp:
          description:
            - The BGP.
          returned: when Cloudflare returns it
          type: dict
          contains:
            customer_asn:
              description:
                - ASN used on the customer end of the BGP session.
              returned: when Cloudflare returns it
              type: int
            export_filter_id:
              description:
                - ID of the BGP filter profile applied to routes advertised to the customer.
              returned: when Cloudflare returns it
              type: str
            extra_prefixes:
              description:
                - Prefixes in this list will be advertised to the customer device, in addition to the routes
                  in the Magic routing table.
              returned: when Cloudflare returns it
              type: list
              elements: str
            import_filter_id:
              description:
                - ID of the BGP filter profile applied to routes received from the customer.
              returned: when Cloudflare returns it
              type: str
            md5_key:
              description:
                - MD5 key to use for session authentication.
                - Note that *this is not a security measure*. MD5 is not a valid security mechanism, and the
                  key is not treated as a secret value. This is *only* supported for preventing
                  misconfiguration, not for defending against malicious attacks.
              returned: when Cloudflare returns it
              type: str
        bgp_status:
          description:
            - The BGP status.
          returned: when Cloudflare returns it
          type: dict
          contains:
            bgp_state:
              description:
                - The BGP state.
              returned: when Cloudflare returns it
              type: str
            cf_speaker_ip:
              description:
                - The cf speaker IP.
              returned: when Cloudflare returns it
              type: str
            cf_speaker_port:
              description:
                - The cf speaker port.
              returned: when Cloudflare returns it
              type: int
            customer_speaker_ip:
              description:
                - The customer speaker IP.
              returned: when Cloudflare returns it
              type: str
            customer_speaker_port:
              description:
                - The customer speaker port.
              returned: when Cloudflare returns it
              type: int
            state:
              description:
                - The state.
              returned: when Cloudflare returns it
              type: str
            tcp_established:
              description:
                - The TCP established.
              returned: when Cloudflare returns it
              type: bool
            updated_at:
              description:
                - The updated at.
              returned: when Cloudflare returns it
              type: str
        cloudflare_endpoint:
          description:
            - The IP address assigned to the Cloudflare side of the IPsec tunnel.
          returned: when Cloudflare returns it
          type: str
        created_on:
          description:
            - The date and time the tunnel was created.
          returned: when Cloudflare returns it
          type: str
        custom_remote_identities:
          description:
            - The custom remote identities.
          returned: when Cloudflare returns it
          type: dict
          contains:
            fqdn_id:
              description:
                - A custom IKE ID of type FQDN that may be used to identity the IPsec tunnel. The generated
                  IKE IDs can still be used even if this custom value is specified.
                - Must be of the form V(<custom label>.<account ID>.custom.ipsec.cloudflare.com).
              returned: when Cloudflare returns it
              type: str
        customer_endpoint:
          description:
            - The IP address assigned to the customer side of the IPsec tunnel. Not required, but must be set
              for proactive traceroutes to work.
          returned: when Cloudflare returns it
          type: str
        description:
          description:
            - An optional description forthe IPsec tunnel.
          returned: when Cloudflare returns it
          type: str
        health_check:
          description:
            - The health check.
          returned: when Cloudflare returns it
          type: dict
          contains:
            direction:
              description:
                - The direction of the flow of the healthcheck. Either unidirectional, where the probe comes
                  to you via the tunnel and the result comes back to Cloudflare via the open Internet, or
                  bidirectional where both the probe and result come and go via the tunnel.
              returned: when Cloudflare returns it
              type: str
            enabled:
              description:
                - Determines whether to run healthchecks for a tunnel.
              returned: when Cloudflare returns it
              type: bool
            rate:
              description:
                - How frequent the health check is run. The default value is V(mid).
              returned: when Cloudflare returns it
              type: str
            target:
              description:
                - The destination address in a request type health check. After the healthcheck is
                  decapsulated at the customer end of the tunnel, the ICMP echo will be forwarded to this
                  address. This field defaults to V(customer_gre_endpoint address). This field is ignored for
                  bidirectional healthchecks as the interface_address (not assigned to the Cloudflare side of
                  the tunnel) is used as the target. Must be in object form if the x-magic-new-hc-target
                  header is set to true and string form if x-magic-new-hc-target is absent or set to false.
              returned: when Cloudflare returns it
              type: dict
              contains:
                effective:
                  description:
                    - The effective health check target. If 'saved' is empty, then this field will be
                      populated with the calculated default value on GET requests. Ignored in POST, PUT, and
                      PATCH requests.
                  returned: when Cloudflare returns it
                  type: str
                saved:
                  description:
                    - The saved health check target. Setting the value to the empty string indicates that the
                      calculated default value will be used.
                  returned: when Cloudflare returns it
                  type: str
            type:
              description:
                - The type of healthcheck to run, reply or request. The default value is V(reply).
              returned: when Cloudflare returns it
              type: str
        id:
          description:
            - Identifier.
          returned: when Cloudflare returns it
          type: str
        interface_address:
          description:
            - 'A 31-bit prefix (/31 in CIDR notation) supporting two hosts, one for each side of the tunnel.
              Select the subnet from the following private IP space: 10.0.0.0–10.255.255.255,
              172.16.0.0–172.31.255.255, 192.168.0.0–192.168.255.255.'
          returned: when Cloudflare returns it
          type: str
        interface_address6:
          description:
            - A 127 bit IPV6 prefix from within the virtual_subnet6 prefix space with the address being the
              first IP of the subnet and not same as the address of virtual_subnet6. Eg if virtual_subnet6 is
              2606:54c1:7:0:a9fe:12d2::/127 , interface_address6 could be 2606:54c1:7:0:a9fe:12d2:1:200/127.
          returned: when Cloudflare returns it
          type: str
        modified_on:
          description:
            - The date and time the tunnel was last modified.
          returned: when Cloudflare returns it
          type: str
        name:
          description:
            - The name of the IPsec tunnel. The name cannot share a name with other tunnels.
          returned: when Cloudflare returns it
          type: str
        psk_metadata:
          description:
            - The PSK metadata that includes when the PSK was generated.
          returned: when Cloudflare returns it
          type: dict
          contains:
            last_generated_on:
              description:
                - The date and time the tunnel was last modified.
              returned: when Cloudflare returns it
              type: str
        replay_protection:
          description:
            - If V(true), then IPsec replay protection will be supported in the Cloudflare-to-customer
              direction.
          returned: when Cloudflare returns it
          type: bool
    modified_on:
      description:
        - The date and time the tunnel was last modified.
      returned: when Cloudflare returns it
      type: str
      sample: '2017-06-14T05:20:00Z'
    name:
      description:
        - The name of the tunnel. Use at most 15 letters, numbers and hyphens.
      returned: when Cloudflare returns it
      type: str
      sample: IPsec_1
    psk:
      description:
        - The pre-shared key. Cloudflare never returns it.
      returned: when Cloudflare returns it
      type: str
    psk_metadata:
      description:
        - The PSK metadata that includes when the PSK was generated.
      returned: when Cloudflare returns it
      type: dict
      contains:
        last_generated_on:
          description:
            - The date and time the tunnel was last modified.
          returned: when Cloudflare returns it
          type: str
    replay_protection:
      description:
        - If V(true), then IPsec replay protection will be supported in the Cloudflare-to-customer direction.
      returned: when Cloudflare returns it
      type: bool
      sample: false
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.network import MagicResource
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
    "name": "magic_wan_ipsec_tunnel",
    "fields": {
        "automatic_return_routing": {"hidden": True},
        "bgp": {
            "hidden": True,
            "fields": {
                "customer_asn": {},
                "export_filter_id": {"ref": "bgp_filter"},
                "extra_prefixes": {},
                "import_filter_id": {"ref": "bgp_filter"},
                "md5_key": {"secret": True},
            },
        },
        "cloudflare_endpoint": {"hidden": True},
        "custom_remote_identities": {"hidden": True, "fields": {"fqdn_id": {}}},
        "customer_endpoint": {"hidden": True},
        "description": {"hidden": True},
        "health_check": {
            "hidden": True,
            "fields": {
                "direction": {"nocase": True},
                "enabled": {},
                "rate": {"nocase": True},
                "target": {"fields": {"saved": {}}},
                "type": {"nocase": True},
            },
        },
        "interface_address": {"hidden": True},
        "interface_address6": {"hidden": True},
        "name": {"hidden": True},
        "psk": {"secret": True},
        "replay_protection": {"hidden": True},
    },
    "create": ["POST", "/accounts/{account_id}/magic/ipsec_tunnels"],
    "read": ["GET", "/accounts/{account_id}/magic/ipsec_tunnels/{id}"],
    "update": ["PUT", "/accounts/{account_id}/magic/ipsec_tunnels/{id}"],
    "delete": ["DELETE", "/accounts/{account_id}/magic/ipsec_tunnels/{id}"],
    "list": "/accounts/{account_id}/magic/ipsec_tunnels",
    "match": ["name"],
    "required": ["cloudflare_endpoint", "interface_address", "name"],
    "defaults": {"automatic_return_routing": False, "replay_protection": False},
    "headers": {"x-magic-new-hc-target": "true"},
    "targets": {
        "bgp_filter": {
            "label": "BGP filter profile",
            "list": "/accounts/{account_id}/magic/bgp/filter_profiles",
            "name": "name",
            "id": "id",
        }
    },
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "id": dict(type="str"),
    "automatic_return_routing": dict(type="bool"),
    "bgp": dict(
        type="dict",
        options={
            "customer_asn": dict(type="int", required=True),
            "export_filter_id": dict(type="str"),
            "extra_prefixes": dict(type="list", elements="str"),
            "import_filter_id": dict(type="str"),
            "md5_key": dict(type="str", no_log=True),
        },
    ),
    "cloudflare_endpoint": dict(type="str"),
    "custom_remote_identities": dict(
        type="dict",
        options={
            "fqdn_id": dict(type="str"),
        },
    ),
    "customer_endpoint": dict(type="str"),
    "description": dict(type="str"),
    "health_check": dict(
        type="dict",
        options={
            "direction": dict(type="str", choices=["unidirectional", "bidirectional"]),
            "enabled": dict(type="bool"),
            "rate": dict(type="str", choices=["low", "mid", "high"]),
            "target": dict(
                type="dict",
                options={
                    "saved": dict(type="str"),
                },
            ),
            "type": dict(type="str", choices=["reply", "request"]),
        },
    ),
    "interface_address": dict(type="str"),
    "interface_address6": dict(type="str"),
    "name": dict(type="str"),
    "psk": dict(type="str", no_log=True),
    "replay_protection": dict(type="bool"),
    "match_on": dict(type="list", elements="str", choices=["name"], default=["name"]),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=MagicResource)


if __name__ == "__main__":
    main()
