# What the collection covers

Every Cloudflare product in the collection, the module for it, and what isn't covered. Look here first when you want to know whether Ansible can manage something.

The generator writes this page, from version 5.30.0 of the Terraform provider and Cloudflare's API schema of 23 December 2026. That provider has 292 resources. 283 have a module here and 9 don't, and [each of those has a reason](#terraform-resources-without-a-module).

Three more modules have no Terraform resource:

- `dns_records` applies a whole list of DNS records in a few requests. The `dns` role uses it.
- `resource_info` reads any object that has a module.
- `api` sends any request to Cloudflare's API. Use it for the products under [Not covered yet](#not-covered-yet).

The Terraform resource for a module has the same name with `cloudflare_` in front, so `dns_record` is `cloudflare_dns_record`.

A dash under plans means the API schema doesn't tie it to a plan. Your contract decides what is really turned on.

## Contents

- [Access](#access)
- [Account](#account)
- [AI](#ai)
- [Data protection](#data-protection)
- [Performance and delivery](#performance-and-delivery)
- [Devices](#devices)
- [DNS](#dns)
- [Email](#email)
- [Gateway](#gateway)
- [Load balancing](#load-balancing)
- [Logs](#logs)
- [Media](#media)
- [Network services](#network-services)
- [Security](#security)
- [Storage and databases](#storage-and-databases)
- [SSL/TLS](#ssltls)
- [Tunnels and private networks](#tunnels-and-private-networks)
- [Workers and Pages](#workers-and-pages)
- [Cloud Workload Security](#cloud-workload-security)
- [Zones](#zones)
- [Terraform resources without a module](#terraform-resources-without-a-module)
- [Modules that no role uses](#modules-that-no-role-uses)
- [Options left out](#options-left-out)
- [Not covered yet](#not-covered-yet)

## Access

Cloudflare Access applications, policies, groups, identity providers, service tokens and MCP portals.

| What | Module | Role variable | Plans |
| --- | --- | --- | --- |
| The Zero Trust organisation | `zero_trust_organization` | `access_organization` | - |
| Access trust between accounts | `zero_trust_organization_trust_settings` | `access_trusted_accounts` | Enterprise |
| Access identity providers | `zero_trust_access_identity_provider` | `access_identity_providers` | - |
| Access groups | `zero_trust_access_group` | `access_groups` | - |
| Access policies | `zero_trust_access_policy` | `access_policies` | - |
| Access applications | `zero_trust_access_application` | `access_applications` | - |
| Access service tokens | `zero_trust_access_service_token` | `access_service_tokens` | - |
| Access signing key rotation | `zero_trust_access_key_configuration` | `access_key_rotation` | - |
| Access mTLS certificates | `zero_trust_access_mtls_certificate` | `access_mtls_certificates` | Enterprise |
| Access mTLS hostname settings | `zero_trust_access_mtls_hostname_settings` | `access_mtls_hostnames` | Enterprise |
| Access SSH certificates | `zero_trust_access_short_lived_certificate` | `access_ssh_certificates` | - |
| Access tags | `zero_trust_access_tag` | `access_tags` | - |
| Access custom pages | `zero_trust_access_custom_page` | `access_custom_pages` | Enterprise |
| Access infrastructure targets | `zero_trust_access_infrastructure_target` | `access_targets` | - |
| Access MCP servers | `zero_trust_access_ai_controls_mcp_server` | `access_mcp_servers` | - |
| Access MCP portals | `zero_trust_access_ai_controls_mcp_portal` | `access_mcp_portals` | - |

## Account

Accounts, members, groups, API tokens, single sign-on, notifications, shared configuration and secrets.

| What | Module | Role variable | Plans |
| --- | --- | --- | --- |
| Accounts | `account` | `account_accounts` | - |
| Account members | `account_member` | `account_members` | - |
| Account API tokens | `account_token` | `account_tokens` | - |
| User API tokens | `api_token` | `account_user_tokens` | - |
| User profiles | `user` | `account_user` | - |
| User groups | `user_group` | `account_user_groups` | - |
| User group members | `user_group_members` | `account_user_group_members` | - |
| Organizations | `organization` | `account_organizations` | Enterprise |
| Organization profiles | `organization_profile` | `account_organization_profiles` | Enterprise |
| Dashboard single sign-on connectors | `sso_connector` | `account_sso_connectors` | - |
| Account subscriptions | `account_subscription` | `account_subscriptions` | - |
| Resource shares | `share` | `account_shares` | Enterprise |
| Share recipients | `share_recipient` | `account_share_recipients` | Enterprise |
| Shared resources | `share_resource` | `account_share_resources` | Enterprise |
| OAuth clients | `oauth_client` | `account_oauth_clients` | - |
| Notification policies | `notification_policy` | `account_notifications` | - |
| Notification webhooks | `notification_policy_webhooks` | `account_notification_webhooks` | Pro, Business, Enterprise |
| Secrets stores | `secrets_store` | `account_secrets_stores` | - |
| Secrets store secrets | `secrets_store_secret` | `account_secrets` | - |
| Security Insights scans | `security_insights_configuration` | `account_security_insights` | - |

## AI

AI Gateway and AI Search.

| What | Module | Role variable | Plans |
| --- | --- | --- | --- |
| AI gateways | `ai_gateway` | `ai_gateways` | - |
| AI Gateway dynamic routes | `ai_gateway_dynamic_routing` | `ai_gateway_routes` | - |
| AI Search namespaces | `ai_search_namespace` | `ai_search_namespaces` | - |
| AI Search instances | `ai_search_instance` | `ai_search_instances` | - |
| AI Search tokens | `ai_search_token` | `ai_search_tokens` | - |

## Data protection

Data Loss Prevention, Cloud Access Security Broker, user risk scores and the application library.

| What | Module | Role variable | Plans |
| --- | --- | --- | --- |
| Custom DLP profiles | `zero_trust_dlp_custom_profile` | `data_protection_dlp_profiles` | - |
| Predefined DLP profiles | `zero_trust_dlp_predefined_profile` | `data_protection_dlp_predefined_profiles` | - |
| Custom DLP detections | `zero_trust_dlp_custom_entry` | `data_protection_dlp_detections` | - |
| Predefined DLP detections | `zero_trust_dlp_predefined_entry` | `data_protection_dlp_predefined_detections` | - |
| DLP detections from other services | `zero_trust_dlp_integration_entry` | `data_protection_dlp_integration_detections` | - |
| DLP datasets | `zero_trust_dlp_dataset` | `data_protection_dlp_datasets` | Enterprise |
| DLP word checks | `zero_trust_dlp_proximity_validator` | `data_protection_dlp_word_checks` | - |
| DLP data classes | `zero_trust_dlp_data_class` | `data_protection_dlp_data_classes` | - |
| DLP data tag groups | `zero_trust_dlp_data_tag_category` | `data_protection_dlp_tag_groups` | - |
| DLP data tags | `zero_trust_dlp_data_tag` | `data_protection_dlp_tags` | - |
| DLP sensitivity schemas | `zero_trust_dlp_sensitivity_group` | `data_protection_dlp_sensitivity_schemas` | - |
| DLP sensitivity levels | `zero_trust_dlp_sensitivity_level` | `data_protection_dlp_sensitivity_levels` | - |
| The order of DLP sensitivity levels | `zero_trust_dlp_sensitivity_level_order` | `data_protection_dlp_sensitivity_orders` | - |
| DLP settings | `zero_trust_dlp_settings` | `data_protection_dlp_settings` | - |
| CASB integrations | `zero_trust_casb_integration` | `data_protection_casb_integrations` | Enterprise |
| Custom CASB finding types | `zero_trust_casb_finding_type` | `data_protection_casb_finding_types` | Enterprise |
| CASB policies | `zero_trust_casb_policy` | `data_protection_casb_policies` | Enterprise |
| CASB webhooks | `zero_trust_casb_webhook` | `data_protection_casb_webhooks` | Enterprise |
| Risk behaviours | `zero_trust_risk_behavior` | `data_protection_risk_behaviours` | Enterprise |
| Risk score sharing | `zero_trust_risk_scoring_integration` | `data_protection_risk_score_integrations` | Enterprise |
| Applications in the application library | `zero_trust_resource_library_application` | `data_protection_applications` | - |

## Performance and delivery

Caching, Argo, transforms, Snippets, Cloud Connector, Web Analytics, tracing and other settings that change how content is delivered.

| What | Module | Role variable | Plans |
| --- | --- | --- | --- |
| Managed Transforms | `managed_transforms` | `delivery_managed_transforms` | - |
| URL normalization | `url_normalization_settings` | `delivery_url_normalization` | - |
| Snippets | `snippet` | `delivery_snippets` | Pro, Business, Enterprise |
| Snippet rules | `snippet_rules` | `delivery_snippet_rules` | Pro, Business, Enterprise |
| Cloud Connector rules | `cloud_connector_rules` | `delivery_cloud_connector_rules` | - |
| Argo Smart Routing | `argo_smart_routing` | `delivery_argo_smart_routing` | - |
| Tiered Cache | `argo_tiered_caching` | `delivery_tiered_cache` | - |
| Smart Tiered Cache | `tiered_cache` | `delivery_smart_tiered_cache` | - |
| Regional Tiered Cache | `regional_tiered_cache` | `delivery_regional_tiered_cache` | Enterprise |
| Cache Reserve | `zone_cache_reserve` | `delivery_cache_reserve` | - |
| Vary for Images | `zone_cache_variants` | `delivery_cache_variants` | Pro, Business, Enterprise |
| Origin cloud regions | `origin_cloud_region` | `delivery_origin_cloud_regions` | - |
| Scheduled speed tests | `observatory_scheduled_test` | `delivery_speed_tests` | - |
| Web Analytics sites | `web_analytics_site` | `delivery_web_analytics_sites` | - |
| Web Analytics rules | `web_analytics_rule` | `delivery_web_analytics_rules` | - |
| Google tag gateway | `google_tag_gateway` | `delivery_google_tag_gateway` | - |
| Zone tracing settings | `zone_tracing` | `delivery_tracing` | - |
| Zone tracing rules | `zone_tracing_rules` | `delivery_tracing_rules` | - |
| Network Error Logging | `nel_setting` | `delivery_network_error_logging` | - |
| Regional hostnames | `regional_hostname` | `delivery_regional_hostnames` | Enterprise |

## Devices

Cloudflare One Client profiles, posture checks, managed networks and Digital Experience Monitoring.

| What | Module | Role variable | Plans |
| --- | --- | --- | --- |
| The default device profile | `zero_trust_device_default_profile` | `devices_default_profile` | - |
| Device profiles | `zero_trust_device_custom_profile` | `devices_profiles` | - |
| The default local domain list | `zero_trust_device_default_profile_local_domain_fallback` | `devices_default_local_domains` | - |
| The local domain list of a device profile | `zero_trust_device_custom_profile_local_domain_fallback` | `devices_profile_local_domains` | - |
| Client certificates for devices | `zero_trust_device_default_profile_certificates` | `devices_client_certificates` | Enterprise |
| Device settings | `zero_trust_device_settings` | `devices_settings` | - |
| Device address profiles | `zero_trust_device_ip_profile` | `devices_ip_profiles` | - |
| Managed networks | `zero_trust_device_managed_networks` | `devices_managed_networks` | - |
| Device posture checks | `zero_trust_device_posture_rule` | `devices_posture_checks` | - |
| Device posture integrations | `zero_trust_device_posture_integration` | `devices_posture_integrations` | - |
| Client version groups | `zero_trust_device_deployment_groups` | `devices_deployment_groups` | - |
| Digital Experience Monitoring tests | `zero_trust_dex_test` | `devices_dex_tests` | - |
| Digital Experience Monitoring rules | `zero_trust_dex_rule` | `devices_dex_rules` | - |

## DNS

DNS records, DNSSEC, zone and account DNS settings, internal DNS views, DNS Firewall and secondary DNS.

| What | Module | Role variable | Plans |
| --- | --- | --- | --- |
| DNS records | `dns_record` | `dns_records` | - |
| DNSSEC | `zone_dnssec` | `dns_dnssec` | - |
| Zone DNS settings | `zone_dns_settings` | `dns_settings` | - |
| Account DNS settings | `account_dns_settings` | `dns_account_settings` | - |
| Internal DNS views | `account_dns_settings_internal_view` | `dns_internal_views` | Enterprise |
| DNS Firewall clusters | `dns_firewall` | `dns_firewalls` | Enterprise |
| Secondary DNS access lists | `dns_zone_transfers_acl` | `dns_transfer_acls` | Enterprise |
| Incoming zone transfers | `dns_zone_transfers_incoming` | `dns_transfer_incoming` | Enterprise |
| Outgoing zone transfers | `dns_zone_transfers_outgoing` | `dns_transfer_outgoing` | Enterprise |
| Secondary DNS peers | `dns_zone_transfers_peer` | `dns_transfer_peers` | Enterprise |
| TSIG keys | `dns_zone_transfers_tsig` | `dns_transfer_tsigs` | Enterprise |

## Email

Email Routing, Email Sending and Email security.

| What | Module | Role variable | Plans |
| --- | --- | --- | --- |
| Email Routing | `email_routing_dns` | `email_routing` | - |
| Email Routing settings | `email_routing_settings` | `email_routing_settings` | - |
| Email Routing destination addresses | `email_routing_address` | `email_routing_addresses` | - |
| Email Routing rules | `email_routing_rule` | `email_routing_rules` | - |
| The Email Routing catch-all rule | `email_routing_catch_all` | `email_routing_catch_all` | - |
| Email Sending domains | `email_sending_subdomain` | `email_sending_domains` | - |
| Email security domains | `email_security_domain` | `email_security_domains` | Enterprise |
| Email security allow policies | `email_security_allow_policy` | `email_security_allow_policies` | Enterprise |
| Email security blocked senders | `email_security_block_sender` | `email_security_blocked_senders` | Enterprise |
| Email security trusted domains | `email_security_trusted_domains` | `email_security_trusted_domains` | Enterprise |
| The Email security impersonation registry | `email_security_impersonation_registry` | `email_security_impersonation_registry` | Enterprise |

## Gateway

Cloudflare Gateway policies, lists, DNS locations, certificates and settings.

| What | Module | Role variable | Plans |
| --- | --- | --- | --- |
| Gateway policies | `zero_trust_gateway_policy` | `gateway_policies` | - |
| Gateway lists | `zero_trust_list` | `gateway_lists` | - |
| Gateway DNS locations | `zero_trust_dns_location` | `gateway_dns_locations` | - |
| Gateway settings | `zero_trust_gateway_settings` | `gateway_settings` | - |
| Gateway logging settings | `zero_trust_gateway_logging` | `gateway_logging` | - |
| Gateway certificates | `zero_trust_gateway_certificate` | - | - |
| Gateway PAC files | `zero_trust_gateway_pacfile` | `gateway_pac_files` | - |
| Gateway proxy endpoints | `zero_trust_gateway_proxy_endpoint` | `gateway_proxy_endpoints` | Enterprise |

## Load balancing

Load balancers, pools, monitors, standalone health checks and waiting rooms.

| What | Module | Role variable | Plans |
| --- | --- | --- | --- |
| Load balancing monitors | `load_balancer_monitor` | `load_balancing_monitors` | - |
| Load balancing monitor groups | `load_balancer_monitor_group` | `load_balancing_monitor_groups` | Enterprise |
| Load balancing pools | `load_balancer_pool` | `load_balancing_pools` | - |
| Load balancers | `load_balancer` | `load_balancing_load_balancers` | - |
| Standalone health checks | `healthcheck` | `load_balancing_health_checks` | Pro, Business, Enterprise |
| Waiting rooms | `waiting_room` | `load_balancing_waiting_rooms` | Business, Enterprise |
| Waiting room events | `waiting_room_event` | `load_balancing_waiting_room_events` | Enterprise |
| Waiting room bypass rules | `waiting_room_rules` | `load_balancing_waiting_room_rules` | Enterprise |
| Waiting room settings | `waiting_room_settings` | `load_balancing_waiting_room_settings` | Business, Enterprise |

## Logs

Logpush jobs, log retention and Log Explorer.

| What | Module | Role variable | Plans |
| --- | --- | --- | --- |
| Logpush jobs | `logpush_job` | `logs_logpush_jobs` | Enterprise |
| Logpush ownership challenges | `logpush_ownership_challenge` | - | Enterprise |
| Log retention | `logpull_retention` | `logs_retention` | Enterprise |
| Log Explorer datasets | `log_explorer_dataset` | `logs_explorer_datasets` | - |

## Media

Cloudflare Stream videos and live inputs, Cloudflare Images, Realtime and Media over QUIC.

| What | Module | Role variable | Plans |
| --- | --- | --- | --- |
| Stream videos | `stream` | `media_videos` | - |
| Stream audio tracks | `stream_audio_track` | `media_audio_tracks` | - |
| Stream captions | `stream_caption_language` | `media_captions` | - |
| Stream downloads | `stream_download` | `media_downloads` | - |
| Stream signing keys | `stream_key` | - | - |
| Stream live inputs | `stream_live_input` | `media_live_inputs` | - |
| Stream watermarks | `stream_watermark` | `media_watermarks` | - |
| The Stream webhook | `stream_webhook` | `media_stream_webhook` | - |
| Images | `image` | `media_images` | - |
| Image variants | `image_variant` | `media_image_variants` | - |
| Realtime SFU apps | `calls_sfu_app` | `media_realtime_apps` | - |
| Realtime TURN keys | `calls_turn_app` | `media_realtime_turn_keys` | - |
| Media over QUIC relays | `moq_relay` | `media_relays` | - |

## Network services

Magic Transit, Cloudflare WAN, Network Flow, address maps, bring your own IP and Spectrum.

| What | Module | Role variable | Plans |
| --- | --- | --- | --- |
| GRE tunnels | `magic_wan_gre_tunnel` | `network_gre_tunnels` | Enterprise |
| IPsec tunnels | `magic_wan_ipsec_tunnel` | `network_ipsec_tunnels` | Enterprise |
| Static routes | `magic_wan_static_route` | `network_static_routes` | Enterprise |
| BGP filter profiles | `magic_wan_bgp_filter_profile` | `network_bgp_filter_profiles` | Enterprise |
| Cloudflare WAN sites | `magic_transit_site` | `network_sites` | Enterprise |
| Site LANs | `magic_transit_site_lan` | `network_site_lans` | Enterprise |
| Site WANs | `magic_transit_site_wan` | `network_site_wans` | Enterprise |
| Site network policies | `magic_transit_site_acl` | `network_site_policies` | Enterprise |
| Cloudflare One Appliances | `magic_transit_connector` | `network_appliances` | Enterprise |
| Cloudflare One sites | `magic_transit_cf1_site` | `network_cloudflare_one_sites` | Enterprise |
| Network Flow configuration | `magic_network_monitoring_configuration` | `network_flow_configuration` | - |
| Network Flow rules | `magic_network_monitoring_rule` | `network_flow_rules` | - |
| Address maps | `address_map` | `network_address_maps` | Enterprise |
| Bring your own IP prefixes | `byo_ip_prefix` | `network_ip_prefixes` | Enterprise |
| Spectrum applications | `spectrum_application` | `network_spectrum_applications` | Pro, Business, Enterprise |
| Regional Services prefix bindings | `dls_prefix_binding` | `network_regional_prefixes` | Enterprise |

## Security

WAF and other rulesets, custom lists, IP access rules, bots, API Shield, Turnstile, client-side security and threat intelligence.

| What | Module | Role variable | Plans |
| --- | --- | --- | --- |
| Rulesets | `ruleset` | `security_rulesets` | - |
| Custom lists | `list` | `security_lists` | - |
| Custom list items | `list_item` | `security_list_items` | - |
| IP Access rules | `access_rule` | `security_ip_access_rules` | - |
| Zone lockdown rules | `zone_lockdown` | `security_zone_lockdowns` | Pro, Business, Enterprise |
| User Agent Blocking rules | `user_agent_blocking_rule` | `security_user_agent_rules` | - |
| Page Rules | `page_rule` | `security_page_rules` | - |
| Bot settings | `bot_management` | `security_bots` | - |
| Leaked credentials detection | `leaked_credential_check` | `security_leaked_credentials` | - |
| Leaked credentials detection locations | `leaked_credential_check_rule` | `security_leaked_credentials_locations` | Enterprise |
| Malicious upload scanning | `content_scanning` | `security_upload_scanning` | Enterprise |
| Malicious upload scanning locations | `content_scanning_expression` | `security_upload_scanning_locations` | Enterprise |
| WAF payload logging keys | `waf_payload_logging_key` | `security_payload_logging_key` | Enterprise |
| Security.txt files | `security_txt` | `security_security_txt` | - |
| Client-side security rules | `page_shield_policy` | `security_client_side_rules` | Enterprise |
| Turnstile widgets | `turnstile_widget` | `security_turnstile_widgets` | - |
| API Shield session identifiers | `api_shield` | `security_api_session_identifiers` | Enterprise |
| API Shield endpoints | `api_shield_operation` | `security_api_endpoints` | Enterprise |
| Discovered API endpoints | `api_shield_discovery_operation` | `security_api_discovered_endpoints` | Enterprise |
| API schemas | `schema_validation_schemas` | `security_api_schemas` | - |
| API schema validation settings | `schema_validation_settings` | `security_api_schema_settings` | - |
| Schema validation settings of an API endpoint | `schema_validation_operation_settings` | `security_api_endpoint_settings` | - |
| JWT validation configurations | `token_validation_config` | `security_jwt_configurations` | Enterprise |
| JWT validation rules | `token_validation_rules` | `security_jwt_rules` | Enterprise |
| AI Security for Apps | `ai_security` | `security_ai` | Enterprise |
| AI Security custom topics | `ai_security_custom_topics` | `security_ai_topics` | Enterprise |
| Precursor | `precursor` | `security_precursor` | - |
| AI crawler payment rules | `monetization_rules` | `security_monetization_rules` | - |
| Field extractors | `field_extractor` | `security_field_extractors` | Enterprise |
| Vulnerability scanner credential sets | `vulnerability_scanner_credential_set` | `security_scanner_credential_sets` | Enterprise |
| Vulnerability scanner credentials | `vulnerability_scanner_credential` | `security_scanner_credentials` | Enterprise |
| Vulnerability scanner targets | `vulnerability_scanner_target_environment` | `security_scanner_targets` | Enterprise |
| Cloudforce One requests | `cloudforce_one_request` | `security_cloudforce_one_requests` | Enterprise |
| Cloudforce One request messages | `cloudforce_one_request_message` | `security_cloudforce_one_messages` | Enterprise |
| Cloudforce One priority intelligence requirements | `cloudforce_one_request_priority` | `security_cloudforce_one_priorities` | Enterprise |

## Storage and databases

R2, D1, Hyperdrive, Workers KV, Queues and Pipelines.

| What | Module | Role variable | Plans |
| --- | --- | --- | --- |
| R2 buckets | `r2_bucket` | `storage_r2_buckets` | - |
| R2 CORS policies | `r2_bucket_cors` | `storage_r2_cors` | - |
| R2 lifecycle rules | `r2_bucket_lifecycle` | `storage_r2_lifecycles` | - |
| R2 bucket locks | `r2_bucket_lock` | `storage_r2_locks` | - |
| R2 event notifications | `r2_bucket_event_notification` | `storage_r2_notifications` | - |
| R2 incremental migration (Sippy) | `r2_bucket_sippy` | `storage_r2_migrations` | - |
| R2 custom domains | `r2_custom_domain` | `storage_r2_custom_domains` | - |
| The public r2.dev address of a bucket | `r2_managed_domain` | `storage_r2_public_addresses` | - |
| Basin Catalog | `r2_data_catalog` | `storage_r2_catalogs` | - |
| D1 databases | `d1_database` | `storage_d1_databases` | - |
| Hyperdrive configurations | `hyperdrive_config` | `storage_hyperdrive_configurations` | - |
| Queues | `queue` | `storage_queues` | - |
| Queue consumers | `queue_consumer` | `storage_queue_consumers` | - |
| Workers KV namespaces | `workers_kv_namespace` | `storage_kv_namespaces` | - |
| Workers KV values | `workers_kv` | `storage_kv_values` | - |
| Pipelines streams | `pipeline_stream` | `storage_pipeline_streams` | - |
| Pipelines sinks | `pipeline_sink` | `storage_pipeline_sinks` | - |
| Pipelines | `pipeline` | `storage_pipelines` | - |

## SSL/TLS

Edge, custom, origin and client certificates, and the TLS settings of hostnames.

| What | Module | Role variable | Plans |
| --- | --- | --- | --- |
| Universal SSL | `universal_ssl_setting` | `tls_universal_ssl` | - |
| Total TLS | `total_tls` | `tls_total_tls` | - |
| Advanced certificates | `certificate_pack` | `tls_certificates` | - |
| Custom certificates | `custom_ssl` | `tls_custom_certificates` | Business, Enterprise |
| Certificate signing requests | `custom_csr` | `tls_signing_requests` | Enterprise |
| Keyless SSL certificates | `keyless_certificate` | `tls_keyless_certificates` | Enterprise |
| Custom hostnames | `custom_hostname` | `tls_custom_hostnames` | - |
| Fallback origins for custom hostnames | `custom_hostname_fallback_origin` | `tls_fallback_origin` | - |
| MTLS certificates | `mtls_certificate` | `tls_mtls_certificates` | - |
| Hostnames that ask for client certificates | `certificate_authorities_hostname_associations` | `tls_mtls_hostnames` | - |
| Client certificates | `client_certificate` | `tls_client_certificates` | - |
| Custom origin trust stores | `custom_origin_trust_store` | `tls_origin_trust_stores` | - |
| Origin CA certificates | `origin_ca_certificate` | `tls_origin_certificates` | - |
| Zone-level Authenticated Origin Pulls | `authenticated_origin_pulls_settings` | `tls_origin_pulls` | - |
| Zone certificates for Authenticated Origin Pulls | `authenticated_origin_pulls_certificate` | `tls_origin_pull_certificates` | - |
| Hostname certificates for Authenticated Origin Pulls | `authenticated_origin_pulls_hostname_certificate` | `tls_origin_pull_hostname_certificates` | - |
| Hostname-level Authenticated Origin Pulls | `authenticated_origin_pulls` | `tls_origin_pull_hostnames` | - |
| TLS settings of a hostname | `hostname_tls_setting` | `tls_hostname_settings` | - |
| Origin TLS compliance modes | `origin_tls_compliance_modes` | `tls_origin_compliance_modes` | - |
| Automatic origin key exchange | `zone_auto_origin_tls_kex` | `tls_origin_key_exchange` | - |
| Certificate Transparency alerts | `ct_alerting` | `tls_transparency_alerts` | - |

## Tunnels and private networks

Cloudflare Tunnel, WARP Connector, private network routes and virtual networks.

| What | Module | Role variable | Plans |
| --- | --- | --- | --- |
| Cloudflare Tunnels | `zero_trust_tunnel_cloudflared` | `tunnels_cloudflared` | - |
| Cloudflare Tunnel settings | `zero_trust_tunnel_cloudflared_config` | `tunnels_cloudflared_configurations` | - |
| Private network routes | `zero_trust_tunnel_cloudflared_route` | `tunnels_routes` | - |
| Virtual networks | `zero_trust_tunnel_cloudflared_virtual_network` | `tunnels_virtual_networks` | - |
| WARP Connector tunnels | `zero_trust_tunnel_warp_connector` | `tunnels_warp_connectors` | - |
| WARP Connector settings | `zero_trust_tunnel_warp_connector_config` | `tunnels_warp_connector_configurations` | - |
| Private hostname routes | `zero_trust_network_hostname_route` | `tunnels_hostname_routes` | - |
| Device address ranges | `zero_trust_device_subnet` | `tunnels_device_subnets` | - |
| Private network settings | `zero_trust_connectivity_settings` | `tunnels_connectivity_settings` | - |

## Workers and Pages

Workers scripts, versions, routes, cron triggers, Workflows, Pages, Workers VPC, Flagship and Web3 gateways.

| What | Module | Role variable | Plans |
| --- | --- | --- | --- |
| Workers | `workers_script` | `workers_scripts` | - |
| The workers.dev address of a Worker | `workers_script_subdomain` | `workers_subdomains` | - |
| Workers cron triggers | `workers_cron_trigger` | `workers_cron_triggers` | - |
| Workers custom domains | `workers_custom_domain` | `workers_custom_domains` | - |
| Workers routes | `workers_route` | `workers_routes` | - |
| Workers without code | `worker` | `workers_workers` | - |
| Workers versions | `worker_version` | - | - |
| Workers deployments | `workers_deployment` | - | - |
| Workers for Platforms namespaces | `workers_for_platforms_dispatch_namespace` | `workers_dispatch_namespaces` | Enterprise |
| Workflows | `workflow` | `workers_workflows` | - |
| Pages projects | `pages_project` | `workers_pages_projects` | - |
| Pages custom domains | `pages_domain` | `workers_pages_domains` | - |
| Workers VPC services | `connectivity_directory_service` | `workers_vpc_services` | - |
| Flagship apps | `flagship_app` | `workers_flagship_apps` | - |
| Flagship feature flags | `flagship_flag` | `workers_flagship_flags` | - |
| Web3 gateways | `web3_hostname` | `workers_web3_hostnames` | - |

## Cloud Workload Security

Policies for the API requests that your servers and pipelines send to cloud providers.

| What | Module | Role variable | Plans |
| --- | --- | --- | --- |
| Cloud Workload Security deployments | `zero_trust_cws_deployment` | `workload_security_deployments` | - |
| Cloud Workload Security policies | `zero_trust_cws_policy` | `workload_security_policies` | - |
| Cloud Workload Security policy sets | `zero_trust_cws_policy_set` | `workload_security_policy_sets` | - |
| Cloud Workload Security workloads | `zero_trust_cws_workload` | `workload_security_workloads` | - |
| Cloud Workload Security domain lists | `zero_trust_cws_domain_acl` | `workload_security_domain_lists` | - |
| Cloud Workload Security credentials | `zero_trust_cws_basic_auth_credential` | `workload_security_credentials` | - |
| Cloud Workload Security passwords | `zero_trust_cws_basic_auth_secret` | `workload_security_passwords` | - |
| Cloud Workload Security Rego modules | `zero_trust_cws_rego_module` | `workload_security_rego_modules` | - |
| Cloud Workload Security metadata | `zero_trust_cws_rego_metadata` | `workload_security_rego_metadata` | - |
| Cloud Workload Security tenant structures | `zero_trust_cws_tenant_structure` | `workload_security_tenant_structures` | - |
| Cloud Workload Security tenant structure nodes | `zero_trust_cws_tenant_structure_node` | `workload_security_tenant_structure_nodes` | - |

## Zones

Zones, their settings, plans and holds, and custom error pages.

| What | Module | Role variable | Plans |
| --- | --- | --- | --- |
| Zones | `zone` | `zone_zones` | - |
| Zone settings | `zone_setting` | `zone_settings` | - |
| Zone holds | `zone_hold` | `zone_hold` | Enterprise |
| Zone plans | `zone_subscription` | `zone_subscription` | - |
| Custom error and challenge pages | `custom_pages` | `zone_pages` | Pro, Business, Enterprise |
| Custom error assets | `custom_page_asset` | `zone_page_assets` | Pro, Business, Enterprise |

## Terraform resources without a module

| Terraform resource | Why |
| --- | --- |
| `cloudflare_api_shield_operation_schema_validation_settings` | Cloudflare replaced this API. Use `schema_validation_operation_settings`. |
| `cloudflare_api_shield_schema` | Cloudflare replaced this API. Use `schema_validation_schemas`. |
| `cloudflare_api_shield_schema_validation_settings` | Cloudflare replaced this API. Use `schema_validation_settings`. |
| `cloudflare_cloudforce_one_request_asset` | The API takes a file upload that only makes sense during an investigation. Use the dashboard. |
| `cloudflare_filter` | Cloudflare turned this API off on 15 June 2025. Use `ruleset` with the phase `http_request_firewall_custom`. |
| `cloudflare_firewall_rule` | Cloudflare turned this API off on 15 June 2025. Use `ruleset` with the phase `http_request_firewall_custom`. |
| `cloudflare_rate_limit` | Cloudflare turned this API off on 15 June 2025. Use `ruleset` with the phase `http_ratelimit`. |
| `cloudflare_snippets` | Terraform has two resources for the same thing. Use `snippet`. |
| `cloudflare_zero_trust_dlp_entry` | Terraform has two resources for the same thing. Use `zero_trust_dlp_custom_entry`. |

## Modules that no role uses

Call these from your own playbook.

| Module | Why |
| --- | --- |
| `logpush_ownership_challenge` | It asks Cloudflare to write a new challenge file to your bucket each time. |
| `worker_version` | It is for gradual rollouts, together with `workers_deployment`. `workers_scripts` deploys a Worker in one step. |
| `workers_deployment` | It shares traffic between versions during a gradual rollout. |
| `stream_key` | Each run makes a new signing key. |
| `zero_trust_gateway_certificate` | Each run makes a new certificate. |

## Options left out

These options are in the Terraform resource and not in the module. Options that the provider marks as deprecated are left out too.

| Module | Options | Why |
| --- | --- | --- |
| `account` | `managed_by` | It only applies to accounts that a partner's platform creates. |
| `client_certificate` | `reactivate` | It undoes a removal that is still in progress. Create a new certificate. |
| `magic_transit_connector` | `provision_license` | It buys a licence. Do that in the dashboard. |
| `organization` | `parent_id` | Cloudflare refuses any change to it. |
| `r2_bucket` | `force_destroy` | Deleting a bucket that still holds objects fails, on purpose. Empty it first. |
| `secrets_store` | `force` | Deleting a store that still holds secrets fails, on purpose. Remove them first. |
| `worker` | `force` | Deleting a Worker that others depend on fails, on purpose. |
| `workers_script`, `worker_version` | `exports`, `package_dependencies` | Wrangler fills these in when it builds a Worker. |
| `workers_script` | `keep_assets`, `keep_bindings`, `bindings_inherit` | The module already keeps the assets and secrets that you leave out. |
| `worker_version` | `containers` | Containers need an image build first. Deploy those Workers with Wrangler. |
| `worker_version` | `deploy` | The `workers_deployment` module does this. |
| `zero_trust_access_service_token` | `client_secret_version` | Rotating a token is an action, not a setting. Use the `api` module or the dashboard. |
| `stream` | `direct_user` | It makes a one-time upload link. |

## Not covered yet

Neither Terraform nor this collection manages these. The list comes from comparing Cloudflare's API schema and the commands of the `cf` CLI with the modules. It leaves out one-time actions, reports and billing.

The `api` module can still read and change them, but it sends its request every time, so check first whether there is anything to do. `ansible-doc talorh.cloudflare.api` has an example.

| What | `cf` command | API path |
| --- | --- | --- |
| Access identity provider federation grants | `cf access` | `/accounts/{account_id}/access/idp_federation_grants` |
| Advanced DNS Protection rules | `cf magic-transit` | `/accounts/{account_id}/magic/advanced_dns_protection/configs/dns_protection/rules` |
| Advanced TCP Protection prefixes | `cf magic-transit` | `/accounts/{account_id}/magic/advanced_tcp_protection/configs/prefixes` |
| AI Gateway custom providers | `cf ai-gateway` | `/accounts/{account_id}/ai-gateway/custom-providers` |
| API Shield endpoint labels | `cf api-security` | `/zones/{zone_id}/api_gateway/labels/user` |
| Brand Protection queries | `cf brand-protection` | `/accounts/{account_id}/brand-protection/queries` |
| Cloudforce One rules | `cf cloudforce-one` | `/accounts/{account_id}/cloudforce-one/rules` |
| Cloudflare Network Interconnects | `cf network-interconnects` | `/accounts/{account_id}/cni/interconnects` |
| Containers | `cf containers` | `/accounts/{account_id}/containers/applications` |
| Custom nameservers of an account | `cf custom-nameservers` | `/accounts/{account_id}/custom_ns` |
| Customer Metadata Boundary | `cf logs` | `/accounts/{account_id}/logs/control/cmb/config` |
| DLP document fingerprints | `cf zero-trust` | `/accounts/{account_id}/dlp/document_fingerprints` |
| Email security content policies | `cf email-security` | `/accounts/{account_id}/email-security/settings/content_policies` |
| Event subscriptions for Queues | `cf queues` | `/accounts/{account_id}/event_subscriptions/subscriptions` |
| Fraud detection settings | `cf fraud` | `/zones/{zone_id}/fraud_detection/settings` |
| Image signing keys | `cf images` | `/accounts/{account_id}/images/v1/keys` |
| Pay per crawl | `cf pay-per-crawl` | `/zones/{zone_id}/pay-per-crawl/configuration` |
| Permission resource groups | `cf iam` | `/accounts/{account_id}/iam/resource_groups` |
| Registrar domains | `cf registrar` | `/accounts/{account_id}/registrar/registrations` |
| Resource tags | `cf tags` | `/accounts/{account_id}/tags` |
| Smart Shield | `cf smart-shield` | `/zones/{zone_id}/smart_shield` |
| Vectorize indexes | `cf vectorize` | `/accounts/{account_id}/vectorize/v2/indexes` |
| Workers Builds triggers | `cf builds` | `/accounts/{account_id}/builds/triggers` |
| Workers observability destinations | `cf observability` | `/accounts/{account_id}/workers/observability/destinations` |
| Zaraz | `cf zaraz` | `/zones/{zone_id}/settings/zaraz/config` |
| Zero Trust SSH command logging key | `cf zero-trust` | `/accounts/{account_id}/gateway/audit_ssh_settings` |
