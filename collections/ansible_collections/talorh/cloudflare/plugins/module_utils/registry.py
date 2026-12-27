# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.
"""Every resource this collection manages: how to find it, and what its options are.

builtin     values that mark objects Cloudflare makes itself, as {API field: [value, ...]}
definition  see resource.py
handler     the class that manages the resource, when it isn't Resource
every       options in the path, and where to find every value they can have
only        values an object must have for its module to manage it, in the same form as builtin
"""

from __future__ import annotations

from ansible_collections.talorh.cloudflare.plugins.module_utils import (
    access,
    accounts,
    certificates,
    data_protection,
    delivery,
    dns,
    email_routing,
    lists,
    media,
    network,
    rulesets,
    security,
    storage,
    workers,
    zero_trust,
)

REGISTRY = {
    "access_rule": {
        "definition": {
            "name": "access_rule",
            "fields": {
                "configuration": {"fields": {"target": {"nocase": True}, "value": {"nocase": True}}},
                "mode": {"nocase": True},
                "notes": {},
            },
            "create": ["POST", "/{scope}/firewall/access_rules/rules"],
            "read": ["GET", "/{scope}/firewall/access_rules/rules/{id}"],
            "update": ["PATCH", "/{scope}/firewall/access_rules/rules/{id}"],
            "delete": ["DELETE", "/{scope}/firewall/access_rules/rules/{id}"],
            "list": "/{scope}/firewall/access_rules/rules",
            "match": ["configuration"],
            "query": {"configuration.value": "configuration.value", "configuration.target": "configuration.target"},
            "required": ["configuration", "mode"],
            "immutable": ["configuration"],
        },
        "handler": security.AccessRule,
    },
    "account": {
        "definition": {
            "name": "account",
            "fields": {
                "name": {},
                "settings": {"fields": {"abuse_contact_email": {}, "enforce_twofactor": {}}},
                "standalone": {"hidden": True},
                "type": {"nocase": True},
                "unit": {"hidden": True, "fields": {"id": {}}},
            },
            "create": ["POST", "/accounts"],
            "read": ["GET", "/accounts/{id}"],
            "update": ["PUT", "/accounts/{id}"],
            "delete": ["DELETE", "/accounts/{id}"],
            "list": "/accounts",
            "match": ["name"],
            "query": {"name": "name"},
            "required": ["name"],
            "immutable": ["unit"],
        },
        "handler": accounts.Account,
    },
    "account_dns_settings": {
        "definition": {
            "name": "account_dns_settings",
            "fields": {
                "enforce_dns_only": {},
                "zone_defaults": {
                    "fields": {
                        "flatten_all_cnames": {},
                        "internal_dns": {"fields": {"reference_zone_id": {"ref": "zone"}}},
                        "multi_provider": {},
                        "nameservers": {"fields": {"type": {"nocase": True}}},
                        "ns_ttl": {},
                        "secondary_overrides": {},
                        "soa": {
                            "fields": {
                                "expire": {},
                                "min_ttl": {},
                                "mname": {},
                                "refresh": {},
                                "retry": {},
                                "rname": {},
                                "ttl": {},
                            }
                        },
                        "zone_mode": {"nocase": True},
                    }
                },
            },
            "create": ["PATCH", "/accounts/{account_id}/dns_settings"],
            "read": ["GET", "/accounts/{account_id}/dns_settings"],
            "update": ["PATCH", "/accounts/{account_id}/dns_settings"],
            "targets": {"zone": {"label": "zone", "list": "/zones", "name": "name", "id": "id"}},
        }
    },
    "account_dns_settings_internal_view": {
        "definition": {
            "name": "account_dns_settings_internal_view",
            "fields": {"name": {}, "zones": {"unordered": True, "ref": "zone"}},
            "create": ["POST", "/accounts/{account_id}/dns_settings/views"],
            "read": ["GET", "/accounts/{account_id}/dns_settings/views/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/dns_settings/views/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/dns_settings/views/{id}"],
            "list": "/accounts/{account_id}/dns_settings/views",
            "match": ["name"],
            "query": {"name": "name"},
            "required": ["name", "zones"],
            "targets": {"zone": {"label": "zone", "list": "/zones", "name": "name", "id": "id"}},
        }
    },
    "account_member": {
        "definition": {
            "name": "account_member",
            "fields": {
                "email": {"nocase": True},
                "policies": {
                    "unordered": True,
                    "fields": {
                        "access": {"nocase": True},
                        "permission_groups": {"unordered": True, "fields": {"id": {"ref": "permission_group"}}},
                        "resource_groups": {"unordered": True, "fields": {"id": {"ref": "resource_group"}}},
                    },
                },
                "roles": {"unordered": True, "hidden": True, "pick": "id"},
                "status": {"hidden": True, "nocase": True},
            },
            "create": ["POST", "/accounts/{account_id}/members"],
            "read": ["GET", "/accounts/{account_id}/members/{id}"],
            "update": ["PUT", "/accounts/{account_id}/members/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/members/{id}"],
            "list": "/accounts/{account_id}/members",
            "match": ["email"],
            "required": ["email"],
            "immutable": ["email", "status"],
            "targets": {
                "permission_group": {
                    "label": "permission group",
                    "list": "/accounts/{account_id}/iam/permission_groups",
                    "name": "name",
                    "id": "id",
                },
                "resource_group": {
                    "label": "resource group",
                    "list": "/accounts/{account_id}/iam/resource_groups",
                    "name": "name",
                    "id": "id",
                },
            },
        },
        "handler": accounts.Member,
    },
    "account_subscription": {
        "definition": {
            "name": "account_subscription",
            "fields": {"frequency": {"nocase": True}, "rate_plan": {"fields": {"id": {}, "scope": {}}}},
            "create": ["POST", "/accounts/{account_id}/subscriptions"],
            "update": ["PUT", "/accounts/{account_id}/subscriptions/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/subscriptions/{id}"],
            "list": "/accounts/{account_id}/subscriptions",
            "match": ["rate_plan"],
            "required": ["rate_plan"],
        }
    },
    "account_token": {
        "definition": {
            "name": "account_token",
            "fields": {
                "condition": {
                    "fields": {"request_ip": {"fields": {"in": {"unordered": True}, "not_in": {"unordered": True}}}}
                },
                "expires_on": {},
                "name": {},
                "not_before": {},
                "policies": {
                    "unordered": True,
                    "fields": {
                        "effect": {"nocase": True},
                        "permission_groups": {"unordered": True, "fields": {"id": {}}},
                        "resources": {"map": True},
                    },
                },
                "status": {"nocase": True},
            },
            "create": ["POST", "/accounts/{account_id}/tokens"],
            "read": ["GET", "/accounts/{account_id}/tokens/{id}"],
            "update": ["PUT", "/accounts/{account_id}/tokens/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/tokens/{id}"],
            "list": "/accounts/{account_id}/tokens",
            "match": ["name"],
            "required": ["name", "policies"],
        },
        "handler": accounts.AccountToken,
    },
    "address_map": {
        "definition": {
            "name": "address_map",
            "fields": {
                "default_sni": {},
                "description": {},
                "enabled": {},
                "ips": {"unordered": True, "hidden": True},
                "memberships": {"unordered": True, "fields": {"identifier": {}, "kind": {"nocase": True}}},
            },
            "create": ["POST", "/accounts/{account_id}/addressing/address_maps"],
            "read": ["GET", "/accounts/{account_id}/addressing/address_maps/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/addressing/address_maps/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/addressing/address_maps/{id}"],
            "list": "/accounts/{account_id}/addressing/address_maps",
            "match": ["description"],
            "defaults": {"enabled": False},
        },
        "handler": network.AddressMap,
    },
    "ai_gateway": {
        "definition": {
            "name": "ai_gateway",
            "fields": {
                "authentication": {},
                "byok_only": {},
                "cache_invalidate_on_update": {},
                "cache_ttl": {},
                "collect_logs": {},
                "dlp": {
                    "fields": {
                        "action": {"nocase": True},
                        "enabled": {},
                        "policies": {
                            "fields": {
                                "action": {"nocase": True},
                                "check": {"nocase": True},
                                "enabled": {},
                                "id": {},
                                "profiles": {},
                            }
                        },
                        "profiles": {},
                    }
                },
                "guardrails": {
                    "fields": {
                        "prompt": {
                            "fields": {
                                "p1": {"wire": "P1", "nocase": True},
                                "s1": {"wire": "S1", "nocase": True},
                                "s10": {"wire": "S10", "nocase": True},
                                "s11": {"wire": "S11", "nocase": True},
                                "s12": {"wire": "S12", "nocase": True},
                                "s13": {"wire": "S13", "nocase": True},
                                "s14": {"wire": "S14", "nocase": True},
                                "s2": {"wire": "S2", "nocase": True},
                                "s3": {"wire": "S3", "nocase": True},
                                "s4": {"wire": "S4", "nocase": True},
                                "s5": {"wire": "S5", "nocase": True},
                                "s6": {"wire": "S6", "nocase": True},
                                "s7": {"wire": "S7", "nocase": True},
                                "s8": {"wire": "S8", "nocase": True},
                                "s9": {"wire": "S9", "nocase": True},
                            }
                        },
                        "response": {
                            "fields": {
                                "p1": {"wire": "P1", "nocase": True},
                                "s1": {"wire": "S1", "nocase": True},
                                "s10": {"wire": "S10", "nocase": True},
                                "s11": {"wire": "S11", "nocase": True},
                                "s12": {"wire": "S12", "nocase": True},
                                "s13": {"wire": "S13", "nocase": True},
                                "s14": {"wire": "S14", "nocase": True},
                                "s2": {"wire": "S2", "nocase": True},
                                "s3": {"wire": "S3", "nocase": True},
                                "s4": {"wire": "S4", "nocase": True},
                                "s5": {"wire": "S5", "nocase": True},
                                "s6": {"wire": "S6", "nocase": True},
                                "s7": {"wire": "S7", "nocase": True},
                                "s8": {"wire": "S8", "nocase": True},
                                "s9": {"wire": "S9", "nocase": True},
                            }
                        },
                    }
                },
                "id": {},
                "log_classification": {},
                "log_management": {},
                "log_management_strategy": {"nocase": True},
                "logpush": {},
                "logpush_public_key": {},
                "multiprovider_enabled": {},
                "otel": {
                    "fields": {
                        "authorization": {"secret": True},
                        "content_type": {"nocase": True, "default": "json"},
                        "headers": {"map": True},
                        "url": {},
                    }
                },
                "rate_limiting_interval": {},
                "rate_limiting_limit": {},
                "rate_limiting_technique": {"nocase": True},
                "retry_backoff": {"nocase": True},
                "retry_delay": {},
                "retry_max_attempts": {},
                "spend_limits": {
                    "fields": {
                        "enabled": {},
                        "rules": {
                            "fields": {
                                "enabled": {"default": True},
                                "id": {"default": "00000000"},
                                "limit": {},
                                "limit_type": {"wire": "limitType", "nocase": True},
                                "metadata": {"map": True, "fields": {"mode": {"nocase": True}, "values": {}}},
                                "model": {"fields": {"mode": {"nocase": True}, "values": {}}},
                                "technique": {"nocase": True, "default": "sliding"},
                                "window": {},
                                "provider": {"fields": {"mode": {"nocase": True}, "values": {}}},
                            }
                        },
                    }
                },
                "store_id": {"ref": "secrets_store"},
                "stripe": {
                    "fields": {
                        "authorization": {"secret": True, "needed": True},
                        "usage_events": {"fields": {"payload": {}}},
                    }
                },
                "workers_ai_billing_mode": {"nocase": True},
                "zdr": {},
            },
            "create": ["POST", "/accounts/{account_id}/ai-gateway/gateways"],
            "read": ["GET", "/accounts/{account_id}/ai-gateway/gateways/{id}"],
            "update": ["PUT", "/accounts/{account_id}/ai-gateway/gateways/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/ai-gateway/gateways/{id}"],
            "list": "/accounts/{account_id}/ai-gateway/gateways",
            "defaults": {
                "cache_invalidate_on_update": False,
                "cache_ttl": 0,
                "collect_logs": True,
                "rate_limiting_interval": 0,
                "rate_limiting_limit": 0,
            },
            "targets": {
                "secrets_store": {
                    "label": "secrets store",
                    "list": "/accounts/{account_id}/secrets_store/stores",
                    "name": "name",
                    "id": "id",
                }
            },
        }
    },
    "ai_gateway_dynamic_routing": {
        "definition": {
            "name": "ai_gateway_dynamic_routing",
            "fields": {
                "elements": {
                    "fields": {
                        "id": {},
                        "outputs": {
                            "fields": {
                                "element_id": {"wire": "elementId"},
                                "fallback": {"fields": {"element_id": {"wire": "elementId"}}},
                                "false": {"fields": {"element_id": {"wire": "elementId"}}},
                                "next": {"fields": {"element_id": {"wire": "elementId"}}},
                                "success": {"fields": {"element_id": {"wire": "elementId"}}},
                                "true": {"fields": {"element_id": {"wire": "elementId"}}},
                            }
                        },
                        "properties": {
                            "fields": {
                                "conditions": {},
                                "key": {},
                                "limit": {},
                                "limit_type": {"wire": "limitType", "nocase": True},
                                "model": {},
                                "retries": {},
                                "timeout": {},
                                "window": {},
                                "provider": {},
                            }
                        },
                        "type": {"nocase": True},
                    }
                },
                "name": {},
            },
            "create": ["POST", "/accounts/{account_id}/ai-gateway/gateways/{gateway_id}/routes"],
            "read": ["GET", "/accounts/{account_id}/ai-gateway/gateways/{gateway_id}/routes/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/ai-gateway/gateways/{gateway_id}/routes/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/ai-gateway/gateways/{gateway_id}/routes/{id}"],
            "list": "/accounts/{account_id}/ai-gateway/gateways/{gateway_id}/routes",
            "match": ["name"],
            "required": ["elements", "name"],
        },
        "handler": media.DynamicRoute,
        "every": {"gateway_id": {"label": "gateway", "list": "/accounts/{account_id}/ai-gateway/gateways", "id": "id"}},
    },
    "ai_search_instance": {
        "definition": {
            "name": "ai_search_instance",
            "fields": {
                "ai_gateway_id": {},
                "aisearch_model": {"wire": "ai_search_model"},
                "cache": {},
                "cache_threshold": {"nocase": True},
                "cache_ttl": {},
                "chunk": {"hidden": True},
                "chunk_overlap": {},
                "chunk_size": {},
                "custom_metadata": {"fields": {"data_type": {"nocase": True}, "field_name": {}}},
                "embedding_model": {},
                "fusion_method": {"nocase": True},
                "hybrid_search_enabled": {},
                "id": {},
                "index_method": {"fields": {"keyword": {}, "vector": {}}},
                "indexing_options": {
                    "fields": {"file_summary": {}, "keyword_tokenizer": {"nocase": True}, "use_ocr": {}}
                },
                "max_num_results": {},
                "metadata": {
                    "fields": {
                        "created_from_aisearch_wizard": {},
                        "created_from_emdash_plugin": {"fields": {"type": {"nocase": True}, "version": {}}},
                        "worker_domain": {},
                    }
                },
                "paused": {},
                "public_endpoint_params": {
                    "fields": {
                        "authorized_hosts": {},
                        "chat_completions_endpoint": {"fields": {"disabled": {}}},
                        "custom_domains": {},
                        "default_domain_enabled": {},
                        "enabled": {},
                        "mcp": {"fields": {"description": {}, "disabled": {}}},
                        "rate_limit": {"fields": {"period_ms": {}, "requests": {}, "technique": {"nocase": True}}},
                        "search_endpoint": {"fields": {"disabled": {}}},
                    }
                },
                "reranking": {},
                "reranking_model": {},
                "retrieval_options": {
                    "fields": {
                        "boost_by": {"fields": {"direction": {"nocase": True, "kept": True}, "field": {}}},
                        "keyword_match_mode": {"nocase": True},
                    }
                },
                "rewrite_model": {},
                "rewrite_query": {},
                "score_threshold": {},
                "source": {},
                "source_params": {
                    "fields": {
                        "d1": {"fields": {"query": {}, "template": {"nocase": True}}},
                        "exclude_items": {},
                        "include_items": {},
                        "prefix": {},
                        "r2_jurisdiction": {},
                        "web_crawler": {
                            "fields": {
                                "discover_options": {
                                    "fields": {
                                        "depth": {},
                                        "include_external_links": {},
                                        "include_subdomains": {},
                                        "limit": {},
                                        "max_age": {},
                                        "source": {"nocase": True},
                                    }
                                },
                                "parse_options": {
                                    "fields": {
                                        "browser_rendering_wait_until": {"nocase": True},
                                        "content_selector": {"fields": {"path": {}, "selector": {}}},
                                        "include_headers": {"map": True},
                                        "include_images": {},
                                        "specific_sitemaps": {},
                                        "use_browser_rendering": {},
                                    }
                                },
                                "parse_type": {"nocase": True},
                            }
                        },
                    }
                },
                "summarization": {"hidden": True},
                "summarization_model": {"hidden": True},
                "sync_interval": {},
                "system_prompt_aisearch": {"wire": "system_prompt_ai_search", "hidden": True},
                "system_prompt_index_summarization": {"hidden": True},
                "system_prompt_rewrite_query": {"hidden": True},
                "token_id": {"ref": "search_token"},
                "type": {"nocase": True},
            },
            "create": ["POST", "/accounts/{account_id}/ai-search/namespaces/{namespace}/instances"],
            "read": ["GET", "/accounts/{account_id}/ai-search/namespaces/{namespace}/instances/{id}"],
            "update": ["PUT", "/accounts/{account_id}/ai-search/namespaces/{namespace}/instances/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/ai-search/namespaces/{namespace}/instances/{id}"],
            "list": "/accounts/{account_id}/ai-search/namespaces/{namespace}/instances",
            "immutable": ["hybrid_search_enabled", "type"],
            "defaults": {
                "cache": True,
                "cache_threshold": "close_enough",
                "cache_ttl": 172800,
                "chunk": True,
                "chunk_overlap": 10,
                "fusion_method": "rrf",
                "max_num_results": 10,
                "reranking": False,
                "rewrite_query": False,
                "summarization": False,
            },
            "targets": {
                "search_token": {
                    "label": "AI Search token",
                    "list": "/accounts/{account_id}/ai-search/tokens",
                    "name": "name",
                    "id": "id",
                }
            },
        },
        "every": {
            "namespace": {"label": "namespace", "list": "/accounts/{account_id}/ai-search/namespaces", "id": "name"}
        },
    },
    "ai_search_namespace": {
        "definition": {
            "name": "ai_search_namespace",
            "fields": {
                "description": {},
                "public_endpoint_params": {
                    "fields": {
                        "authorized_hosts": {"unordered": True},
                        "chat_completions_endpoint": {"fields": {"disabled": {}}},
                        "custom_domains": {"unordered": True},
                        "default_domain_enabled": {},
                        "enabled": {},
                        "instances_allowed": {"unordered": True},
                        "mcp": {"fields": {"description": {}, "disabled": {}}},
                        "rate_limit": {"fields": {"period_ms": {}, "requests": {}, "technique": {"nocase": True}}},
                        "search_endpoint": {"fields": {"disabled": {}}},
                    }
                },
                "name": {},
            },
            "create": ["POST", "/accounts/{account_id}/ai-search/namespaces"],
            "update": ["PUT", "/accounts/{account_id}/ai-search/namespaces/{name}"],
            "delete": ["DELETE", "/accounts/{account_id}/ai-search/namespaces/{name}"],
            "list": "/accounts/{account_id}/ai-search/namespaces",
            "id": "name",
            "match": ["name"],
        }
    },
    "ai_search_token": {
        "definition": {
            "name": "ai_search_token",
            "fields": {"cf_api_id": {}, "cf_api_key": {"secret": True, "needed": True}, "legacy": {}, "name": {}},
            "create": ["POST", "/accounts/{account_id}/ai-search/tokens"],
            "read": ["GET", "/accounts/{account_id}/ai-search/tokens/{id}"],
            "update": ["PUT", "/accounts/{account_id}/ai-search/tokens/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/ai-search/tokens/{id}"],
            "list": "/accounts/{account_id}/ai-search/tokens",
            "match": ["name"],
            "required": ["cf_api_id", "cf_api_key", "name"],
            "defaults": {"legacy": True},
        }
    },
    "ai_security": {
        "definition": {
            "name": "ai_security",
            "fields": {"enabled": {}},
            "create": ["PUT", "/zones/{zone_id}/ai-security/settings"],
            "read": ["GET", "/zones/{zone_id}/ai-security/settings"],
            "update": ["PUT", "/zones/{zone_id}/ai-security/settings"],
        }
    },
    "ai_security_custom_topics": {
        "definition": {
            "name": "ai_security_custom_topics",
            "fields": {"topics": {"unordered": True, "fields": {"label": {}, "topic": {}}}},
            "create": ["PUT", "/zones/{zone_id}/ai-security/custom-topics"],
            "read": ["GET", "/zones/{zone_id}/ai-security/custom-topics"],
            "update": ["PUT", "/zones/{zone_id}/ai-security/custom-topics"],
        }
    },
    "api_shield": {
        "definition": {
            "name": "api_shield",
            "fields": {
                "auth_id_characteristics": {"unordered": True, "fields": {"name": {}, "type": {"nocase": True}}}
            },
            "create": ["PUT", "/zones/{zone_id}/api_gateway/configuration"],
            "read": ["GET", "/zones/{zone_id}/api_gateway/configuration"],
            "update": ["PUT", "/zones/{zone_id}/api_gateway/configuration"],
            "required": ["auth_id_characteristics"],
        }
    },
    "api_shield_discovery_operation": {
        "definition": {
            "name": "api_shield_discovery_operation",
            "fields": {"review_state": {"wire": "state", "nocase": True}},
            "create": ["PATCH", "/zones/{zone_id}/api_gateway/discovery/operations/{discovery_id}"],
            "read": ["GET", "/zones/{zone_id}/api_gateway/discovery/operations/{discovery_id}"],
            "update": ["PATCH", "/zones/{zone_id}/api_gateway/discovery/operations/{discovery_id}"],
            "required": ["review_state"],
        }
    },
    "api_shield_operation": {
        "definition": {
            "name": "api_shield_operation",
            "fields": {"endpoint": {}, "host": {"nocase": True}, "method": {"nocase": True}},
            "create": ["POST", "/zones/{zone_id}/api_gateway/operations/item"],
            "read": ["GET", "/zones/{zone_id}/api_gateway/operations/{id}"],
            "delete": ["DELETE", "/zones/{zone_id}/api_gateway/operations/{id}"],
            "list": "/zones/{zone_id}/api_gateway/operations",
            "id": "operation_id",
            "match": ["method", "host", "endpoint"],
            "required": ["endpoint", "host", "method"],
            "immutable": ["endpoint", "host", "method"],
        }
    },
    "api_token": {
        "definition": {
            "name": "api_token",
            "fields": {
                "condition": {
                    "fields": {"request_ip": {"fields": {"in": {"unordered": True}, "not_in": {"unordered": True}}}}
                },
                "expires_on": {},
                "name": {},
                "not_before": {},
                "policies": {
                    "unordered": True,
                    "fields": {
                        "effect": {"nocase": True},
                        "permission_groups": {"unordered": True, "fields": {"id": {}}},
                        "resources": {"map": True},
                    },
                },
                "status": {"nocase": True},
            },
            "create": ["POST", "/user/tokens"],
            "read": ["GET", "/user/tokens/{id}"],
            "update": ["PUT", "/user/tokens/{id}"],
            "delete": ["DELETE", "/user/tokens/{id}"],
            "list": "/user/tokens",
            "match": ["name"],
            "required": ["name", "policies"],
        },
        "handler": accounts.UserToken,
    },
    "argo_smart_routing": {
        "definition": {
            "name": "argo_smart_routing",
            "fields": {"value": {"nocase": True}},
            "create": ["PATCH", "/zones/{zone_id}/argo/smart_routing"],
            "read": ["GET", "/zones/{zone_id}/argo/smart_routing"],
            "update": ["PATCH", "/zones/{zone_id}/argo/smart_routing"],
            "required": ["value"],
        }
    },
    "argo_tiered_caching": {
        "definition": {
            "name": "argo_tiered_caching",
            "fields": {"value": {"nocase": True}},
            "create": ["PATCH", "/zones/{zone_id}/argo/tiered_caching"],
            "read": ["GET", "/zones/{zone_id}/argo/tiered_caching"],
            "update": ["PATCH", "/zones/{zone_id}/argo/tiered_caching"],
            "required": ["value"],
        }
    },
    "authenticated_origin_pulls": {
        "definition": {
            "name": "authenticated_origin_pulls",
            "fields": {"cert_id": {}, "enabled": {}, "hostname": {}},
            "create": ["PUT", "/zones/{zone_id}/origin_tls_client_auth/hostnames"],
            "read": ["GET", "/zones/{zone_id}/origin_tls_client_auth/hostnames/{hostname}"],
            "update": ["PUT", "/zones/{zone_id}/origin_tls_client_auth/hostnames"],
            "delete": ["PUT", "/zones/{zone_id}/origin_tls_client_auth/hostnames"],
            "list": "/zones/{zone_id}/origin_tls_client_auth/hostnames",
            "id": "hostname",
            "required": ["cert_id", "enabled"],
            "gone": {"enabled": [None]},
            "dead": {"status": ["deleted", "pending_deletion"]},
        },
        "handler": certificates.OriginPullHostname,
    },
    "authenticated_origin_pulls_certificate": {
        "definition": {
            "name": "authenticated_origin_pulls_certificate",
            "fields": {"certificate": {}, "private_key": {"secret": True, "needed": True}},
            "create": ["POST", "/zones/{zone_id}/origin_tls_client_auth"],
            "read": ["GET", "/zones/{zone_id}/origin_tls_client_auth/{id}"],
            "delete": ["DELETE", "/zones/{zone_id}/origin_tls_client_auth/{id}"],
            "list": "/zones/{zone_id}/origin_tls_client_auth",
            "match": ["certificate"],
            "required": ["certificate", "private_key"],
            "immutable": ["certificate"],
            "dead": {"status": ["deleted", "pending_deletion"]},
        }
    },
    "authenticated_origin_pulls_hostname_certificate": {
        "definition": {
            "name": "authenticated_origin_pulls_hostname_certificate",
            "fields": {"certificate": {}, "private_key": {"secret": True, "needed": True}},
            "create": ["POST", "/zones/{zone_id}/origin_tls_client_auth/hostnames/certificates"],
            "read": ["GET", "/zones/{zone_id}/origin_tls_client_auth/hostnames/certificates/{id}"],
            "delete": ["DELETE", "/zones/{zone_id}/origin_tls_client_auth/hostnames/certificates/{id}"],
            "list": "/zones/{zone_id}/origin_tls_client_auth/hostnames/certificates",
            "match": ["certificate"],
            "required": ["certificate", "private_key"],
            "immutable": ["certificate", "private_key"],
            "dead": {"status": ["deleted", "pending_deletion"]},
        }
    },
    "authenticated_origin_pulls_settings": {
        "definition": {
            "name": "authenticated_origin_pulls_settings",
            "fields": {"enabled": {}},
            "create": ["PUT", "/zones/{zone_id}/origin_tls_client_auth/settings"],
            "read": ["GET", "/zones/{zone_id}/origin_tls_client_auth/settings"],
            "update": ["PUT", "/zones/{zone_id}/origin_tls_client_auth/settings"],
            "required": ["enabled"],
        }
    },
    "bot_management": {
        "definition": {
            "name": "bot_management",
            "fields": {
                "ai_agents": {
                    "fields": {
                        "anthropic_agent": {"nocase": True},
                        "google_agent": {"nocase": True},
                        "instinct": {"nocase": True},
                        "muse": {"nocase": True},
                        "openai_agent": {"nocase": True},
                    }
                },
                "ai_bots_migration_opt_out": {},
                "ai_bots_protection": {"nocase": True},
                "ai_training": {"nocase": True},
                "ai_user": {"nocase": True},
                "aisearch": {"wire": "ai_search", "nocase": True},
                "auto_update_model": {},
                "bm_cookie_enabled": {},
                "bot_preference_sync_enabled": {},
                "cf_robots_variant": {"nocase": True},
                "content_bots_protection": {"nocase": True},
                "crawler_protection": {"nocase": True},
                "enable_js": {},
                "fight_mode": {},
                "is_robots_txt_managed": {},
                "jsd_api_results_enabled": {},
                "optimize_wordpress": {},
                "sbfm_definitely_automated": {"nocase": True},
                "sbfm_likely_automated": {"nocase": True},
                "sbfm_static_resource_protection": {},
                "sbfm_verified_bots": {"nocase": True},
                "suppress_session_score": {},
            },
            "create": ["PUT", "/zones/{zone_id}/bot_management"],
            "read": ["GET", "/zones/{zone_id}/bot_management"],
            "update": ["PUT", "/zones/{zone_id}/bot_management"],
            "defaults": {"ai_bots_migration_opt_out": False, "is_robots_txt_managed": False},
            "partial": True,
        }
    },
    "byo_ip_prefix": {
        "definition": {
            "name": "byo_ip_prefix",
            "fields": {
                "asn": {},
                "cidr": {},
                "delegate_loa_creation": {"hidden": True},
                "description": {},
                "loa_document_id": {},
            },
            "create": ["POST", "/accounts/{account_id}/addressing/prefixes"],
            "read": ["GET", "/accounts/{account_id}/addressing/prefixes/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/addressing/prefixes/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/addressing/prefixes/{id}"],
            "list": "/accounts/{account_id}/addressing/prefixes",
            "match": ["cidr"],
            "required": ["asn", "cidr"],
            "immutable": ["asn", "cidr", "delegate_loa_creation", "loa_document_id"],
            "defaults": {"delegate_loa_creation": False},
        }
    },
    "calls_sfu_app": {
        "definition": {
            "name": "calls_sfu_app",
            "fields": {"name": {}},
            "create": ["POST", "/accounts/{account_id}/calls/apps"],
            "read": ["GET", "/accounts/{account_id}/calls/apps/{id}"],
            "update": ["PUT", "/accounts/{account_id}/calls/apps/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/calls/apps/{id}"],
            "list": "/accounts/{account_id}/calls/apps",
            "id": "uid",
            "match": ["name"],
            "required": ["name"],
        }
    },
    "calls_turn_app": {
        "definition": {
            "name": "calls_turn_app",
            "fields": {"name": {}},
            "create": ["POST", "/accounts/{account_id}/calls/turn_keys"],
            "read": ["GET", "/accounts/{account_id}/calls/turn_keys/{id}"],
            "update": ["PUT", "/accounts/{account_id}/calls/turn_keys/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/calls/turn_keys/{id}"],
            "list": "/accounts/{account_id}/calls/turn_keys",
            "id": "uid",
            "match": ["name"],
            "required": ["name"],
        }
    },
    "certificate_authorities_hostname_associations": {
        "definition": {
            "name": "certificate_authorities_hostname_associations",
            "fields": {
                "hostnames": {"unordered": True},
                "mtls_certificate_id": {"hidden": True, "ref": "mtls_certificate"},
            },
            "create": ["PUT", "/zones/{zone_id}/certificate_authorities/hostname_associations"],
            "read": ["GET", "/zones/{zone_id}/certificate_authorities/hostname_associations"],
            "update": ["PUT", "/zones/{zone_id}/certificate_authorities/hostname_associations"],
            "required": ["hostnames"],
            "read_query": {"mtls_certificate_id": "mtls_certificate_id"},
            "targets": {
                "mtls_certificate": {
                    "label": "mTLS certificate",
                    "list": "/accounts/{account_id}/mtls_certificates",
                    "name": "name",
                    "id": "id",
                }
            },
        }
    },
    "certificate_pack": {
        "definition": {
            "name": "certificate_pack",
            "fields": {
                "certificate_authority": {"nocase": True},
                "cloudflare_branding": {"hidden": True},
                "hosts": {"unordered": True},
                "type": {"nocase": True},
                "validation_method": {"nocase": True},
                "validity_days": {},
            },
            "create": ["POST", "/zones/{zone_id}/ssl/certificate_packs/order"],
            "read": ["GET", "/zones/{zone_id}/ssl/certificate_packs/{id}"],
            "delete": ["DELETE", "/zones/{zone_id}/ssl/certificate_packs/{id}"],
            "list": "/zones/{zone_id}/ssl/certificate_packs",
            "match": ["type", "hosts", "certificate_authority"],
            "required": ["type", "hosts", "certificate_authority", "validation_method", "validity_days"],
            "immutable": [
                "certificate_authority",
                "cloudflare_branding",
                "hosts",
                "type",
                "validation_method",
                "validity_days",
            ],
            "dead": {"status": ["deleted", "pending_deletion", "deletion_timed_out"]},
            "list_query": {"status": "all"},
        },
        "only": {"type": ["advanced"]},
    },
    "client_certificate": {
        "definition": {
            "name": "client_certificate",
            "fields": {"csr": {}, "validity_days": {}},
            "create": ["POST", "/zones/{zone_id}/client_certificates"],
            "read": ["GET", "/zones/{zone_id}/client_certificates/{id}"],
            "update": ["PATCH", "/zones/{zone_id}/client_certificates/{id}"],
            "delete": ["DELETE", "/zones/{zone_id}/client_certificates/{id}"],
            "list": "/zones/{zone_id}/client_certificates",
            "match": ["csr"],
            "required": ["csr", "validity_days"],
            "immutable": ["csr", "validity_days"],
            "dead": {"status": ["revoked", "pending_revocation"]},
        }
    },
    "cloud_connector_rules": {
        "definition": {
            "name": "cloud_connector_rules",
            "fields": {
                "rules": {
                    "fields": {
                        "cloud_connector_rules_provider": {"wire": "provider", "nocase": True},
                        "description": {},
                        "enabled": {},
                        "expression": {},
                        "parameters": {"fields": {"host": {}}},
                    }
                }
            },
            "create": ["PUT", "/zones/{zone_id}/cloud_connector/rules"],
            "read": ["GET", "/zones/{zone_id}/cloud_connector/rules"],
            "update": ["PUT", "/zones/{zone_id}/cloud_connector/rules"],
            "delete": ["PUT", "/zones/{zone_id}/cloud_connector/rules", []],
            "required": ["rules"],
            "gone": {"rules": [[]]},
            "whole": "rules",
            "missing": [10003],
        }
    },
    "cloudforce_one_request": {
        "definition": {
            "name": "cloudforce_one_request",
            "fields": {
                "content": {},
                "priority": {"hidden": True},
                "request_type": {"hidden": True},
                "summary": {},
                "tlp": {"nocase": True},
            },
            "create": ["POST", "/accounts/{account_id}/cloudforce-one/requests/new"],
            "read": ["GET", "/accounts/{account_id}/cloudforce-one/requests/{id}"],
            "update": ["PUT", "/accounts/{account_id}/cloudforce-one/requests/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/cloudforce-one/requests/{id}"],
            "list": "/accounts/{account_id}/cloudforce-one/requests",
            "match": ["summary"],
            "required": ["summary", "content", "request_type"],
        },
        "handler": security.ListedByPost,
    },
    "cloudforce_one_request_message": {
        "definition": {
            "name": "cloudforce_one_request_message",
            "fields": {"content": {}},
            "create": ["POST", "/accounts/{account_id}/cloudforce-one/requests/{request_id}/message/new"],
            "update": ["PUT", "/accounts/{account_id}/cloudforce-one/requests/{request_id}/message/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/cloudforce-one/requests/{request_id}/message/{id}"],
            "list": "/accounts/{account_id}/cloudforce-one/requests/{request_id}/message",
            "match": ["content"],
            "required": ["content"],
        },
        "handler": security.ListedByPost,
    },
    "cloudforce_one_request_priority": {
        "definition": {
            "name": "cloudforce_one_request_priority",
            "fields": {
                "labels": {"unordered": True, "hidden": True},
                "priority": {"hidden": True},
                "requirement": {"hidden": True},
                "tlp": {"nocase": True},
            },
            "create": ["POST", "/accounts/{account_id}/cloudforce-one/requests/priority/new"],
            "read": ["GET", "/accounts/{account_id}/cloudforce-one/requests/priority/{id}"],
            "update": ["PUT", "/accounts/{account_id}/cloudforce-one/requests/priority/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/cloudforce-one/requests/priority/{id}"],
            "list": "/accounts/{account_id}/cloudforce-one/requests/priority",
            "match": ["requirement"],
            "required": ["labels", "priority", "requirement", "tlp"],
        },
        "handler": security.ListedByPost,
    },
    "connectivity_directory_service": {
        "definition": {
            "name": "connectivity_directory_service",
            "fields": {
                "app_protocol": {"nocase": True},
                "host": {
                    "fields": {
                        "hostname": {"nocase": True},
                        "ipv4": {},
                        "ipv6": {},
                        "network": {"fields": {"tunnel_id": {"ref": "tunnel"}}},
                        "resolver_network": {"fields": {"resolver_ips": {}, "tunnel_id": {"ref": "tunnel"}}},
                    }
                },
                "http_port": {},
                "https_port": {},
                "name": {},
                "tcp_port": {},
                "tls_settings": {
                    "fields": {"cert_verification_mode": {}, "certificate_authority": {}, "client_certificate": {}}
                },
                "type": {"nocase": True},
            },
            "create": ["POST", "/accounts/{account_id}/connectivity/directory/services"],
            "read": ["GET", "/accounts/{account_id}/connectivity/directory/services/{id}"],
            "update": ["PUT", "/accounts/{account_id}/connectivity/directory/services/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/connectivity/directory/services/{id}"],
            "list": "/accounts/{account_id}/connectivity/directory/services",
            "id": "service_id",
            "match": ["name"],
            "required": ["host", "name", "type"],
            "targets": {
                "tunnel": {
                    "label": "tunnel",
                    "list": "/accounts/{account_id}/tunnels",
                    "name": "name",
                    "id": "id",
                    "list_query": {"is_deleted": False},
                    "dead": {"deleted_at": ["*"]},
                }
            },
        }
    },
    "content_scanning": {
        "definition": {
            "name": "content_scanning",
            "fields": {"value": {"nocase": True}},
            "create": ["PUT", "/zones/{zone_id}/content-upload-scan/settings"],
            "read": ["GET", "/zones/{zone_id}/content-upload-scan/settings"],
            "update": ["PUT", "/zones/{zone_id}/content-upload-scan/settings"],
            "required": ["value"],
        }
    },
    "content_scanning_expression": {
        "definition": {
            "name": "content_scanning_expression",
            "fields": {"payload": {}},
            "create": ["POST", "/zones/{zone_id}/content-upload-scan/payloads"],
            "delete": ["DELETE", "/zones/{zone_id}/content-upload-scan/payloads/{id}"],
            "list": "/zones/{zone_id}/content-upload-scan/payloads",
            "match": ["payload"],
            "required": ["payload"],
            "immutable": ["payload"],
            "body": "list",
        }
    },
    "ct_alerting": {
        "definition": {
            "name": "ct_alerting",
            "fields": {"emails": {"unordered": True}, "enabled": {}},
            "create": ["PATCH", "/zones/{zone_id}/ct/alerting"],
            "read": ["GET", "/zones/{zone_id}/ct/alerting"],
            "update": ["PATCH", "/zones/{zone_id}/ct/alerting"],
            "required": ["enabled"],
        }
    },
    "custom_csr": {
        "definition": {
            "name": "custom_csr",
            "fields": {
                "common_name": {},
                "country": {},
                "description": {"hidden": True},
                "key_type": {"nocase": True},
                "locality": {},
                "name": {},
                "organization": {},
                "organizational_unit": {},
                "sans": {"unordered": True},
                "province": {"wire": "state"},
            },
            "create": ["POST", "/{scope}/custom_csrs"],
            "read": ["GET", "/{scope}/custom_csrs/{id}"],
            "delete": ["DELETE", "/{scope}/custom_csrs/{id}"],
            "list": "/{scope}/custom_csrs",
            "match": ["name"],
            "required": ["common_name", "country", "locality", "organization", "sans", "province"],
            "immutable": [
                "common_name",
                "country",
                "description",
                "key_type",
                "locality",
                "name",
                "organization",
                "organizational_unit",
                "sans",
                "province",
            ],
            "defaults": {"key_type": "rsa2048"},
        }
    },
    "custom_hostname": {
        "definition": {
            "name": "custom_hostname",
            "fields": {
                "custom_metadata": {},
                "custom_origin_server": {},
                "custom_origin_sni": {},
                "hostname": {"nocase": True},
                "ssl": {
                    "quiet": True,
                    "fields": {
                        "bundle_method": {"hidden": True, "nocase": True},
                        "certificate_authority": {"nocase": True},
                        "cloudflare_branding": {"hidden": True},
                        "custom_cert_bundle": {
                            "hidden": True,
                            "fields": {"custom_certificate": {}, "custom_key": {"secret": True, "needed": True}},
                        },
                        "custom_certificate": {"hidden": True},
                        "custom_csr_id": {"hidden": True},
                        "custom_key": {"secret": True},
                        "method": {"nocase": True},
                        "settings": {
                            "fields": {
                                "ciphers": {"unordered": True},
                                "early_hints": {"nocase": True},
                                "http2": {"nocase": True},
                                "min_tls_version": {"nocase": True},
                                "tls_1_3": {"nocase": True},
                            }
                        },
                        "type": {"hidden": True, "nocase": True},
                        "wildcard": {},
                    },
                },
            },
            "create": ["POST", "/zones/{zone_id}/custom_hostnames"],
            "read": ["GET", "/zones/{zone_id}/custom_hostnames/{id}"],
            "update": ["PATCH", "/zones/{zone_id}/custom_hostnames/{id}"],
            "delete": ["DELETE", "/zones/{zone_id}/custom_hostnames/{id}"],
            "list": "/zones/{zone_id}/custom_hostnames",
            "match": ["hostname"],
            "query": {"hostname": "hostname"},
            "required": ["hostname"],
            "immutable": ["hostname"],
        }
    },
    "custom_hostname_fallback_origin": {
        "definition": {
            "name": "custom_hostname_fallback_origin",
            "fields": {"origin": {"nocase": True}},
            "create": ["PUT", "/zones/{zone_id}/custom_hostnames/fallback_origin"],
            "read": ["GET", "/zones/{zone_id}/custom_hostnames/fallback_origin"],
            "update": ["PUT", "/zones/{zone_id}/custom_hostnames/fallback_origin"],
            "delete": ["DELETE", "/zones/{zone_id}/custom_hostnames/fallback_origin"],
            "required": ["origin"],
            "dead": {"status": ["deleted", "pending_deletion"]},
        }
    },
    "custom_origin_trust_store": {
        "definition": {
            "name": "custom_origin_trust_store",
            "fields": {"certificate": {}},
            "create": ["POST", "/zones/{zone_id}/acm/custom_trust_store"],
            "read": ["GET", "/zones/{zone_id}/acm/custom_trust_store/{id}"],
            "delete": ["DELETE", "/zones/{zone_id}/acm/custom_trust_store/{id}"],
            "list": "/zones/{zone_id}/acm/custom_trust_store",
            "match": ["certificate"],
            "required": ["certificate"],
            "immutable": ["certificate"],
            "dead": {"status": ["deleted", "pending_deletion"]},
        }
    },
    "custom_page_asset": {
        "definition": {
            "name": "custom_page_asset",
            "fields": {"description": {}, "url": {}, "name": {}},
            "create": ["POST", "/{scope}/custom_pages/assets"],
            "read": ["GET", "/{scope}/custom_pages/assets/{name}"],
            "update": ["PUT", "/{scope}/custom_pages/assets/{name}"],
            "delete": ["DELETE", "/{scope}/custom_pages/assets/{name}"],
            "required": ["description", "url"],
        },
        "every": {"name": {"label": "asset", "list": "/{scope}/custom_pages/assets", "id": "name"}},
    },
    "custom_pages": {
        "definition": {
            "name": "custom_pages",
            "fields": {"url": {}, "page_state": {"wire": "state", "nocase": True}},
            "create": ["PUT", "/{scope}/custom_pages/{identifier}"],
            "read": ["GET", "/{scope}/custom_pages/{identifier}"],
            "update": ["PUT", "/{scope}/custom_pages/{identifier}"],
            "required": ["page_state"],
        },
        "every": {"identifier": {"label": "page", "list": "/{scope}/custom_pages", "id": "id"}},
    },
    "custom_ssl": {
        "definition": {
            "name": "custom_ssl",
            "fields": {
                "bundle_method": {"nocase": True},
                "certificate": {"hidden": True},
                "custom_csr_id": {},
                "deploy": {"hidden": True, "nocase": True},
                "geo_restrictions": {"fields": {"label": {"nocase": True}}},
                "policy": {"hidden": True},
                "private_key": {"secret": True},
                "type": {"hidden": True, "nocase": True},
            },
            "create": ["POST", "/zones/{zone_id}/custom_certificates"],
            "read": ["GET", "/zones/{zone_id}/custom_certificates/{id}"],
            "update": ["PATCH", "/zones/{zone_id}/custom_certificates/{id}"],
            "delete": ["DELETE", "/zones/{zone_id}/custom_certificates/{id}"],
            "list": "/zones/{zone_id}/custom_certificates",
            "match": ["certificate"],
            "required": ["certificate"],
            "immutable": ["type"],
            "defaults": {"bundle_method": "ubiquitous", "type": "legacy_custom"},
            "dead": {"status": ["deleted"]},
        },
        "handler": certificates.UploadedCertificate,
    },
    "d1_database": {
        "definition": {
            "name": "d1_database",
            "fields": {
                "jurisdiction": {"nocase": True},
                "name": {},
                "primary_location_hint": {"hidden": True, "nocase": True},
                "read_replication": {"fields": {"mode": {"nocase": True}}},
            },
            "create": ["POST", "/accounts/{account_id}/d1/database"],
            "read": ["GET", "/accounts/{account_id}/d1/database/{id}"],
            "update": ["PUT", "/accounts/{account_id}/d1/database/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/d1/database/{id}"],
            "list": "/accounts/{account_id}/d1/database",
            "id": "uuid",
            "match": ["name"],
            "query": {"name": "name"},
            "required": ["name"],
            "immutable": ["jurisdiction", "name", "primary_location_hint"],
        }
    },
    "dls_prefix_binding": {
        "definition": {
            "name": "dls_prefix_binding",
            "fields": {"cidr": {}, "prefix_id": {}, "region_key": {}},
            "create": ["POST", "/accounts/{account_id}/dls/regional_services/prefix_bindings"],
            "read": ["GET", "/accounts/{account_id}/dls/regional_services/prefix_bindings/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/dls/regional_services/prefix_bindings/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/dls/regional_services/prefix_bindings/{id}"],
            "list": "/accounts/{account_id}/dls/regional_services/prefix_bindings",
            "match": ["cidr"],
            "required": ["cidr", "prefix_id", "region_key"],
            "immutable": ["cidr", "prefix_id"],
        }
    },
    "dns_firewall": {
        "definition": {
            "name": "dns_firewall",
            "fields": {
                "attack_mitigation": {"fields": {"enabled": {}, "only_when_upstream_unhealthy": {}}},
                "deprecate_any_requests": {},
                "dns_firewall_ip_count": {"hidden": True},
                "ecs_fallback": {},
                "maximum_cache_ttl": {},
                "minimum_cache_ttl": {},
                "name": {},
                "negative_cache_ttl": {},
                "ratelimit": {},
                "retries": {},
                "upstream_ips": {"unordered": True},
            },
            "create": ["POST", "/accounts/{account_id}/dns_firewall"],
            "read": ["GET", "/accounts/{account_id}/dns_firewall/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/dns_firewall/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/dns_firewall/{id}"],
            "list": "/accounts/{account_id}/dns_firewall",
            "match": ["name"],
            "required": ["name", "upstream_ips"],
            "immutable": ["dns_firewall_ip_count"],
            "defaults": {"dns_firewall_ip_count": 2, "maximum_cache_ttl": 900, "minimum_cache_ttl": 60, "retries": 2},
        }
    },
    "dns_record": {
        "definition": {
            "name": "dns_record",
            "fields": {
                "comment": {},
                "content": {"txt": True},
                "data": {
                    "fields": {
                        "algorithm": {},
                        "altitude": {},
                        "certificate": {},
                        "digest": {},
                        "digest_type": {},
                        "fingerprint": {},
                        "flags": {},
                        "key_tag": {},
                        "lat_degrees": {},
                        "lat_direction": {"nocase": True},
                        "lat_minutes": {},
                        "lat_seconds": {},
                        "long_degrees": {},
                        "long_direction": {"nocase": True},
                        "long_minutes": {},
                        "long_seconds": {},
                        "matching_type": {},
                        "order": {},
                        "port": {},
                        "precision_horz": {},
                        "precision_vert": {},
                        "preference": {},
                        "priority": {},
                        "protocol": {},
                        "public_key": {},
                        "regex": {},
                        "replacement": {},
                        "selector": {},
                        "service": {},
                        "size": {},
                        "tag": {},
                        "target": {},
                        "type": {},
                        "usage": {},
                        "value": {},
                        "weight": {},
                    }
                },
                "name": {"nocase": True},
                "priority": {},
                "private_routing": {},
                "proxied": {},
                "settings": {"fields": {"flatten_cname": {}, "ipv4_only": {}, "ipv6_only": {}}},
                "tags": {"unordered": True},
                "ttl": {},
                "type": {"nocase": True},
            },
            "create": ["POST", "/zones/{zone_id}/dns_records"],
            "read": ["GET", "/zones/{zone_id}/dns_records/{id}"],
            "update": ["PUT", "/zones/{zone_id}/dns_records/{id}"],
            "delete": ["DELETE", "/zones/{zone_id}/dns_records/{id}"],
            "list": "/zones/{zone_id}/dns_records",
            "match": ["name", "type", "content", "data"],
            "query": {"name": "name", "type": "type"},
            "required": ["name", "type"],
            "immutable": ["type"],
            "defaults": {"proxied": False, "ttl": 1},
        },
        "handler": dns.DnsRecord,
    },
    "dns_zone_transfers_acl": {
        "definition": {
            "name": "dns_zone_transfers_acl",
            "fields": {"ip_range": {}, "name": {}},
            "create": ["POST", "/accounts/{account_id}/secondary_dns/acls"],
            "read": ["GET", "/accounts/{account_id}/secondary_dns/acls/{id}"],
            "update": ["PUT", "/accounts/{account_id}/secondary_dns/acls/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/secondary_dns/acls/{id}"],
            "list": "/accounts/{account_id}/secondary_dns/acls",
            "match": ["name"],
            "required": ["ip_range", "name"],
        }
    },
    "dns_zone_transfers_incoming": {
        "definition": {
            "name": "dns_zone_transfers_incoming",
            "fields": {"auto_refresh_seconds": {}, "name": {}, "peers": {"unordered": True, "ref": "transfer_peer"}},
            "create": ["POST", "/zones/{zone_id}/secondary_dns/incoming"],
            "read": ["GET", "/zones/{zone_id}/secondary_dns/incoming"],
            "update": ["PUT", "/zones/{zone_id}/secondary_dns/incoming"],
            "delete": ["DELETE", "/zones/{zone_id}/secondary_dns/incoming"],
            "required": ["name", "peers"],
            "defaults": {"auto_refresh_seconds": 86400},
            "targets": {
                "transfer_peer": {
                    "label": "secondary DNS peer",
                    "list": "/accounts/{account_id}/secondary_dns/peers",
                    "name": "name",
                    "id": "id",
                }
            },
        }
    },
    "dns_zone_transfers_outgoing": {
        "definition": {
            "name": "dns_zone_transfers_outgoing",
            "fields": {"name": {}, "peers": {"unordered": True, "ref": "transfer_peer"}},
            "create": ["POST", "/zones/{zone_id}/secondary_dns/outgoing"],
            "read": ["GET", "/zones/{zone_id}/secondary_dns/outgoing"],
            "update": ["PUT", "/zones/{zone_id}/secondary_dns/outgoing"],
            "delete": ["DELETE", "/zones/{zone_id}/secondary_dns/outgoing"],
            "required": ["name", "peers"],
            "targets": {
                "transfer_peer": {
                    "label": "secondary DNS peer",
                    "list": "/accounts/{account_id}/secondary_dns/peers",
                    "name": "name",
                    "id": "id",
                }
            },
        }
    },
    "dns_zone_transfers_peer": {
        "definition": {
            "name": "dns_zone_transfers_peer",
            "fields": {"ip": {}, "ixfr_enable": {}, "name": {}, "port": {}, "tsig_id": {"ref": "transfer_tsig"}},
            "create": ["POST", "/accounts/{account_id}/secondary_dns/peers"],
            "read": ["GET", "/accounts/{account_id}/secondary_dns/peers/{id}"],
            "update": ["PUT", "/accounts/{account_id}/secondary_dns/peers/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/secondary_dns/peers/{id}"],
            "list": "/accounts/{account_id}/secondary_dns/peers",
            "match": ["name"],
            "required": ["name"],
            "targets": {
                "transfer_tsig": {
                    "label": "TSIG key",
                    "list": "/accounts/{account_id}/secondary_dns/tsigs",
                    "name": "name",
                    "id": "id",
                }
            },
        }
    },
    "dns_zone_transfers_tsig": {
        "definition": {
            "name": "dns_zone_transfers_tsig",
            "fields": {"algo": {}, "name": {"nocase": True}, "secret": {"secret": True, "needed": True}},
            "create": ["POST", "/accounts/{account_id}/secondary_dns/tsigs"],
            "read": ["GET", "/accounts/{account_id}/secondary_dns/tsigs/{id}"],
            "update": ["PUT", "/accounts/{account_id}/secondary_dns/tsigs/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/secondary_dns/tsigs/{id}"],
            "list": "/accounts/{account_id}/secondary_dns/tsigs",
            "match": ["name"],
            "required": ["algo", "name", "secret"],
        }
    },
    "email_routing_address": {
        "definition": {
            "name": "email_routing_address",
            "fields": {"email": {"nocase": True}},
            "create": ["POST", "/accounts/{account_id}/email/routing/addresses"],
            "read": ["GET", "/accounts/{account_id}/email/routing/addresses/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/email/routing/addresses/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/email/routing/addresses/{id}"],
            "list": "/accounts/{account_id}/email/routing/addresses",
            "match": ["email"],
            "required": ["email"],
            "immutable": ["email"],
        }
    },
    "email_routing_catch_all": {
        "definition": {
            "name": "email_routing_catch_all",
            "fields": {
                "actions": {"fields": {"type": {"nocase": True}, "value": {}}},
                "enabled": {},
                "matchers": {"fields": {"type": {"nocase": True}}},
                "name": {},
            },
            "create": ["PUT", "/zones/{zone_id}/email/routing/rules/catch_all"],
            "read": ["GET", "/zones/{zone_id}/email/routing/rules/catch_all"],
            "update": ["PUT", "/zones/{zone_id}/email/routing/rules/catch_all"],
            "required": ["actions", "matchers"],
            "defaults": {"enabled": True},
        }
    },
    "email_routing_dns": {
        "definition": {
            "name": "email_routing_dns",
            "fields": {"name": {"hidden": True}},
            "create": ["POST", "/zones/{zone_id}/email/routing/dns"],
            "read": ["GET", "/zones/{zone_id}/email/routing/dns"],
            "update": ["PATCH", "/zones/{zone_id}/email/routing/dns"],
            "delete": ["DELETE", "/zones/{zone_id}/email/routing/dns"],
        },
        "handler": email_routing.RoutingDns,
    },
    "email_routing_rule": {
        "definition": {
            "name": "email_routing_rule",
            "fields": {
                "actions": {"fields": {"type": {"nocase": True}, "value": {}}},
                "enabled": {},
                "matchers": {
                    "fields": {"field": {"nocase": True}, "type": {"nocase": True}, "value": {"nocase": True}}
                },
                "name": {},
                "priority": {},
            },
            "create": ["POST", "/zones/{zone_id}/email/routing/rules"],
            "read": ["GET", "/zones/{zone_id}/email/routing/rules/{id}"],
            "update": ["PUT", "/zones/{zone_id}/email/routing/rules/{id}"],
            "delete": ["DELETE", "/zones/{zone_id}/email/routing/rules/{id}"],
            "list": "/zones/{zone_id}/email/routing/rules",
            "match": ["name"],
            "required": ["actions", "matchers"],
            "defaults": {"enabled": True, "priority": 0},
        },
        "builtin": {"matchers.type": ["all"]},
    },
    "email_routing_settings": {
        "definition": {
            "name": "email_routing_settings",
            "fields": {"support_subaddress": {}},
            "create": ["PATCH", "/zones/{zone_id}/email/routing"],
            "read": ["GET", "/zones/{zone_id}/email/routing"],
            "update": ["PATCH", "/zones/{zone_id}/email/routing"],
            "required": ["support_subaddress"],
        }
    },
    "email_security_allow_policy": {
        "definition": {
            "name": "email_security_allow_policy",
            "fields": {
                "comments": {},
                "expires_at": {},
                "is_acceptable_sender": {},
                "is_exempt_recipient": {},
                "is_regex": {},
                "is_trusted_sender": {},
                "pattern": {"nocase": True},
                "pattern_type": {"nocase": True},
                "verify_sender": {},
            },
            "create": ["POST", "/accounts/{account_id}/email-security/settings/allow_policies"],
            "read": ["GET", "/accounts/{account_id}/email-security/settings/allow_policies/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/email-security/settings/allow_policies/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/email-security/settings/allow_policies/{id}"],
            "list": "/accounts/{account_id}/email-security/settings/allow_policies",
            "match": ["pattern"],
            "required": [
                "is_acceptable_sender",
                "is_exempt_recipient",
                "is_regex",
                "is_trusted_sender",
                "pattern",
                "pattern_type",
                "verify_sender",
            ],
        }
    },
    "email_security_block_sender": {
        "definition": {
            "name": "email_security_block_sender",
            "fields": {
                "comments": {},
                "expires_at": {},
                "is_regex": {},
                "pattern": {"nocase": True},
                "pattern_type": {"nocase": True},
            },
            "create": ["POST", "/accounts/{account_id}/email-security/settings/block_senders"],
            "read": ["GET", "/accounts/{account_id}/email-security/settings/block_senders/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/email-security/settings/block_senders/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/email-security/settings/block_senders/{id}"],
            "list": "/accounts/{account_id}/email-security/settings/block_senders",
            "match": ["pattern"],
            "required": ["is_regex", "pattern", "pattern_type"],
        }
    },
    "email_security_domain": {
        "definition": {
            "name": "email_security_domain",
            "fields": {
                "allowed_delivery_modes": {"unordered": True},
                "domain": {"nocase": True},
                "drop_dispositions": {"unordered": True},
                "folder": {"nocase": True},
                "integration_id": {},
                "ip_restrictions": {"unordered": True},
                "lookback_hops": {},
                "regions": {"unordered": True},
                "require_tls_inbound": {},
                "require_tls_outbound": {},
                "transport": {},
            },
            "create": ["POST", "/accounts/{account_id}/email-security/settings/domains"],
            "read": ["GET", "/accounts/{account_id}/email-security/settings/domains/{id}"],
            "update": ["PUT", "/accounts/{account_id}/email-security/settings/domains/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/email-security/settings/domains/{id}"],
            "list": "/accounts/{account_id}/email-security/settings/domains",
            "match": ["domain"],
            "required": ["allowed_delivery_modes", "domain", "drop_dispositions", "ip_restrictions", "regions"],
            "immutable": ["domain"],
        }
    },
    "email_security_impersonation_registry": {
        "definition": {
            "name": "email_security_impersonation_registry",
            "fields": {"comments": {}, "email": {"nocase": True}, "is_email_regex": {}, "name": {}},
            "create": ["POST", "/accounts/{account_id}/email-security/settings/impersonation_registry"],
            "read": ["GET", "/accounts/{account_id}/email-security/settings/impersonation_registry/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/email-security/settings/impersonation_registry/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/email-security/settings/impersonation_registry/{id}"],
            "list": "/accounts/{account_id}/email-security/settings/impersonation_registry",
            "match": ["email"],
            "required": ["email", "is_email_regex", "name"],
        }
    },
    "email_security_trusted_domains": {
        "definition": {
            "name": "email_security_trusted_domains",
            "fields": {
                "comments": {},
                "is_recent": {},
                "is_regex": {},
                "is_similarity": {},
                "pattern": {"nocase": True},
            },
            "create": ["POST", "/accounts/{account_id}/email-security/settings/trusted_domains"],
            "read": ["GET", "/accounts/{account_id}/email-security/settings/trusted_domains/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/email-security/settings/trusted_domains/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/email-security/settings/trusted_domains/{id}"],
            "list": "/accounts/{account_id}/email-security/settings/trusted_domains",
            "match": ["pattern"],
            "required": ["is_recent", "is_regex", "is_similarity", "pattern"],
        }
    },
    "email_sending_subdomain": {
        "definition": {
            "name": "email_sending_subdomain",
            "fields": {"drop_suppressed_recipients": {}, "name": {"nocase": True}, "preview_enabled": {}},
            "create": ["POST", "/zones/{zone_id}/email/sending/subdomains"],
            "read": ["GET", "/zones/{zone_id}/email/sending/subdomains/{id}"],
            "update": ["PATCH", "/zones/{zone_id}/email/sending/subdomains/{id}"],
            "delete": ["DELETE", "/zones/{zone_id}/email/sending/subdomains/{id}"],
            "list": "/zones/{zone_id}/email/sending/subdomains",
            "id": "tag",
            "match": ["name"],
            "required": ["name"],
            "immutable": ["name"],
        }
    },
    "field_extractor": {
        "definition": {
            "name": "field_extractor",
            "fields": {
                "rules": {
                    "fields": {"description": {}, "fields": {"fields": {"expression": {}, "name": {}}}, "ref": {}}
                }
            },
            "create": ["PUT", "/accounts/{account_id}/field_extractors/{extractor}"],
            "read": ["GET", "/accounts/{account_id}/field_extractors/{extractor}"],
            "update": ["PUT", "/accounts/{account_id}/field_extractors/{extractor}"],
            "delete": ["DELETE", "/accounts/{account_id}/field_extractors/{extractor}"],
            "required": ["rules"],
        }
    },
    "flagship_app": {
        "definition": {
            "name": "flagship_app",
            "fields": {"name": {}},
            "create": ["POST", "/accounts/{account_id}/flagship/apps"],
            "read": ["GET", "/accounts/{account_id}/flagship/apps/{id}"],
            "update": ["PUT", "/accounts/{account_id}/flagship/apps/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/flagship/apps/{id}"],
            "list": "/accounts/{account_id}/flagship/apps",
            "match": ["name"],
            "required": ["name"],
            "slow_list": True,
        }
    },
    "flagship_flag": {
        "definition": {
            "name": "flagship_flag",
            "fields": {
                "default_variation": {},
                "description": {},
                "enabled": {},
                "metadata": {"map": True},
                "rules": {
                    "fields": {
                        "conditions": {
                            "fields": {
                                "attribute": {},
                                "clauses": {
                                    "fields": {
                                        "attribute": {},
                                        "clauses": {
                                            "fields": {
                                                "attribute": {},
                                                "clauses": {
                                                    "fields": {
                                                        "attribute": {},
                                                        "clauses": {
                                                            "fields": {
                                                                "attribute": {},
                                                                "clauses": {
                                                                    "fields": {
                                                                        "attribute": {},
                                                                        "operator": {"nocase": True},
                                                                        "value": {},
                                                                    }
                                                                },
                                                                "logical_operator": {"nocase": True},
                                                                "operator": {"nocase": True},
                                                                "value": {},
                                                            }
                                                        },
                                                        "logical_operator": {"nocase": True},
                                                        "operator": {"nocase": True},
                                                        "value": {},
                                                    }
                                                },
                                                "logical_operator": {"nocase": True},
                                                "operator": {"nocase": True},
                                                "value": {},
                                            }
                                        },
                                        "logical_operator": {"nocase": True},
                                        "operator": {"nocase": True},
                                        "value": {},
                                    }
                                },
                                "logical_operator": {"nocase": True},
                                "operator": {"nocase": True},
                                "value": {},
                            }
                        },
                        "priority": {},
                        "rollout": {"fields": {"attribute": {}, "percentage": {}}},
                        "serve_variation": {},
                    }
                },
                "type": {"nocase": True},
                "variations": {"map": True},
                "key": {},
            },
            "create": ["POST", "/accounts/{account_id}/flagship/apps/{app_id}/flags"],
            "read": ["GET", "/accounts/{account_id}/flagship/apps/{app_id}/flags/{key}"],
            "update": ["PUT", "/accounts/{account_id}/flagship/apps/{app_id}/flags/{key}"],
            "delete": ["DELETE", "/accounts/{account_id}/flagship/apps/{app_id}/flags/{key}"],
            "id": "key",
            "required": ["default_variation", "enabled", "rules", "variations"],
            "path_refs": {"app_id": "flagship_app"},
            "targets": {
                "flagship_app": {
                    "label": "Flagship app",
                    "list": "/accounts/{account_id}/flagship/apps",
                    "name": "name",
                    "id": "id",
                }
            },
        },
        "every": {"key": {"label": "flag", "list": "/accounts/{account_id}/flagship/apps/{app_id}/flags", "id": "key"}},
    },
    "google_tag_gateway": {
        "definition": {
            "name": "google_tag_gateway",
            "fields": {
                "enabled": {},
                "endpoint": {},
                "hide_original_ip": {"wire": "hideOriginalIp"},
                "measurement_id": {"wire": "measurementId"},
                "set_up_tag": {"wire": "setUpTag"},
            },
            "create": ["PUT", "/zones/{zone_id}/settings/google-tag-gateway/config"],
            "read": ["GET", "/zones/{zone_id}/settings/google-tag-gateway/config"],
            "update": ["PUT", "/zones/{zone_id}/settings/google-tag-gateway/config"],
            "required": ["enabled", "endpoint", "measurement_id"],
        }
    },
    "healthcheck": {
        "definition": {
            "name": "healthcheck",
            "fields": {
                "address": {},
                "check_regions": {"unordered": True, "nocase": True},
                "consecutive_fails": {},
                "consecutive_successes": {},
                "description": {},
                "http_config": {
                    "fields": {
                        "allow_insecure": {},
                        "expected_body": {},
                        "expected_codes": {"unordered": True},
                        "follow_redirects": {},
                        "header": {"map": True},
                        "method": {"nocase": True},
                        "path": {},
                        "port": {},
                    }
                },
                "interval": {},
                "name": {},
                "retries": {},
                "suspended": {},
                "tcp_config": {"fields": {"method": {"nocase": True}, "port": {}}},
                "timeout": {},
                "type": {},
            },
            "create": ["POST", "/zones/{zone_id}/healthchecks"],
            "read": ["GET", "/zones/{zone_id}/healthchecks/{id}"],
            "update": ["PUT", "/zones/{zone_id}/healthchecks/{id}"],
            "delete": ["DELETE", "/zones/{zone_id}/healthchecks/{id}"],
            "list": "/zones/{zone_id}/healthchecks",
            "match": ["name"],
            "required": ["address", "name"],
            "defaults": {
                "consecutive_fails": 1,
                "consecutive_successes": 1,
                "interval": 60,
                "retries": 2,
                "suspended": False,
                "timeout": 5,
                "type": "HTTP",
            },
        }
    },
    "hostname_tls_setting": {
        "definition": {
            "name": "hostname_tls_setting",
            "fields": {"value": {}},
            "create": ["PUT", "/zones/{zone_id}/hostnames/settings/{setting_id}/{hostname}"],
            "read": ["GET", "/zones/{zone_id}/hostnames/settings/{setting_id}/{hostname}"],
            "update": ["PUT", "/zones/{zone_id}/hostnames/settings/{setting_id}/{hostname}"],
            "delete": ["DELETE", "/zones/{zone_id}/hostnames/settings/{setting_id}/{hostname}"],
            "required": ["value"],
        },
        "every": {
            "setting_id": {"values": ["ciphers", "http2", "min_tls_version"]},
            "hostname": {
                "label": "hostname",
                "list": "/zones/{zone_id}/hostnames/settings/{setting_id}",
                "id": "hostname",
            },
        },
    },
    "hyperdrive_config": {
        "definition": {
            "name": "hyperdrive_config",
            "fields": {
                "caching": {"fields": {"disabled": {}, "max_age": {}, "stale_while_revalidate": {}}},
                "integration": {"hidden": True},
                "mtls": {
                    "fields": {
                        "ca_certificate_id": {"ref": "mtls_certificate"},
                        "mtls_certificate_id": {"ref": "mtls_certificate"},
                        "sslmode": {},
                    }
                },
                "name": {},
                "origin": {
                    "fields": {
                        "access_client_id": {},
                        "access_client_secret": {"secret": True},
                        "database": {},
                        "host": {},
                        "password": {"secret": True, "needed": True},
                        "port": {},
                        "scheme": {"nocase": True, "accepts": {"postgres": ["postgresql"], "postgresql": ["postgres"]}},
                        "service_id": {},
                        "user": {},
                    }
                },
                "origin_connection_limit": {},
            },
            "create": ["POST", "/accounts/{account_id}/hyperdrive/configs"],
            "read": ["GET", "/accounts/{account_id}/hyperdrive/configs/{id}"],
            "update": ["PUT", "/accounts/{account_id}/hyperdrive/configs/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/hyperdrive/configs/{id}"],
            "list": "/accounts/{account_id}/hyperdrive/configs",
            "match": ["name"],
            "required": ["name"],
            "targets": {
                "mtls_certificate": {
                    "label": "mTLS certificate",
                    "list": "/accounts/{account_id}/mtls_certificates",
                    "name": "name",
                    "id": "id",
                }
            },
        }
    },
    "image": {
        "definition": {
            "name": "image",
            "fields": {"creator": {}, "id": {}, "metadata": {}, "require_signed_urls": {"wire": "requireSignedURLs"}},
            "create": ["POST", "/accounts/{account_id}/images/v1"],
            "read": ["GET", "/accounts/{account_id}/images/v1/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/images/v1/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/images/v1/{id}"],
            "list": "/accounts/{account_id}/images/v1",
            "defaults": {"requireSignedURLs": False},
        },
        "handler": media.Image,
    },
    "image_variant": {
        "definition": {
            "name": "image_variant",
            "fields": {
                "id": {},
                "never_require_signed_urls": {"wire": "neverRequireSignedURLs"},
                "options": {
                    "fields": {"fit": {"nocase": True}, "height": {}, "metadata": {"nocase": True}, "width": {}}
                },
            },
            "create": ["POST", "/accounts/{account_id}/images/v1/variants"],
            "read": ["GET", "/accounts/{account_id}/images/v1/variants/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/images/v1/variants/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/images/v1/variants/{id}"],
            "required": ["options"],
            "defaults": {"neverRequireSignedURLs": False},
        },
        "handler": media.ImageVariant,
        "every": {"id": {"label": "variant", "list": "/accounts/{account_id}/images/v1/variants", "id": "id"}},
    },
    "keyless_certificate": {
        "definition": {
            "name": "keyless_certificate",
            "fields": {
                "bundle_method": {"hidden": True, "nocase": True},
                "certificate": {"hidden": True},
                "enabled": {},
                "host": {},
                "name": {},
                "port": {},
                "tunnel": {"fields": {"private_ip": {}, "vnet_id": {"ref": "virtual_network"}}},
            },
            "create": ["POST", "/zones/{zone_id}/keyless_certificates"],
            "read": ["GET", "/zones/{zone_id}/keyless_certificates/{id}"],
            "update": ["PATCH", "/zones/{zone_id}/keyless_certificates/{id}"],
            "delete": ["DELETE", "/zones/{zone_id}/keyless_certificates/{id}"],
            "list": "/zones/{zone_id}/keyless_certificates",
            "match": ["name"],
            "required": ["certificate", "host"],
            "immutable": ["bundle_method", "certificate"],
            "defaults": {"bundle_method": "ubiquitous", "port": 24008},
            "targets": {
                "virtual_network": {
                    "label": "virtual network",
                    "list": "/accounts/{account_id}/teamnet/virtual_networks",
                    "name": "name",
                    "id": "id",
                    "list_query": {"is_deleted": False},
                    "dead": {"deleted_at": ["*"]},
                }
            },
        }
    },
    "leaked_credential_check": {
        "definition": {
            "name": "leaked_credential_check",
            "fields": {"enabled": {}},
            "create": ["POST", "/zones/{zone_id}/leaked-credential-checks"],
            "read": ["GET", "/zones/{zone_id}/leaked-credential-checks"],
            "update": ["POST", "/zones/{zone_id}/leaked-credential-checks"],
        }
    },
    "leaked_credential_check_rule": {
        "definition": {
            "name": "leaked_credential_check_rule",
            "fields": {"password": {}, "username": {}},
            "create": ["POST", "/zones/{zone_id}/leaked-credential-checks/detections"],
            "read": ["GET", "/zones/{zone_id}/leaked-credential-checks/detections/{id}"],
            "update": ["PUT", "/zones/{zone_id}/leaked-credential-checks/detections/{id}"],
            "delete": ["DELETE", "/zones/{zone_id}/leaked-credential-checks/detections/{id}"],
            "list": "/zones/{zone_id}/leaked-credential-checks/detections",
            "match": ["username", "password"],
            "required": ["username", "password"],
        }
    },
    "list": {
        "definition": {
            "name": "list",
            "fields": {
                "description": {},
                "items": {
                    "unordered": True,
                    "fields": {
                        "asn": {},
                        "comment": {},
                        "hostname": {"fields": {"exclude_exact_hostname": {}, "url_hostname": {}}},
                        "ip": {},
                        "redirect": {
                            "fields": {
                                "include_subdomains": {},
                                "preserve_path_suffix": {},
                                "preserve_query_string": {},
                                "source_url": {},
                                "status_code": {},
                                "subpath_matching": {},
                                "target_url": {},
                            }
                        },
                    },
                },
                "kind": {"nocase": True},
                "name": {},
            },
            "create": ["POST", "/accounts/{account_id}/rules/lists"],
            "read": ["GET", "/accounts/{account_id}/rules/lists/{id}"],
            "update": ["PUT", "/accounts/{account_id}/rules/lists/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/rules/lists/{id}"],
            "list": "/accounts/{account_id}/rules/lists",
            "match": ["name"],
            "required": ["kind", "name"],
            "immutable": ["kind", "name"],
        },
        "handler": lists.List,
    },
    "list_item": {
        "definition": {
            "name": "list_item",
            "fields": {
                "asn": {},
                "comment": {},
                "hostname": {"fields": {"exclude_exact_hostname": {}, "url_hostname": {}}},
                "ip": {},
                "redirect": {
                    "fields": {
                        "include_subdomains": {},
                        "preserve_path_suffix": {},
                        "preserve_query_string": {},
                        "source_url": {},
                        "status_code": {},
                        "subpath_matching": {},
                        "target_url": {},
                    }
                },
            },
            "create": ["POST", "/accounts/{account_id}/rules/lists/{list_id}/items"],
            "read": ["GET", "/accounts/{account_id}/rules/lists/{list_id}/items/{id}"],
            "update": ["POST", "/accounts/{account_id}/rules/lists/{list_id}/items"],
            "delete": ["DELETE", "/accounts/{account_id}/rules/lists/{list_id}/items"],
            "list": "/accounts/{account_id}/rules/lists/{list_id}/items",
            "match": ["ip"],
            "path_refs": {"list_id": "list"},
            "targets": {
                "list": {
                    "label": "custom list",
                    "list": "/accounts/{account_id}/rules/lists",
                    "name": "name",
                    "id": "id",
                }
            },
        },
        "handler": lists.ListItem,
    },
    "load_balancer": {
        "definition": {
            "name": "load_balancer",
            "fields": {
                "adaptive_routing": {"fields": {"failover_across_pools": {}}},
                "country_pools": {"map": True, "ref": "pool"},
                "default_pools": {"ref": "pool"},
                "description": {},
                "enabled": {},
                "fallback_pool": {"ref": "pool"},
                "location_strategy": {"fields": {"mode": {"nocase": True}, "prefer_ecs": {"nocase": True}}},
                "name": {"nocase": True},
                "networks": {"unordered": True},
                "pool_sets": {
                    "fields": {
                        "disabled": {"default": False},
                        "fixed_response": {
                            "fields": {"content_type": {}, "location": {}, "message_body": {}, "status_code": {}}
                        },
                        "match": {
                            "kept": True,
                            "fields": {
                                "default": {"default": False},
                                "topology": {"kept": True, "fields": {"countries": {}, "pops": {}, "regions": {}}},
                            },
                        },
                        "name": {},
                        "overrides": {
                            "kept": True,
                            "fields": {
                                "fallback_pool": {},
                                "pool_default_weight": {"kept": True},
                                "pool_weights": {"map": True, "kept": True},
                                "pools": {"kept": True},
                                "steering_policy": {"nocase": True, "kept": True},
                            },
                        },
                    }
                },
                "pop_pools": {"map": True, "ref": "pool"},
                "proxied": {},
                "random_steering": {"fields": {"default_weight": {}, "pool_weights": {"map": True}}},
                "region_pools": {"map": True, "ref": "pool"},
                "rules": {
                    "fields": {
                        "condition": {},
                        "disabled": {"default": False},
                        "fixed_response": {
                            "fields": {"content_type": {}, "location": {}, "message_body": {}, "status_code": {}}
                        },
                        "name": {},
                        "overrides": {
                            "kept": True,
                            "fields": {
                                "adaptive_routing": {"kept": True, "fields": {"failover_across_pools": {"kept": True}}},
                                "country_pools": {"map": True, "ref": "pool", "kept": True},
                                "default_pools": {"ref": "pool"},
                                "fallback_pool": {"ref": "pool"},
                                "location_strategy": {
                                    "kept": True,
                                    "fields": {
                                        "mode": {"nocase": True, "kept": True},
                                        "prefer_ecs": {"nocase": True, "kept": True},
                                    },
                                },
                                "pop_pools": {"map": True, "ref": "pool", "kept": True},
                                "random_steering": {
                                    "kept": True,
                                    "fields": {"default_weight": {"kept": True}, "pool_weights": {"map": True}},
                                },
                                "region_pools": {"map": True, "ref": "pool", "kept": True},
                                "session_affinity": {"nocase": True, "kept": True},
                                "session_affinity_attributes": {
                                    "kept": True,
                                    "fields": {
                                        "drain_duration": {"kept": True},
                                        "headers": {"kept": True},
                                        "require_all_headers": {"default": False},
                                        "samesite": {"nocase": True, "default": "Auto"},
                                        "secure": {"nocase": True, "default": "Auto"},
                                        "zero_downtime_failover": {"nocase": True, "default": "none"},
                                    },
                                },
                                "session_affinity_ttl": {"kept": True},
                                "steering_policy": {"nocase": True, "kept": True},
                                "ttl": {"kept": True},
                            },
                        },
                        "priority": {"kept": True},
                        "terminates": {},
                    }
                },
                "session_affinity": {"nocase": True},
                "session_affinity_attributes": {
                    "fields": {
                        "drain_duration": {},
                        "headers": {"unordered": True},
                        "require_all_headers": {},
                        "samesite": {"nocase": True},
                        "secure": {"nocase": True},
                        "zero_downtime_failover": {"nocase": True},
                    }
                },
                "session_affinity_ttl": {},
                "steering_policy": {"nocase": True},
                "ttl": {"hidden": True},
            },
            "create": ["POST", "/{scope}/load_balancers"],
            "read": ["GET", "/{scope}/load_balancers/{id}"],
            "update": ["PUT", "/{scope}/load_balancers/{id}"],
            "delete": ["DELETE", "/{scope}/load_balancers/{id}"],
            "list": "/{scope}/load_balancers",
            "match": ["name"],
            "required": ["default_pools", "fallback_pool", "name"],
            "defaults": {"enabled": True, "proxied": False, "session_affinity": "none"},
            "targets": {
                "pool": {
                    "label": "load balancing pool",
                    "list": "/accounts/{account_id}/load_balancers/pools",
                    "name": "name",
                    "id": "id",
                }
            },
        }
    },
    "load_balancer_monitor": {
        "definition": {
            "name": "load_balancer_monitor",
            "fields": {
                "allow_insecure": {},
                "consecutive_down": {},
                "consecutive_up": {},
                "description": {},
                "expected_body": {},
                "expected_codes": {},
                "follow_redirects": {},
                "header": {"map": True},
                "interval": {},
                "method": {},
                "path": {},
                "port": {},
                "probe_zone": {},
                "retries": {},
                "timeout": {},
                "type": {"nocase": True},
            },
            "create": ["POST", "/accounts/{account_id}/load_balancers/monitors"],
            "read": ["GET", "/accounts/{account_id}/load_balancers/monitors/{id}"],
            "update": ["PUT", "/accounts/{account_id}/load_balancers/monitors/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/load_balancers/monitors/{id}"],
            "list": "/accounts/{account_id}/load_balancers/monitors",
            "match": ["description"],
            "defaults": {
                "allow_insecure": False,
                "follow_redirects": False,
                "interval": 60,
                "retries": 2,
                "timeout": 5,
                "type": "http",
            },
        }
    },
    "load_balancer_monitor_group": {
        "definition": {
            "name": "load_balancer_monitor_group",
            "fields": {
                "description": {},
                "members": {
                    "unordered": True,
                    "fields": {
                        "enabled": {},
                        "monitor_id": {"ref": "monitor"},
                        "monitoring_only": {},
                        "must_be_healthy": {},
                    },
                },
            },
            "create": ["POST", "/accounts/{account_id}/load_balancers/monitor_groups"],
            "read": ["GET", "/accounts/{account_id}/load_balancers/monitor_groups/{id}"],
            "update": ["PUT", "/accounts/{account_id}/load_balancers/monitor_groups/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/load_balancers/monitor_groups/{id}"],
            "list": "/accounts/{account_id}/load_balancers/monitor_groups",
            "match": ["description"],
            "required": ["description", "members"],
            "targets": {
                "monitor": {
                    "label": "load balancing monitor",
                    "list": "/accounts/{account_id}/load_balancers/monitors",
                    "name": "description",
                    "id": "id",
                }
            },
        }
    },
    "load_balancer_pool": {
        "definition": {
            "name": "load_balancer_pool",
            "fields": {
                "check_regions": {"unordered": True, "nocase": True},
                "description": {},
                "enabled": {},
                "health_sources": {"nocase": True},
                "latitude": {},
                "load_shedding": {
                    "fields": {
                        "default_percent": {},
                        "default_policy": {"nocase": True},
                        "session_percent": {},
                        "session_policy": {"nocase": True},
                    }
                },
                "longitude": {},
                "minimum_origins": {},
                "monitor": {"ref": "monitor"},
                "monitor_group": {"ref": "monitor_group"},
                "name": {},
                "notification_email": {"hidden": True},
                "notification_filter": {
                    "fields": {
                        "origin": {"fields": {"disable": {}, "healthy": {}}},
                        "pool": {"fields": {"disable": {}, "healthy": {}}},
                    }
                },
                "origin_steering": {"fields": {"policy": {"nocase": True}}},
                "origins": {
                    "unordered": True,
                    "fields": {
                        "address": {},
                        "enabled": {"default": True},
                        "flatten_cname": {"default": True},
                        "header": {"fields": {"host": {"wire": "Host"}}},
                        "name": {},
                        "port": {"default": 0},
                        "virtual_network_id": {"ref": "virtual_network"},
                        "weight": {"default": 1},
                    },
                },
            },
            "create": ["POST", "/accounts/{account_id}/load_balancers/pools"],
            "read": ["GET", "/accounts/{account_id}/load_balancers/pools/{id}"],
            "update": ["PUT", "/accounts/{account_id}/load_balancers/pools/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/load_balancers/pools/{id}"],
            "list": "/accounts/{account_id}/load_balancers/pools",
            "match": ["name"],
            "required": ["name", "origins"],
            "defaults": {"enabled": True, "minimum_origins": 1},
            "targets": {
                "monitor": {
                    "label": "load balancing monitor",
                    "list": "/accounts/{account_id}/load_balancers/monitors",
                    "name": "description",
                    "id": "id",
                },
                "monitor_group": {
                    "label": "monitor group",
                    "list": "/accounts/{account_id}/load_balancers/monitor_groups",
                    "name": "description",
                    "id": "id",
                },
                "virtual_network": {
                    "label": "virtual network",
                    "list": "/accounts/{account_id}/teamnet/virtual_networks",
                    "name": "name",
                    "id": "id",
                    "list_query": {"is_deleted": False},
                    "dead": {"deleted_at": ["*"]},
                },
            },
        }
    },
    "log_explorer_dataset": {
        "definition": {
            "name": "log_explorer_dataset",
            "fields": {
                "dataset": {},
                "deletion_protection": {},
                "enabled": {},
                "fields": {"hidden": True, "by": "name", "fields": {"enabled": {}, "name": {}}},
                "filter": {},
                "filter_attack_traffic": {},
            },
            "create": ["POST", "/{scope}/logs/explorer/datasets"],
            "read": ["GET", "/{scope}/logs/explorer/datasets/{id}"],
            "update": ["PUT", "/{scope}/logs/explorer/datasets/{id}"],
            "delete": ["DELETE", "/{scope}/logs/explorer/datasets/{id}"],
            "list": "/{scope}/logs/explorer/datasets",
            "id": "dataset_id",
            "match": ["dataset"],
            "required": ["dataset"],
            "immutable": ["dataset"],
        }
    },
    "logpull_retention": {
        "definition": {
            "name": "logpull_retention",
            "fields": {"flag": {}},
            "create": ["POST", "/zones/{zone_id}/logs/control/retention/flag"],
            "read": ["GET", "/zones/{zone_id}/logs/control/retention/flag"],
            "update": ["POST", "/zones/{zone_id}/logs/control/retention/flag"],
            "required": ["flag"],
        }
    },
    "logpush_job": {
        "definition": {
            "name": "logpush_job",
            "fields": {
                "dataset": {"nocase": True},
                "destination_conf": {"secret": True, "needed": True},
                "enabled": {},
                "filter": {},
                "filter_attack_traffic": {},
                "frequency": {"nocase": True},
                "kind": {"hidden": True, "nocase": True},
                "max_upload_bytes": {},
                "max_upload_interval_seconds": {},
                "max_upload_records": {},
                "name": {},
                "output_options": {
                    "fields": {
                        "batch_prefix": {},
                        "batch_suffix": {},
                        "cve_2021_44228": {"wire": "CVE-2021-44228"},
                        "field_delimiter": {},
                        "field_names": {},
                        "merge_subrequests": {},
                        "output_type": {"nocase": True},
                        "record_delimiter": {},
                        "record_prefix": {},
                        "record_suffix": {},
                        "record_template": {},
                        "sample_rate": {},
                        "timestamp_format": {"nocase": True},
                    }
                },
                "ownership_challenge": {"secret": True},
            },
            "create": ["POST", "/{scope}/logpush/jobs"],
            "read": ["GET", "/{scope}/logpush/jobs/{id}"],
            "update": ["PUT", "/{scope}/logpush/jobs/{id}"],
            "delete": ["DELETE", "/{scope}/logpush/jobs/{id}"],
            "list": "/{scope}/logpush/jobs",
            "match": ["name"],
            "required": ["destination_conf"],
            "immutable": ["dataset"],
            "defaults": {
                "dataset": "http_requests",
                "enabled": False,
                "filter_attack_traffic": False,
                "frequency": "high",
                "max_upload_bytes": 0,
                "max_upload_interval_seconds": 0,
                "max_upload_records": 0,
            },
        }
    },
    "logpush_ownership_challenge": {
        "definition": {
            "name": "logpush_ownership_challenge",
            "fields": {"destination_conf": {"secret": True, "needed": True}},
            "create": ["POST", "/{scope}/logpush/ownership"],
            "required": ["destination_conf"],
            "immutable": ["destination_conf"],
        }
    },
    "magic_network_monitoring_configuration": {
        "definition": {
            "name": "magic_network_monitoring_configuration",
            "fields": {
                "default_sampling": {},
                "name": {},
                "router_ips": {"unordered": True},
                "warp_devices": {"unordered": True, "fields": {"id": {}, "name": {}, "router_ip": {}}},
            },
            "create": ["POST", "/accounts/{account_id}/mnm/config"],
            "read": ["GET", "/accounts/{account_id}/mnm/config"],
            "update": ["PUT", "/accounts/{account_id}/mnm/config"],
            "delete": ["DELETE", "/accounts/{account_id}/mnm/config"],
            "required": ["name"],
            "defaults": {"default_sampling": 1},
        }
    },
    "magic_network_monitoring_rule": {
        "definition": {
            "name": "magic_network_monitoring_rule",
            "fields": {
                "automatic_advertisement": {},
                "bandwidth_threshold": {},
                "duration": {"nocase": True, "duration": True},
                "name": {},
                "packet_threshold": {},
                "prefix_match": {"nocase": True},
                "prefixes": {"unordered": True},
                "type": {"nocase": True},
                "zscore_sensitivity": {"nocase": True},
                "zscore_target": {"nocase": True},
            },
            "create": ["POST", "/accounts/{account_id}/mnm/rules"],
            "read": ["GET", "/accounts/{account_id}/mnm/rules/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/mnm/rules/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/mnm/rules/{id}"],
            "list": "/accounts/{account_id}/mnm/rules",
            "match": ["name"],
            "required": ["automatic_advertisement", "name", "prefixes", "type"],
            "defaults": {"duration": "1m"},
        }
    },
    "magic_transit_cf1_site": {
        "definition": {
            "name": "magic_transit_cf1_site",
            "fields": {"description": {}, "location": {"fields": {"lat": {}, "long": {}, "name": {}}}, "name": {}},
            "create": ["POST", "/accounts/{account_id}/magic/cf1_sites"],
            "read": ["GET", "/accounts/{account_id}/magic/cf1_sites/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/magic/cf1_sites/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/magic/cf1_sites/{id}"],
            "list": "/accounts/{account_id}/magic/cf1_sites",
            "match": ["name"],
            "required": ["name"],
            "body": "list",
        }
    },
    "magic_transit_connector": {
        "definition": {
            "name": "magic_transit_connector",
            "fields": {
                "activated": {},
                "device": {"fields": {"id": {}, "provision_license": {"hidden": True}, "serial_number": {}}},
                "interrupt_window_days_of_week": {"unordered": True, "nocase": True},
                "interrupt_window_duration_hours": {},
                "interrupt_window_embargo_dates": {},
                "interrupt_window_hour_of_day": {},
                "notes": {},
                "timezone": {},
            },
            "create": ["POST", "/accounts/{account_id}/magic/connectors"],
            "read": ["GET", "/accounts/{account_id}/magic/connectors/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/magic/connectors/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/magic/connectors/{id}"],
            "list": "/accounts/{account_id}/magic/connectors",
            "match": ["device"],
            "required": ["device"],
            "immutable": ["device"],
        },
        "handler": network.Appliance,
    },
    "magic_transit_site": {
        "definition": {
            "name": "magic_transit_site",
            "fields": {
                "connector_id": {},
                "description": {},
                "ha_mode": {},
                "location": {"fields": {"lat": {}, "lon": {}}},
                "name": {},
                "secondary_connector_id": {},
            },
            "create": ["POST", "/accounts/{account_id}/magic/sites"],
            "read": ["GET", "/accounts/{account_id}/magic/sites/{id}"],
            "update": ["PUT", "/accounts/{account_id}/magic/sites/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/magic/sites/{id}"],
            "list": "/accounts/{account_id}/magic/sites",
            "match": ["name"],
            "required": ["name"],
            "immutable": ["ha_mode"],
        }
    },
    "magic_transit_site_acl": {
        "definition": {
            "name": "magic_transit_site_acl",
            "fields": {
                "description": {},
                "forward_locally": {},
                "lan_1": {
                    "fields": {
                        "lan_id": {"ref": "site_lan"},
                        "lan_name": {},
                        "port_ranges": {},
                        "ports": {},
                        "subnets": {},
                    }
                },
                "lan_2": {
                    "fields": {
                        "lan_id": {"ref": "site_lan"},
                        "lan_name": {},
                        "port_ranges": {},
                        "ports": {},
                        "subnets": {},
                    }
                },
                "name": {},
                "protocols": {"unordered": True, "nocase": True},
                "unidirectional": {},
            },
            "create": ["POST", "/accounts/{account_id}/magic/sites/{site_id}/acls"],
            "read": ["GET", "/accounts/{account_id}/magic/sites/{site_id}/acls/{id}"],
            "update": ["PUT", "/accounts/{account_id}/magic/sites/{site_id}/acls/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/magic/sites/{site_id}/acls/{id}"],
            "list": "/accounts/{account_id}/magic/sites/{site_id}/acls",
            "match": ["name"],
            "required": ["lan_1", "lan_2", "name"],
            "path_refs": {"site_id": "site"},
            "targets": {
                "site": {"label": "site", "list": "/accounts/{account_id}/magic/sites", "name": "name", "id": "id"},
                "site_lan": {
                    "label": "LAN",
                    "list": "/accounts/{account_id}/magic/sites/{site_id}/lans",
                    "name": "name",
                    "id": "id",
                },
            },
        }
    },
    "magic_transit_site_lan": {
        "definition": {
            "name": "magic_transit_site_lan",
            "fields": {
                "bond_id": {},
                "ha_link": {},
                "is_breakout": {},
                "is_prioritized": {},
                "name": {},
                "nat": {"fields": {"static_prefix": {}}},
                "physport": {},
                "remote_subnets": {"fields": {"local_alias_prefix": {}, "remote_prefix": {}}},
                "routed_subnets": {
                    "unordered": True,
                    "fields": {"nat": {"fields": {"static_prefix": {}}}, "next_hop": {}, "prefix": {}},
                },
                "static_addressing": {
                    "fields": {
                        "address": {},
                        "dhcp_relay": {"fields": {"server_addresses": {}}},
                        "dhcp_server": {
                            "fields": {
                                "dhcp_options": {"fields": {"code": {}, "type": {"nocase": True}, "value": {}}},
                                "dhcp_pool_end": {},
                                "dhcp_pool_start": {},
                                "dns_server": {},
                                "dns_servers": {},
                                "reservations": {"map": True},
                            }
                        },
                        "secondary_address": {},
                        "virtual_address": {},
                    }
                },
                "vlan_tag": {},
            },
            "create": ["POST", "/accounts/{account_id}/magic/sites/{site_id}/lans"],
            "read": ["GET", "/accounts/{account_id}/magic/sites/{site_id}/lans/{id}"],
            "update": ["PUT", "/accounts/{account_id}/magic/sites/{site_id}/lans/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/magic/sites/{site_id}/lans/{id}"],
            "list": "/accounts/{account_id}/magic/sites/{site_id}/lans",
            "match": ["name"],
            "immutable": ["ha_link"],
            "path_refs": {"site_id": "site"},
            "targets": {
                "site": {"label": "site", "list": "/accounts/{account_id}/magic/sites", "name": "name", "id": "id"}
            },
        }
    },
    "magic_transit_site_wan": {
        "definition": {
            "name": "magic_transit_site_wan",
            "fields": {
                "health_check_rate": {"nocase": True},
                "load_balance_inner_flows": {},
                "name": {},
                "physport": {},
                "priority": {},
                "provisioned_download_kbps": {},
                "provisioned_upload_kbps": {},
                "static_addressing": {
                    "fields": {
                        "address": {},
                        "gateway_address": {},
                        "secondary_address": {},
                        "secondary_gateway_address": {},
                    }
                },
                "vlan_tag": {},
            },
            "create": ["POST", "/accounts/{account_id}/magic/sites/{site_id}/wans"],
            "read": ["GET", "/accounts/{account_id}/magic/sites/{site_id}/wans/{id}"],
            "update": ["PUT", "/accounts/{account_id}/magic/sites/{site_id}/wans/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/magic/sites/{site_id}/wans/{id}"],
            "list": "/accounts/{account_id}/magic/sites/{site_id}/wans",
            "match": ["name"],
            "required": ["physport"],
            "defaults": {"health_check_rate": "mid", "load_balance_inner_flows": True},
            "path_refs": {"site_id": "site"},
            "targets": {
                "site": {"label": "site", "list": "/accounts/{account_id}/magic/sites", "name": "name", "id": "id"}
            },
        }
    },
    "magic_wan_bgp_filter_profile": {
        "definition": {
            "name": "magic_wan_bgp_filter_profile",
            "fields": {"description": {}, "match_action": {"nocase": True}, "name": {}, "targets": {"unordered": True}},
            "create": ["POST", "/accounts/{account_id}/magic/bgp/filter_profiles"],
            "read": ["GET", "/accounts/{account_id}/magic/bgp/filter_profiles/{id}"],
            "update": ["PUT", "/accounts/{account_id}/magic/bgp/filter_profiles/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/magic/bgp/filter_profiles/{id}"],
            "list": "/accounts/{account_id}/magic/bgp/filter_profiles",
            "match": ["name"],
            "required": ["match_action", "name", "targets"],
        }
    },
    "magic_wan_gre_tunnel": {
        "definition": {
            "name": "magic_wan_gre_tunnel",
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
                "cloudflare_gre_endpoint": {"hidden": True},
                "customer_gre_endpoint": {"hidden": True},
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
                "mtu": {"hidden": True},
                "name": {"hidden": True},
                "ttl": {"hidden": True},
            },
            "create": ["POST", "/accounts/{account_id}/magic/gre_tunnels"],
            "read": ["GET", "/accounts/{account_id}/magic/gre_tunnels/{id}"],
            "update": ["PUT", "/accounts/{account_id}/magic/gre_tunnels/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/magic/gre_tunnels/{id}"],
            "list": "/accounts/{account_id}/magic/gre_tunnels",
            "match": ["name"],
            "required": ["cloudflare_gre_endpoint", "customer_gre_endpoint", "interface_address", "name"],
            "immutable": ["bgp"],
            "defaults": {"automatic_return_routing": False, "mtu": 1476, "ttl": 64},
            "headers": {"x-magic-new-hc-target": "true"},
            "targets": {
                "bgp_filter": {
                    "label": "BGP filter profile",
                    "list": "/accounts/{account_id}/magic/bgp/filter_profiles",
                    "name": "name",
                    "id": "id",
                }
            },
        },
        "handler": network.MagicResource,
    },
    "magic_wan_ipsec_tunnel": {
        "definition": {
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
        },
        "handler": network.MagicResource,
    },
    "magic_wan_static_route": {
        "definition": {
            "name": "magic_wan_static_route",
            "fields": {
                "description": {"hidden": True},
                "nexthop": {"hidden": True},
                "prefix": {"hidden": True},
                "priority": {"hidden": True},
                "scope": {"hidden": True, "fields": {"colo_names": {}, "colo_regions": {}}},
                "weight": {"hidden": True},
            },
            "create": ["POST", "/accounts/{account_id}/magic/routes"],
            "read": ["GET", "/accounts/{account_id}/magic/routes/{id}"],
            "update": ["PUT", "/accounts/{account_id}/magic/routes/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/magic/routes/{id}"],
            "list": "/accounts/{account_id}/magic/routes",
            "match": ["prefix", "nexthop"],
            "required": ["nexthop", "prefix", "priority"],
        },
        "handler": network.MagicResource,
    },
    "managed_transforms": {
        "definition": {
            "name": "managed_transforms",
            "fields": {
                "managed_request_headers": {"unordered": True, "by": "id", "fields": {"enabled": {}, "id": {}}},
                "managed_response_headers": {"unordered": True, "by": "id", "fields": {"enabled": {}, "id": {}}},
            },
            "create": ["PATCH", "/zones/{zone_id}/managed_headers"],
            "read": ["GET", "/zones/{zone_id}/managed_headers"],
            "update": ["PATCH", "/zones/{zone_id}/managed_headers"],
            "delete": ["DELETE", "/zones/{zone_id}/managed_headers"],
        }
    },
    "monetization_rules": {
        "definition": {
            "name": "monetization_rules",
            "fields": {
                "rules": {
                    "fields": {
                        "address": {},
                        "description": {},
                        "enabled": {"default": True},
                        "expression": {},
                        "id": {"hidden": True},
                        "price": {},
                        "scheme": {"nocase": True},
                    }
                }
            },
            "create": ["PUT", "/zones/{zone_id}/monetization/rules"],
            "read": ["GET", "/zones/{zone_id}/monetization/rules"],
            "update": ["PUT", "/zones/{zone_id}/monetization/rules"],
            "delete": ["DELETE", "/zones/{zone_id}/monetization/rules"],
            "required": ["rules"],
        }
    },
    "moq_relay": {
        "definition": {
            "name": "moq_relay",
            "fields": {
                "config": {
                    "fields": {
                        "lingering_subscribe": {"hidden": True, "fields": {"enabled": {}, "max_timeout_ms": {}}},
                        "upstreams": {"fields": {"enabled": {}, "upstreams": {"fields": {"url": {}}}}},
                    }
                },
                "name": {},
            },
            "create": ["POST", "/accounts/{account_id}/moq/relays"],
            "read": ["GET", "/accounts/{account_id}/moq/relays/{id}"],
            "update": ["PUT", "/accounts/{account_id}/moq/relays/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/moq/relays/{id}"],
            "list": "/accounts/{account_id}/moq/relays",
            "id": "uid",
            "match": ["name"],
            "required": ["name"],
        },
        "handler": media.Relay,
    },
    "mtls_certificate": {
        "definition": {
            "name": "mtls_certificate",
            "fields": {"ca": {}, "certificates": {}, "name": {}, "private_key": {"secret": True}},
            "create": ["POST", "/accounts/{account_id}/mtls_certificates"],
            "read": ["GET", "/accounts/{account_id}/mtls_certificates/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/mtls_certificates/{id}"],
            "list": "/accounts/{account_id}/mtls_certificates",
            "match": ["name"],
            "required": ["ca", "certificates", "name"],
            "immutable": ["ca", "certificates", "name", "private_key"],
        }
    },
    "nel_setting": {
        "definition": {
            "name": "nel_setting",
            "fields": {"value": {"fields": {"enabled": {}}}},
            "create": ["PATCH", "/zones/{zone_id}/settings/nel"],
            "read": ["GET", "/zones/{zone_id}/settings/nel"],
            "update": ["PATCH", "/zones/{zone_id}/settings/nel"],
            "required": ["value"],
        }
    },
    "notification_policy": {
        "definition": {
            "name": "notification_policy",
            "fields": {
                "alert_interval": {"duration": True},
                "alert_type": {"nocase": True},
                "description": {},
                "enabled": {},
                "filters": {
                    "fields": {
                        "actions": {},
                        "affected_asns": {},
                        "affected_components": {},
                        "affected_locations": {},
                        "airport_code": {},
                        "alert_trigger_preferences": {},
                        "alert_trigger_preferences_long_window": {},
                        "alert_trigger_preferences_minimum_threshold": {},
                        "alert_trigger_preferences_operator": {"nocase": True},
                        "alert_trigger_preferences_short_window": {},
                        "alert_trigger_preferences_value": {},
                        "check_id": {},
                        "enabled": {},
                        "environment": {},
                        "event": {},
                        "event_source": {},
                        "event_type": {},
                        "execution_interval": {},
                        "group_by": {},
                        "health_check_id": {},
                        "incident_impact": {"nocase": True},
                        "input_id": {},
                        "insight_class": {},
                        "limit": {},
                        "logo_tag": {},
                        "megabits_per_second": {},
                        "new_health": {},
                        "new_status": {},
                        "packets_per_second": {},
                        "pool_id": {"ref": "pool"},
                        "pop_names": {},
                        "product": {},
                        "project_id": {},
                        "protocol": {},
                        "query_id": {},
                        "query_tag": {},
                        "requests_per_second": {},
                        "selectors": {},
                        "services": {},
                        "slo": {},
                        "source": {"nocase": True},
                        "status": {},
                        "target_hostname": {},
                        "target_ip": {},
                        "target_zone_name": {},
                        "token_id": {},
                        "total_spend_dollars": {},
                        "traffic_exclusions": {"nocase": True},
                        "tunnel_id": {"ref": "tunnel"},
                        "tunnel_name": {},
                        "type": {},
                        "where": {},
                        "zones": {},
                    }
                },
                "mechanisms": {
                    "fields": {
                        "email": {"unordered": True, "fields": {"id": {}}},
                        "pagerduty": {"unordered": True, "fields": {"id": {}}},
                        "webhooks": {"unordered": True, "fields": {"id": {"ref": "notification_webhook"}}},
                    }
                },
                "name": {},
            },
            "create": ["POST", "/accounts/{account_id}/alerting/v3/policies"],
            "read": ["GET", "/accounts/{account_id}/alerting/v3/policies/{id}"],
            "update": ["PUT", "/accounts/{account_id}/alerting/v3/policies/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/alerting/v3/policies/{id}"],
            "list": "/accounts/{account_id}/alerting/v3/policies",
            "match": ["name"],
            "required": ["alert_type", "mechanisms", "name"],
            "defaults": {"enabled": True},
            "targets": {
                "notification_webhook": {
                    "label": "notification webhook",
                    "list": "/accounts/{account_id}/alerting/v3/destinations/webhooks",
                    "name": "name",
                    "id": "id",
                },
                "pool": {
                    "label": "load balancing pool",
                    "list": "/accounts/{account_id}/load_balancers/pools",
                    "name": "name",
                    "id": "id",
                },
                "tunnel": {
                    "label": "tunnel",
                    "list": "/accounts/{account_id}/tunnels",
                    "name": "name",
                    "id": "id",
                    "list_query": {"is_deleted": False},
                    "dead": {"deleted_at": ["*"]},
                },
            },
        }
    },
    "notification_policy_webhooks": {
        "definition": {
            "name": "notification_policy_webhooks",
            "fields": {"name": {}, "secret": {"secret": True}, "url": {}},
            "create": ["POST", "/accounts/{account_id}/alerting/v3/destinations/webhooks"],
            "read": ["GET", "/accounts/{account_id}/alerting/v3/destinations/webhooks/{id}"],
            "update": ["PUT", "/accounts/{account_id}/alerting/v3/destinations/webhooks/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/alerting/v3/destinations/webhooks/{id}"],
            "list": "/accounts/{account_id}/alerting/v3/destinations/webhooks",
            "match": ["name"],
            "required": ["name", "url"],
            "immutable": ["secret"],
        }
    },
    "oauth_client": {
        "definition": {
            "name": "oauth_client",
            "fields": {
                "allowed_cors_origins": {},
                "client_name": {},
                "client_uri": {},
                "grant_types": {"unordered": True, "nocase": True},
                "logo_uri": {},
                "optional_scopes": {},
                "policy_uri": {},
                "post_logout_redirect_uris": {},
                "redirect_uris": {"unordered": True},
                "response_types": {"unordered": True, "nocase": True},
                "scopes": {"unordered": True},
                "token_endpoint_auth_method": {"nocase": True},
                "tos_uri": {},
                "visibility": {"nocase": True},
            },
            "create": ["POST", "/accounts/{account_id}/oauth_clients"],
            "read": ["GET", "/accounts/{account_id}/oauth_clients/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/oauth_clients/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/oauth_clients/{id}"],
            "list": "/accounts/{account_id}/oauth_clients",
            "id": "client_id",
            "match": ["client_name"],
            "required": [
                "client_name",
                "grant_types",
                "redirect_uris",
                "response_types",
                "scopes",
                "token_endpoint_auth_method",
            ],
        }
    },
    "observatory_scheduled_test": {
        "definition": {
            "name": "observatory_scheduled_test",
            "fields": {"frequency": {"nocase": True}},
            "create": ["POST", "/zones/{zone_id}/speed_api/schedule/{url}"],
            "read": ["GET", "/zones/{zone_id}/speed_api/schedule/{url}"],
            "delete": ["DELETE", "/zones/{zone_id}/speed_api/schedule/{url}"],
            "immutable": ["frequency"],
            "path_query": {"region": "region"},
        },
        "handler": delivery.SpeedTest,
    },
    "organization": {
        "definition": {
            "name": "organization",
            "fields": {
                "name": {},
                "parent": {"fields": {"id": {}}},
                "profile": {
                    "fields": {
                        "business_address": {},
                        "business_email": {},
                        "business_name": {},
                        "business_phone": {},
                        "external_metadata": {},
                    }
                },
            },
            "create": ["POST", "/organizations"],
            "read": ["GET", "/organizations/{id}"],
            "update": ["PUT", "/organizations/{id}"],
            "delete": ["DELETE", "/organizations/{id}"],
            "list": "/organizations",
            "match": ["name"],
            "query": {"name": "name"},
            "required": ["name"],
            "immutable": ["parent", "profile"],
        }
    },
    "organization_profile": {
        "definition": {
            "name": "organization_profile",
            "fields": {
                "business_address": {},
                "business_email": {},
                "business_name": {},
                "business_phone": {},
                "external_metadata": {},
            },
            "create": ["PUT", "/organizations/{organization_id}/profile"],
            "read": ["GET", "/organizations/{organization_id}/profile"],
            "update": ["PUT", "/organizations/{organization_id}/profile"],
        }
    },
    "origin_ca_certificate": {
        "definition": {
            "name": "origin_ca_certificate",
            "fields": {
                "csr": {},
                "hostnames": {"unordered": True},
                "request_type": {"nocase": True},
                "requested_validity": {"hidden": True},
            },
            "create": ["POST", "/certificates"],
            "read": ["GET", "/certificates/{id}"],
            "delete": ["DELETE", "/certificates/{id}"],
            "list": "/certificates",
            "match": ["csr"],
            "required": ["csr", "hostnames", "request_type"],
            "immutable": ["csr", "hostnames", "request_type", "requested_validity"],
            "defaults": {"requested_validity": 5475},
            "missing": [1014],
        },
        "handler": certificates.OriginCertificate,
    },
    "origin_cloud_region": {
        "definition": {
            "name": "origin_cloud_region",
            "fields": {"region": {}, "vendor": {"nocase": True}, "origin_ip": {}},
            "create": ["PUT", "/zones/{zone_id}/origin/cloud_regions/{origin_ip}"],
            "read": ["GET", "/zones/{zone_id}/origin/cloud_regions/{origin_ip}"],
            "update": ["PUT", "/zones/{zone_id}/origin/cloud_regions/{origin_ip}"],
            "delete": ["DELETE", "/zones/{zone_id}/origin/cloud_regions/{origin_ip}"],
            "required": ["region", "vendor"],
        },
        "every": {
            "origin_ip": {"label": "address", "list": "/zones/{zone_id}/origin/cloud_regions", "id": "origin-ip"}
        },
    },
    "origin_tls_compliance_modes": {
        "definition": {
            "name": "origin_tls_compliance_modes",
            "fields": {"value": {"unordered": True}},
            "create": ["PUT", "/zones/{zone_id}/settings/origin_tls_compliance_modes"],
            "read": ["GET", "/zones/{zone_id}/settings/origin_tls_compliance_modes"],
            "update": ["PUT", "/zones/{zone_id}/settings/origin_tls_compliance_modes"],
            "delete": ["DELETE", "/zones/{zone_id}/settings/origin_tls_compliance_modes"],
            "required": ["value"],
            "gone": {"value": [[]]},
        }
    },
    "page_rule": {
        "definition": {
            "name": "page_rule",
            "fields": {
                "actions": {
                    "fields": {
                        "always_use_https": {},
                        "automatic_https_rewrites": {"nocase": True},
                        "browser_cache_ttl": {},
                        "browser_check": {"nocase": True},
                        "bypass_cache_on_cookie": {},
                        "cache_by_device_type": {"nocase": True},
                        "cache_deception_armor": {"nocase": True},
                        "cache_key_fields": {
                            "fields": {
                                "cookie": {"fields": {"check_presence": {}, "include": {}}},
                                "header": {"fields": {"check_presence": {}, "exclude": {}, "include": {}}},
                                "host": {"fields": {"resolved": {}}},
                                "query_string": {"fields": {"exclude": {}, "include": {}}},
                                "user": {"fields": {"device_type": {}, "geo": {}, "lang": {}}},
                            }
                        },
                        "cache_level": {"nocase": True},
                        "cache_on_cookie": {},
                        "cache_ttl_by_status": {"map": True},
                        "disable_apps": {},
                        "disable_performance": {},
                        "disable_security": {},
                        "disable_zaraz": {},
                        "edge_cache_ttl": {},
                        "email_obfuscation": {"nocase": True},
                        "explicit_cache_control": {"nocase": True},
                        "forwarding_url": {"fields": {"status_code": {}, "url": {}}},
                        "host_header_override": {},
                        "ip_geolocation": {"nocase": True},
                        "mirage": {"nocase": True},
                        "opportunistic_encryption": {"nocase": True},
                        "origin_error_page_pass_thru": {"nocase": True},
                        "polish": {"nocase": True},
                        "resolve_override": {},
                        "respect_strong_etag": {"nocase": True},
                        "response_buffering": {"nocase": True},
                        "rocket_loader": {"nocase": True},
                        "security_level": {"nocase": True},
                        "sort_query_string_for_cache": {"nocase": True},
                        "ssl": {"nocase": True},
                        "true_client_ip_header": {"nocase": True},
                        "waf": {"nocase": True},
                    }
                },
                "priority": {},
                "status": {"nocase": True},
                "target": {},
            },
            "create": ["POST", "/zones/{zone_id}/pagerules"],
            "read": ["GET", "/zones/{zone_id}/pagerules/{id}"],
            "update": ["PUT", "/zones/{zone_id}/pagerules/{id}"],
            "delete": ["DELETE", "/zones/{zone_id}/pagerules/{id}"],
            "list": "/zones/{zone_id}/pagerules",
            "match": ["target"],
            "required": ["actions", "target"],
            "defaults": {"priority": 1, "status": "disabled"},
            "missing": [1002],
        },
        "handler": security.PageRule,
    },
    "page_shield_policy": {
        "definition": {
            "name": "page_shield_policy",
            "fields": {"action": {"nocase": True}, "description": {}, "enabled": {}, "expression": {}, "value": {}},
            "create": ["POST", "/zones/{zone_id}/page_shield/policies"],
            "read": ["GET", "/zones/{zone_id}/page_shield/policies/{id}"],
            "update": ["PUT", "/zones/{zone_id}/page_shield/policies/{id}"],
            "delete": ["DELETE", "/zones/{zone_id}/page_shield/policies/{id}"],
            "list": "/zones/{zone_id}/page_shield/policies",
            "match": ["description"],
            "required": ["action", "description", "enabled", "expression", "value"],
        }
    },
    "pages_domain": {
        "definition": {
            "name": "pages_domain",
            "fields": {"name": {"nocase": True}},
            "create": ["POST", "/accounts/{account_id}/pages/projects/{project_name}/domains"],
            "read": ["GET", "/accounts/{account_id}/pages/projects/{project_name}/domains/{name}"],
            "update": ["PATCH", "/accounts/{account_id}/pages/projects/{project_name}/domains/{name}"],
            "delete": ["DELETE", "/accounts/{account_id}/pages/projects/{project_name}/domains/{name}"],
            "id": "name",
        },
        "every": {
            "project_name": {"label": "Pages project", "list": "/accounts/{account_id}/pages/projects", "id": "name"},
            "name": {
                "label": "domain",
                "list": "/accounts/{account_id}/pages/projects/{project_name}/domains",
                "id": "name",
            },
        },
    },
    "pages_project": {
        "definition": {
            "name": "pages_project",
            "fields": {
                "build_config": {
                    "fields": {
                        "build_caching": {},
                        "build_command": {},
                        "destination_dir": {},
                        "root_dir": {},
                        "web_analytics_tag": {},
                        "web_analytics_token": {"secret": True},
                    }
                },
                "deployment_configs": {
                    "fields": {
                        "preview": {
                            "fields": {
                                "ai_bindings": {"map": True, "fields": {"project_id": {}}},
                                "always_use_latest_compatibility_date": {},
                                "analytics_engine_datasets": {"map": True, "fields": {"dataset": {}}},
                                "browsers": {"map": True},
                                "build_image_major_version": {},
                                "compatibility_date": {},
                                "compatibility_flags": {"unordered": True},
                                "d1_databases": {"map": True, "fields": {"id": {}}},
                                "durable_object_namespaces": {"map": True, "fields": {"namespace_id": {}}},
                                "env_vars": {
                                    "map": True,
                                    "fields": {"type": {"nocase": True}, "value": {"hidden": True}},
                                },
                                "fail_open": {},
                                "hyperdrive_bindings": {"map": True, "fields": {"id": {}}},
                                "kv_namespaces": {"map": True, "fields": {"namespace_id": {}}},
                                "limits": {"fields": {"cpu_ms": {}}},
                                "mtls_certificates": {"map": True, "fields": {"certificate_id": {}}},
                                "placement": {"fields": {"mode": {}}},
                                "queue_producers": {"map": True, "fields": {"name": {}}},
                                "r2_buckets": {"map": True, "fields": {"jurisdiction": {}, "name": {}}},
                                "services": {
                                    "map": True,
                                    "fields": {"entrypoint": {}, "environment": {"kept": True}, "service": {}},
                                },
                                "usage_model": {"nocase": True},
                                "vectorize_bindings": {"map": True, "fields": {"index_name": {}}},
                                "wrangler_config_hash": {"hidden": True},
                            }
                        },
                        "production": {
                            "fields": {
                                "ai_bindings": {"map": True, "fields": {"project_id": {}}},
                                "always_use_latest_compatibility_date": {},
                                "analytics_engine_datasets": {"map": True, "fields": {"dataset": {}}},
                                "browsers": {"map": True},
                                "build_image_major_version": {},
                                "compatibility_date": {},
                                "compatibility_flags": {"unordered": True},
                                "d1_databases": {"map": True, "fields": {"id": {}}},
                                "durable_object_namespaces": {"map": True, "fields": {"namespace_id": {}}},
                                "env_vars": {
                                    "map": True,
                                    "fields": {"type": {"nocase": True}, "value": {"hidden": True}},
                                },
                                "fail_open": {},
                                "hyperdrive_bindings": {"map": True, "fields": {"id": {}}},
                                "kv_namespaces": {"map": True, "fields": {"namespace_id": {}}},
                                "limits": {"fields": {"cpu_ms": {}}},
                                "mtls_certificates": {"map": True, "fields": {"certificate_id": {}}},
                                "placement": {"fields": {"mode": {}}},
                                "queue_producers": {"map": True, "fields": {"name": {}}},
                                "r2_buckets": {"map": True, "fields": {"jurisdiction": {}, "name": {}}},
                                "services": {
                                    "map": True,
                                    "fields": {"entrypoint": {}, "environment": {"kept": True}, "service": {}},
                                },
                                "usage_model": {"nocase": True},
                                "vectorize_bindings": {"map": True, "fields": {"index_name": {}}},
                                "wrangler_config_hash": {"hidden": True},
                            }
                        },
                    }
                },
                "production_branch": {},
                "source": {
                    "fields": {
                        "config": {
                            "fields": {
                                "deployments_enabled": {},
                                "owner": {},
                                "owner_id": {},
                                "path_excludes": {},
                                "path_includes": {},
                                "pr_comments_enabled": {},
                                "preview_branch_excludes": {},
                                "preview_branch_includes": {},
                                "preview_deployment_setting": {"nocase": True},
                                "production_branch": {},
                                "production_deployments_enabled": {},
                                "repo_id": {},
                                "repo_name": {},
                            }
                        },
                        "type": {"nocase": True},
                    }
                },
                "name": {},
            },
            "create": ["POST", "/accounts/{account_id}/pages/projects"],
            "read": ["GET", "/accounts/{account_id}/pages/projects/{name}"],
            "update": ["PATCH", "/accounts/{account_id}/pages/projects/{name}"],
            "delete": ["DELETE", "/accounts/{account_id}/pages/projects/{name}"],
            "id": "name",
            "required": ["production_branch"],
        },
        "handler": workers.PagesProject,
        "every": {"name": {"label": "Pages project", "list": "/accounts/{account_id}/pages/projects", "id": "name"}},
    },
    "pipeline": {
        "definition": {
            "name": "pipeline",
            "fields": {"name": {}, "sql": {}},
            "create": ["POST", "/accounts/{account_id}/pipelines/v1/pipelines"],
            "read": ["GET", "/accounts/{account_id}/pipelines/v1/pipelines/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/pipelines/v1/pipelines/{id}"],
            "list": "/accounts/{account_id}/pipelines/v1/pipelines",
            "match": ["name"],
            "query": {"name": "name"},
            "required": ["name", "sql"],
            "immutable": ["name", "sql"],
        }
    },
    "pipeline_sink": {
        "definition": {
            "name": "pipeline_sink",
            "fields": {
                "config": {
                    "fields": {
                        "account_id": {},
                        "bucket": {},
                        "credentials": {
                            "hidden": True,
                            "fields": {"access_key_id": {}, "secret_access_key": {"secret": True, "needed": True}},
                        },
                        "file_naming": {"fields": {"prefix": {}, "strategy": {"nocase": True}, "suffix": {}}},
                        "jurisdiction": {},
                        "namespace": {},
                        "partitioning": {"fields": {"time_pattern": {}}},
                        "path": {},
                        "rolling_policy": {
                            "fields": {"file_size_bytes": {}, "inactivity_seconds": {}, "interval_seconds": {}}
                        },
                        "table_name": {},
                        "token": {"secret": True},
                    }
                },
                "format": {
                    "fields": {
                        "compression": {"nocase": True},
                        "decimal_encoding": {"nocase": True},
                        "row_group_bytes": {},
                        "timestamp_format": {"nocase": True},
                        "type": {"nocase": True},
                        "unstructured": {},
                    }
                },
                "name": {},
                "schema": {
                    "fields": {
                        "fields": {
                            "fields": {
                                "metadata_key": {},
                                "name": {},
                                "required": {},
                                "sql_name": {},
                                "type": {"nocase": True},
                                "unit": {"nocase": True},
                            }
                        },
                        "inferred": {},
                    }
                },
                "type": {"nocase": True},
            },
            "create": ["POST", "/accounts/{account_id}/pipelines/v1/sinks"],
            "read": ["GET", "/accounts/{account_id}/pipelines/v1/sinks/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/pipelines/v1/sinks/{id}"],
            "list": "/accounts/{account_id}/pipelines/v1/sinks",
            "match": ["name"],
            "query": {"name": "name"},
            "required": ["name", "type"],
            "immutable": ["config", "format", "name", "schema", "type"],
        }
    },
    "pipeline_stream": {
        "definition": {
            "name": "pipeline_stream",
            "fields": {
                "format": {
                    "fields": {
                        "compression": {"nocase": True},
                        "decimal_encoding": {"nocase": True},
                        "row_group_bytes": {},
                        "timestamp_format": {"nocase": True},
                        "type": {"nocase": True},
                        "unstructured": {},
                    }
                },
                "http": {"fields": {"authentication": {}, "cors": {"fields": {"origins": {}}}, "enabled": {}}},
                "name": {},
                "schema": {
                    "fields": {
                        "fields": {
                            "fields": {
                                "metadata_key": {},
                                "name": {},
                                "required": {},
                                "sql_name": {},
                                "type": {"nocase": True},
                                "unit": {"nocase": True},
                            }
                        },
                        "inferred": {},
                    }
                },
                "worker_binding": {"fields": {"enabled": {}}},
            },
            "create": ["POST", "/accounts/{account_id}/pipelines/v1/streams"],
            "read": ["GET", "/accounts/{account_id}/pipelines/v1/streams/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/pipelines/v1/streams/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/pipelines/v1/streams/{id}"],
            "list": "/accounts/{account_id}/pipelines/v1/streams",
            "match": ["name"],
            "query": {"name": "name"},
            "required": ["name"],
            "immutable": ["format", "name", "schema"],
        }
    },
    "precursor": {
        "definition": {
            "name": "precursor",
            "fields": {
                "mode": {"nocase": True},
                "rules": {
                    "fields": {
                        "description": {"kept": True},
                        "enabled": {"default": True},
                        "expression": {},
                        "show_interstitial": {},
                    }
                },
                "show_interstitial": {},
            },
            "create": ["PUT", "/zones/{zone_id}/precursor"],
            "read": ["GET", "/zones/{zone_id}/precursor"],
            "update": ["PUT", "/zones/{zone_id}/precursor"],
            "defaults": {"mode": "off"},
            "headers": {"Cloudflare-Version": "1.0"},
        }
    },
    "queue": {
        "definition": {
            "name": "queue",
            "fields": {
                "jurisdiction": {"nocase": True},
                "queue_name": {},
                "settings": {"fields": {"delivery_delay": {}, "delivery_paused": {}, "message_retention_period": {}}},
            },
            "create": ["POST", "/accounts/{account_id}/queues"],
            "read": ["GET", "/accounts/{account_id}/queues/{id}"],
            "update": ["PUT", "/accounts/{account_id}/queues/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/queues/{id}"],
            "list": "/accounts/{account_id}/queues",
            "id": "queue_id",
            "match": ["queue_name"],
            "required": ["queue_name"],
            "immutable": ["jurisdiction"],
        }
    },
    "queue_consumer": {
        "definition": {
            "name": "queue_consumer",
            "fields": {
                "dead_letter_queue": {},
                "script_name": {},
                "settings": {
                    "fields": {
                        "batch_size": {},
                        "email": {"fields": {"id": {}}},
                        "max_concurrency": {},
                        "max_retries": {},
                        "max_wait_time_ms": {},
                        "pagerduty": {"fields": {"id": {}}},
                        "retry_delay": {},
                        "visibility_timeout_ms": {},
                        "webhooks": {"fields": {"id": {}}},
                    }
                },
                "type": {"nocase": True},
            },
            "create": ["POST", "/accounts/{account_id}/queues/{queue_id}/consumers"],
            "read": ["GET", "/accounts/{account_id}/queues/{queue_id}/consumers/{id}"],
            "update": ["PUT", "/accounts/{account_id}/queues/{queue_id}/consumers/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/queues/{queue_id}/consumers/{id}"],
            "list": "/accounts/{account_id}/queues/{queue_id}/consumers",
            "id": "consumer_id",
            "match": ["type", "script_name"],
            "required": ["type"],
            "path_refs": {"queue_id": "queue"},
            "targets": {
                "queue": {
                    "label": "queue",
                    "list": "/accounts/{account_id}/queues",
                    "name": "queue_name",
                    "id": "queue_id",
                }
            },
        },
        "handler": storage.QueueConsumer,
    },
    "r2_bucket": {
        "definition": {
            "name": "r2_bucket",
            "fields": {
                "jurisdiction": {"hidden": True, "nocase": True},
                "location": {"nocase": True, "lower": True},
                "storage_class": {"nocase": True},
                "name": {},
            },
            "create": ["POST", "/accounts/{account_id}/r2/buckets"],
            "read": ["GET", "/accounts/{account_id}/r2/buckets/{name}"],
            "update": ["PATCH", "/accounts/{account_id}/r2/buckets/{name}"],
            "delete": ["DELETE", "/accounts/{account_id}/r2/buckets/{name}"],
            "id": "name",
            "defaults": {"jurisdiction": "default", "storage_class": "Standard"},
            "option_headers": {"jurisdiction": "cf-r2-jurisdiction"},
        },
        "handler": storage.R2Bucket,
        "every": {"name": {"label": "bucket", "list": "/accounts/{account_id}/r2/buckets", "id": "name"}},
    },
    "r2_bucket_cors": {
        "definition": {
            "name": "r2_bucket_cors",
            "fields": {
                "rules": {
                    "fields": {
                        "allowed": {
                            "fields": {
                                "headers": {"unordered": True},
                                "methods": {"unordered": True, "nocase": True},
                                "origins": {"unordered": True},
                            }
                        },
                        "expose_headers": {"wire": "exposeHeaders", "unordered": True},
                        "id": {},
                        "max_age_seconds": {"wire": "maxAgeSeconds"},
                    }
                },
                "jurisdiction": {},
            },
            "create": ["PUT", "/accounts/{account_id}/r2/buckets/{bucket_name}/cors"],
            "read": ["GET", "/accounts/{account_id}/r2/buckets/{bucket_name}/cors"],
            "update": ["PUT", "/accounts/{account_id}/r2/buckets/{bucket_name}/cors"],
            "delete": ["DELETE", "/accounts/{account_id}/r2/buckets/{bucket_name}/cors"],
            "required": ["rules"],
            "option_headers": {"jurisdiction": "cf-r2-jurisdiction"},
        },
        "every": {"bucket_name": {"label": "bucket", "list": "/accounts/{account_id}/r2/buckets", "id": "name"}},
    },
    "r2_bucket_event_notification": {
        "definition": {
            "name": "r2_bucket_event_notification",
            "fields": {
                "rules": {
                    "unordered": True,
                    "fields": {
                        "actions": {"unordered": True, "nocase": True},
                        "description": {},
                        "prefix": {},
                        "suffix": {},
                    },
                },
                "jurisdiction": {},
            },
            "create": [
                "PUT",
                "/accounts/{account_id}/event_notifications/r2/{bucket_name}/configuration/queues/{queue_id}",
            ],
            "read": [
                "GET",
                "/accounts/{account_id}/event_notifications/r2/{bucket_name}/configuration/queues/{queue_id}",
            ],
            "update": [
                "PUT",
                "/accounts/{account_id}/event_notifications/r2/{bucket_name}/configuration/queues/{queue_id}",
            ],
            "delete": [
                "DELETE",
                "/accounts/{account_id}/event_notifications/r2/{bucket_name}/configuration/queues/{queue_id}",
            ],
            "required": ["rules"],
            "option_headers": {"jurisdiction": "cf-r2-jurisdiction"},
            "path_refs": {"queue_id": "queue"},
            "targets": {
                "queue": {
                    "label": "queue",
                    "list": "/accounts/{account_id}/queues",
                    "name": "queue_name",
                    "id": "queue_id",
                }
            },
        },
        "handler": storage.EventNotification,
        "every": {"bucket_name": {"label": "bucket", "list": "/accounts/{account_id}/r2/buckets", "id": "name"}},
    },
    "r2_bucket_lifecycle": {
        "definition": {
            "name": "r2_bucket_lifecycle",
            "fields": {
                "rules": {
                    "unordered": True,
                    "fields": {
                        "abort_multipart_uploads_transition": {
                            "wire": "abortMultipartUploadsTransition",
                            "fields": {
                                "condition": {"fields": {"max_age": {"wire": "maxAge"}, "type": {"nocase": True}}}
                            },
                        },
                        "conditions": {"fields": {"prefix": {}}},
                        "delete_objects_transition": {
                            "wire": "deleteObjectsTransition",
                            "fields": {
                                "condition": {
                                    "fields": {"date": {}, "max_age": {"wire": "maxAge"}, "type": {"nocase": True}}
                                }
                            },
                        },
                        "enabled": {},
                        "id": {},
                        "storage_class_transitions": {
                            "wire": "storageClassTransitions",
                            "fields": {
                                "condition": {
                                    "fields": {"date": {}, "max_age": {"wire": "maxAge"}, "type": {"nocase": True}}
                                },
                                "storage_class": {"wire": "storageClass", "nocase": True},
                            },
                        },
                    },
                },
                "jurisdiction": {},
            },
            "create": ["PUT", "/accounts/{account_id}/r2/buckets/{bucket_name}/lifecycle"],
            "read": ["GET", "/accounts/{account_id}/r2/buckets/{bucket_name}/lifecycle"],
            "update": ["PUT", "/accounts/{account_id}/r2/buckets/{bucket_name}/lifecycle"],
            "delete": ["PUT", "/accounts/{account_id}/r2/buckets/{bucket_name}/lifecycle", {"rules": []}],
            "required": ["rules"],
            "option_headers": {"jurisdiction": "cf-r2-jurisdiction"},
            "gone": {"rules": [[], None]},
        },
        "every": {"bucket_name": {"label": "bucket", "list": "/accounts/{account_id}/r2/buckets", "id": "name"}},
    },
    "r2_bucket_lock": {
        "definition": {
            "name": "r2_bucket_lock",
            "fields": {
                "rules": {
                    "unordered": True,
                    "fields": {
                        "condition": {
                            "fields": {
                                "date": {},
                                "max_age_seconds": {"wire": "maxAgeSeconds"},
                                "type": {"nocase": True},
                            }
                        },
                        "enabled": {},
                        "id": {},
                        "prefix": {},
                    },
                },
                "jurisdiction": {},
            },
            "create": ["PUT", "/accounts/{account_id}/r2/buckets/{bucket_name}/lock"],
            "read": ["GET", "/accounts/{account_id}/r2/buckets/{bucket_name}/lock"],
            "update": ["PUT", "/accounts/{account_id}/r2/buckets/{bucket_name}/lock"],
            "delete": ["DELETE", "/accounts/{account_id}/r2/buckets/{bucket_name}/lock"],
            "required": ["rules"],
            "option_headers": {"jurisdiction": "cf-r2-jurisdiction"},
            "gone": {"rules": [[], None]},
        },
        "every": {"bucket_name": {"label": "bucket", "list": "/accounts/{account_id}/r2/buckets", "id": "name"}},
    },
    "r2_bucket_sippy": {
        "definition": {
            "name": "r2_bucket_sippy",
            "fields": {
                "destination": {
                    "fields": {
                        "access_key_id": {"wire": "accessKeyId", "hidden": True},
                        "cloud_provider": {"wire": "provider", "nocase": True},
                        "secret_access_key": {"wire": "secretAccessKey", "secret": True},
                    }
                },
                "source": {
                    "fields": {
                        "access_key_id": {"wire": "accessKeyId", "hidden": True},
                        "account_key": {"wire": "accountKey", "secret": True},
                        "account_name": {"wire": "accountName", "hidden": True},
                        "bucket": {},
                        "bucket_url": {"wire": "bucketUrl"},
                        "client_email": {"wire": "clientEmail", "hidden": True},
                        "cloud_provider": {"wire": "provider", "nocase": True},
                        "container": {},
                        "private_key": {"wire": "privateKey", "secret": True},
                        "region": {},
                        "sas_token": {"wire": "sasToken", "secret": True},
                        "secret_access_key": {"wire": "secretAccessKey", "secret": True},
                    }
                },
                "jurisdiction": {},
            },
            "create": ["PUT", "/accounts/{account_id}/r2/buckets/{bucket_name}/sippy"],
            "read": ["GET", "/accounts/{account_id}/r2/buckets/{bucket_name}/sippy"],
            "update": ["PUT", "/accounts/{account_id}/r2/buckets/{bucket_name}/sippy"],
            "delete": ["DELETE", "/accounts/{account_id}/r2/buckets/{bucket_name}/sippy"],
            "required": ["source", "destination"],
            "option_headers": {"jurisdiction": "cf-r2-jurisdiction"},
            "gone": {"enabled": [False]},
        },
        "every": {"bucket_name": {"label": "bucket", "list": "/accounts/{account_id}/r2/buckets", "id": "name"}},
    },
    "r2_custom_domain": {
        "definition": {
            "name": "r2_custom_domain",
            "fields": {
                "ciphers": {"unordered": True},
                "enabled": {},
                "min_tls": {"wire": "minTLS", "nocase": True},
                "zone_id": {"wire": "zoneId"},
                "jurisdiction": {},
                "domain": {"nocase": True},
            },
            "create": ["POST", "/accounts/{account_id}/r2/buckets/{bucket_name}/domains/custom"],
            "read": ["GET", "/accounts/{account_id}/r2/buckets/{bucket_name}/domains/custom/{domain}"],
            "update": ["PUT", "/accounts/{account_id}/r2/buckets/{bucket_name}/domains/custom/{domain}"],
            "delete": ["DELETE", "/accounts/{account_id}/r2/buckets/{bucket_name}/domains/custom/{domain}"],
            "id": "domain",
            "required": ["enabled", "zone_id"],
            "immutable": ["zone_id"],
            "option_headers": {"jurisdiction": "cf-r2-jurisdiction"},
        },
        "handler": storage.R2CustomDomain,
        "every": {
            "bucket_name": {"label": "bucket", "list": "/accounts/{account_id}/r2/buckets", "id": "name"},
            "domain": {
                "label": "domain",
                "list": "/accounts/{account_id}/r2/buckets/{bucket_name}/domains/custom",
                "id": "domain",
            },
        },
    },
    "r2_data_catalog": {
        "definition": {
            "name": "r2_data_catalog",
            "fields": {"credential": {"hidden": True, "fields": {"token": {"secret": True, "needed": True}}}},
            "create": ["POST", "/accounts/{account_id}/basin-catalog/{bucket_name}/enable"],
            "read": ["GET", "/accounts/{account_id}/basin-catalog/{bucket_name}"],
            "delete": ["POST", "/accounts/{account_id}/basin-catalog/{bucket_name}/disable"],
            "immutable": ["credential"],
            "dead": {"status": ["inactive"]},
            "missing": [40401],
        },
        "every": {"bucket_name": {"label": "bucket", "list": "/accounts/{account_id}/r2/buckets", "id": "name"}},
    },
    "r2_managed_domain": {
        "definition": {
            "name": "r2_managed_domain",
            "fields": {"enabled": {}, "jurisdiction": {}},
            "create": ["PUT", "/accounts/{account_id}/r2/buckets/{bucket_name}/domains/managed"],
            "read": ["GET", "/accounts/{account_id}/r2/buckets/{bucket_name}/domains/managed"],
            "update": ["PUT", "/accounts/{account_id}/r2/buckets/{bucket_name}/domains/managed"],
            "required": ["enabled"],
            "option_headers": {"jurisdiction": "cf-r2-jurisdiction"},
        },
        "every": {"bucket_name": {"label": "bucket", "list": "/accounts/{account_id}/r2/buckets", "id": "name"}},
    },
    "regional_hostname": {
        "definition": {
            "name": "regional_hostname",
            "fields": {"region_key": {}, "routing": {"hidden": True}, "hostname": {}},
            "create": ["POST", "/zones/{zone_id}/addressing/regional_hostnames"],
            "read": ["GET", "/zones/{zone_id}/addressing/regional_hostnames/{hostname}"],
            "update": ["PATCH", "/zones/{zone_id}/addressing/regional_hostnames/{hostname}"],
            "delete": ["DELETE", "/zones/{zone_id}/addressing/regional_hostnames/{hostname}"],
            "required": ["region_key"],
            "immutable": ["routing"],
            "defaults": {"routing": "dns"},
        },
        "every": {
            "hostname": {
                "label": "hostname",
                "list": "/zones/{zone_id}/addressing/regional_hostnames",
                "id": "hostname",
            }
        },
    },
    "regional_tiered_cache": {
        "definition": {
            "name": "regional_tiered_cache",
            "fields": {"value": {"nocase": True}},
            "create": ["PATCH", "/zones/{zone_id}/cache/regional_tiered_cache"],
            "read": ["GET", "/zones/{zone_id}/cache/regional_tiered_cache"],
            "update": ["PATCH", "/zones/{zone_id}/cache/regional_tiered_cache"],
            "required": ["value"],
            "defaults": {"value": "off"},
        }
    },
    "ruleset": {
        "definition": {
            "name": "ruleset",
            "fields": {
                "description": {},
                "kind": {"nocase": True},
                "name": {},
                "phase": {"nocase": True},
                "rules": {
                    "fields": {
                        "action": {"nocase": True},
                        "action_parameters": {
                            "kept": True,
                            "fields": {
                                "additional_cacheable_ports": {},
                                "algorithms": {"fields": {"name": {"nocase": True}}},
                                "asset_name": {},
                                "automatic_https_rewrites": {},
                                "autominify": {
                                    "fields": {
                                        "css": {"default": False},
                                        "html": {"default": False},
                                        "js": {"default": False},
                                    }
                                },
                                "bic": {},
                                "browser_ttl": {"fields": {"default": {}, "mode": {"nocase": True}}},
                                "cache": {},
                                "cache_key": {
                                    "fields": {
                                        "cache_by_device_type": {},
                                        "cache_deception_armor": {},
                                        "custom_key": {
                                            "fields": {
                                                "cookie": {"fields": {"check_presence": {}, "include": {}}},
                                                "header": {
                                                    "fields": {
                                                        "check_presence": {},
                                                        "contains": {"map": True},
                                                        "exclude_origin": {},
                                                        "include": {},
                                                    }
                                                },
                                                "host": {"fields": {"resolved": {}}},
                                                "query_string": {
                                                    "fields": {
                                                        "exclude": {"fields": {"all": {}, "list": {}}},
                                                        "include": {"fields": {"all": {}, "list": {}}},
                                                    }
                                                },
                                                "user": {"fields": {"device_type": {}, "geo": {}, "lang": {}}},
                                            }
                                        },
                                        "ignore_query_strings_order": {},
                                    }
                                },
                                "cache_reserve": {"fields": {"eligible": {}, "minimum_file_size": {}}},
                                "content": {},
                                "content_converter": {},
                                "content_type": {"nocase": True},
                                "cookie_fields": {"fields": {"name": {}}},
                                "disable_apps": {},
                                "disable_rum": {},
                                "disable_zaraz": {},
                                "edge_ttl": {
                                    "fields": {
                                        "default": {},
                                        "mode": {"nocase": True},
                                        "status_code_ttl": {
                                            "fields": {
                                                "status_code": {},
                                                "status_code_range": {"fields": {"from": {}, "to": {}}},
                                                "value": {},
                                            }
                                        },
                                    }
                                },
                                "email_obfuscation": {},
                                "expression": {},
                                "fonts": {},
                                "from_list": {"fields": {"key": {}, "name": {}}},
                                "from_value": {
                                    "fields": {
                                        "preserve_query_string": {"default": False},
                                        "status_code": {},
                                        "target_url": {"fields": {"expression": {}, "value": {}}},
                                    }
                                },
                                "headers": {
                                    "map": True,
                                    "fields": {"expression": {}, "operation": {"nocase": True}, "value": {}},
                                },
                                "host_header": {},
                                "hotlink_protection": {},
                                "id": {"ref": "managed_ruleset"},
                                "immutable": {
                                    "fields": {"cloudflare_only": {"default": False}, "operation": {"nocase": True}}
                                },
                                "increment": {},
                                "matched_data": {"fields": {"public_key": {}}},
                                "max_age": {
                                    "wire": "max-age",
                                    "fields": {
                                        "cloudflare_only": {"default": False},
                                        "operation": {"nocase": True},
                                        "value": {},
                                    },
                                },
                                "mirage": {},
                                "must_revalidate": {
                                    "wire": "must-revalidate",
                                    "fields": {"cloudflare_only": {"default": False}, "operation": {"nocase": True}},
                                },
                                "must_understand": {
                                    "wire": "must-understand",
                                    "fields": {"cloudflare_only": {"default": False}, "operation": {"nocase": True}},
                                },
                                "no_cache": {
                                    "wire": "no-cache",
                                    "fields": {
                                        "cloudflare_only": {"default": False},
                                        "operation": {"nocase": True},
                                        "qualifiers": {},
                                    },
                                },
                                "no_store": {
                                    "wire": "no-store",
                                    "fields": {"cloudflare_only": {"default": False}, "operation": {"nocase": True}},
                                },
                                "no_transform": {
                                    "wire": "no-transform",
                                    "fields": {"cloudflare_only": {"default": False}, "operation": {"nocase": True}},
                                },
                                "operation": {"nocase": True},
                                "opportunistic_encryption": {},
                                "origin": {"fields": {"host": {}, "port": {}}},
                                "origin_cache_control": {},
                                "origin_error_page_passthru": {},
                                "origin_range_requests": {"fields": {"mode": {}}},
                                "overrides": {
                                    "fields": {
                                        "action": {},
                                        "categories": {
                                            "fields": {
                                                "action": {},
                                                "category": {},
                                                "enabled": {},
                                                "sensitivity_level": {"nocase": True},
                                            }
                                        },
                                        "enabled": {},
                                        "rules": {
                                            "fields": {
                                                "action": {},
                                                "enabled": {},
                                                "id": {},
                                                "score_threshold": {},
                                                "sensitivity_level": {"nocase": True},
                                            }
                                        },
                                        "sensitivity_level": {"nocase": True},
                                    }
                                },
                                "phases": {"nocase": True},
                                "polish": {"nocase": True},
                                "private": {
                                    "fields": {
                                        "cloudflare_only": {"default": False},
                                        "operation": {"nocase": True},
                                        "qualifiers": {},
                                    }
                                },
                                "products": {"nocase": True},
                                "proxy_revalidate": {
                                    "wire": "proxy-revalidate",
                                    "fields": {"cloudflare_only": {"default": False}, "operation": {"nocase": True}},
                                },
                                "public": {
                                    "fields": {"cloudflare_only": {"default": False}, "operation": {"nocase": True}}
                                },
                                "raw_response_fields": {
                                    "fields": {"name": {}, "preserve_duplicates": {"default": False}}
                                },
                                "read_timeout": {},
                                "redirects_for_ai_training": {},
                                "request_body_buffering": {"nocase": True},
                                "request_fields": {"fields": {"name": {}}},
                                "respect_strong_etags": {},
                                "response": {"fields": {"content": {}, "content_type": {}, "status_code": {}}},
                                "response_body_buffering": {"nocase": True},
                                "response_fields": {"fields": {"name": {}, "preserve_duplicates": {"default": False}}},
                                "rocket_loader": {},
                                "rules": {"map": True},
                                "ruleset": {"nocase": True},
                                "rulesets": {},
                                "s_maxage": {
                                    "wire": "s-maxage",
                                    "fields": {
                                        "cloudflare_only": {"default": False},
                                        "operation": {"nocase": True},
                                        "value": {},
                                    },
                                },
                                "security_level": {"nocase": True},
                                "serve_stale": {"fields": {"disable_stale_while_updating": {}}},
                                "server_side_excludes": {},
                                "sni": {"fields": {"value": {}}},
                                "ssl": {"nocase": True},
                                "stale_if_error": {
                                    "wire": "stale-if-error",
                                    "fields": {
                                        "cloudflare_only": {"default": False},
                                        "operation": {"nocase": True},
                                        "value": {},
                                    },
                                },
                                "stale_while_revalidate": {
                                    "wire": "stale-while-revalidate",
                                    "fields": {
                                        "cloudflare_only": {"default": False},
                                        "operation": {"nocase": True},
                                        "value": {},
                                    },
                                },
                                "status_code": {},
                                "strip_etags": {},
                                "strip_last_modified": {},
                                "strip_set_cookie": {},
                                "sxg": {},
                                "transformed_request_fields": {"fields": {"name": {}}},
                                "uri": {
                                    "fields": {
                                        "path": {"fields": {"expression": {}, "value": {}}},
                                        "query": {"fields": {"expression": {}, "value": {}}},
                                    }
                                },
                                "values": {},
                                "vary": {
                                    "fields": {
                                        "default": {"fields": {"action": {}}},
                                        "headers": {
                                            "map": True,
                                            "fields": {"action": {}, "languages": {}, "media_types": {}},
                                        },
                                    }
                                },
                                "webmcp_enabled": {},
                                "webmcp_packs": {},
                            },
                        },
                        "description": {"kept": True},
                        "enabled": {"default": True},
                        "exposed_credential_check": {"fields": {"password_expression": {}, "username_expression": {}}},
                        "expression": {},
                        "logging": {"kept": True, "fields": {"enabled": {"kept": True}}},
                        "ratelimit": {
                            "fields": {
                                "characteristics": {},
                                "counting_expression": {},
                                "mitigation_timeout": {"kept": True},
                                "period": {},
                                "requests_per_period": {},
                                "requests_to_origin": {"default": False},
                                "score_per_period": {},
                                "score_response_header_name": {},
                            }
                        },
                        "ref": {"kept": True},
                    }
                },
            },
            "create": ["POST", "/{scope}/rulesets"],
            "read": ["GET", "/{scope}/rulesets/{id}"],
            "update": ["PUT", "/{scope}/rulesets/{id}"],
            "delete": ["DELETE", "/{scope}/rulesets/{id}"],
            "list": "/{scope}/rulesets",
            "match": ["name"],
            "required": ["phase"],
            "immutable": ["kind", "name", "phase"],
            "targets": {
                "managed_ruleset": {"label": "ruleset", "list": "/{scope}/rulesets", "name": "name", "id": "id"}
            },
        },
        "handler": rulesets.Ruleset,
        "builtin": {"kind": ["managed"]},
    },
    "schema_validation_operation_settings": {
        "definition": {
            "name": "schema_validation_operation_settings",
            "fields": {"mitigation_action": {"nocase": True}},
            "create": ["PUT", "/zones/{zone_id}/schema_validation/settings/operations/{operation_id}"],
            "read": ["GET", "/zones/{zone_id}/schema_validation/settings/operations/{operation_id}"],
            "update": ["PUT", "/zones/{zone_id}/schema_validation/settings/operations/{operation_id}"],
            "delete": ["DELETE", "/zones/{zone_id}/schema_validation/settings/operations/{operation_id}"],
            "required": ["mitigation_action"],
        },
        "every": {
            "operation_id": {
                "label": "operation",
                "list": "/zones/{zone_id}/schema_validation/settings/operations",
                "id": "operation_id",
            }
        },
    },
    "schema_validation_schemas": {
        "definition": {
            "name": "schema_validation_schemas",
            "fields": {"kind": {"nocase": True}, "name": {}, "source": {}, "validation_enabled": {}},
            "create": ["POST", "/zones/{zone_id}/schema_validation/schemas"],
            "read": ["GET", "/zones/{zone_id}/schema_validation/schemas/{id}"],
            "update": ["PATCH", "/zones/{zone_id}/schema_validation/schemas/{id}"],
            "delete": ["DELETE", "/zones/{zone_id}/schema_validation/schemas/{id}"],
            "list": "/zones/{zone_id}/schema_validation/schemas",
            "id": "schema_id",
            "match": ["name"],
            "required": ["kind", "name", "source", "validation_enabled"],
            "immutable": ["kind", "name", "source"],
        }
    },
    "schema_validation_settings": {
        "definition": {
            "name": "schema_validation_settings",
            "fields": {
                "validation_default_mitigation_action": {"nocase": True},
                "validation_override_mitigation_action": {"nocase": True},
            },
            "create": ["PUT", "/zones/{zone_id}/schema_validation/settings"],
            "read": ["GET", "/zones/{zone_id}/schema_validation/settings"],
            "update": ["PUT", "/zones/{zone_id}/schema_validation/settings"],
            "required": ["validation_default_mitigation_action"],
        }
    },
    "secrets_store": {
        "definition": {
            "name": "secrets_store",
            "fields": {"name": {}},
            "create": ["POST", "/accounts/{account_id}/secrets_store/stores"],
            "read": ["GET", "/accounts/{account_id}/secrets_store/stores/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/secrets_store/stores/{id}"],
            "list": "/accounts/{account_id}/secrets_store/stores",
            "match": ["name"],
            "required": ["name"],
            "immutable": ["name"],
        }
    },
    "secrets_store_secret": {
        "definition": {
            "name": "secrets_store_secret",
            "fields": {
                "comment": {},
                "name": {},
                "scopes": {"unordered": True, "nocase": True},
                "value": {"secret": True, "needed": True},
            },
            "create": ["POST", "/accounts/{account_id}/secrets_store/stores/{store_id}/secrets"],
            "read": ["GET", "/accounts/{account_id}/secrets_store/stores/{store_id}/secrets/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/secrets_store/stores/{store_id}/secrets/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/secrets_store/stores/{store_id}/secrets/{id}"],
            "list": "/accounts/{account_id}/secrets_store/stores/{store_id}/secrets",
            "match": ["name"],
            "required": ["name", "value"],
            "immutable": ["name"],
            "body": "list",
            "path_refs": {"store_id": "secrets_store"},
            "targets": {
                "secrets_store": {
                    "label": "secrets store",
                    "list": "/accounts/{account_id}/secrets_store/stores",
                    "name": "name",
                    "id": "id",
                }
            },
        }
    },
    "security_insights_configuration": {
        "definition": {
            "name": "security_insights_configuration",
            "fields": {"scans_enabled": {}},
            "create": ["PUT", "/accounts/{account_id}/security-center/state"],
            "read": ["GET", "/accounts/{account_id}/security-center/state"],
            "update": ["PUT", "/accounts/{account_id}/security-center/state"],
            "required": ["scans_enabled"],
        }
    },
    "security_txt": {
        "definition": {
            "name": "security_txt",
            "fields": {
                "acknowledgments": {"unordered": True},
                "canonical": {"unordered": True},
                "contact": {"unordered": True},
                "enabled": {},
                "encryption": {"unordered": True},
                "expires": {},
                "hiring": {"unordered": True},
                "policy": {"unordered": True},
                "preferred_languages": {},
            },
            "create": ["PUT", "/zones/{zone_id}/security-center/securitytxt"],
            "read": ["GET", "/zones/{zone_id}/security-center/securitytxt"],
            "update": ["PUT", "/zones/{zone_id}/security-center/securitytxt"],
            "delete": ["DELETE", "/zones/{zone_id}/security-center/securitytxt"],
            "required": ["contact", "enabled", "expires"],
        }
    },
    "share": {
        "definition": {
            "name": "share",
            "fields": {
                "excluded_recipients": {"unordered": True, "hidden": True, "fields": {"account_id": {}}},
                "name": {},
                "recipients": {
                    "unordered": True,
                    "hidden": True,
                    "fields": {"organization_id": {}, "recipient_account_id": {}},
                },
                "resources": {
                    "unordered": True,
                    "hidden": True,
                    "fields": {
                        "meta": {},
                        "resource_account_id": {},
                        "resource_id": {},
                        "resource_type": {"nocase": True},
                    },
                },
                "tags": {"map": True},
            },
            "create": ["POST", "/accounts/{account_id}/shares"],
            "read": ["GET", "/accounts/{account_id}/shares/{id}"],
            "update": ["PUT", "/accounts/{account_id}/shares/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/shares/{id}"],
            "list": "/accounts/{account_id}/shares",
            "match": ["name"],
            "required": ["name"],
            "immutable": ["excluded_recipients", "recipients", "resources"],
        }
    },
    "share_recipient": {
        "definition": {
            "name": "share_recipient",
            "fields": {"recipient_account_id": {"wire": "account_id", "hidden": True}},
            "create": ["POST", "/accounts/{account_id}/shares/{share_id}/recipients"],
            "read": ["GET", "/accounts/{account_id}/shares/{share_id}/recipients/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/shares/{share_id}/recipients/{id}"],
            "list": "/accounts/{account_id}/shares/{share_id}/recipients",
            "match": ["recipient_account_id"],
            "required": ["recipient_account_id"],
            "immutable": ["recipient_account_id"],
            "path_refs": {"share_id": "share"},
            "targets": {
                "share": {
                    "label": "resource share",
                    "list": "/accounts/{account_id}/shares",
                    "name": "name",
                    "id": "id",
                }
            },
        }
    },
    "share_resource": {
        "definition": {
            "name": "share_resource",
            "fields": {"meta": {}, "resource_account_id": {}, "resource_id": {}, "resource_type": {"nocase": True}},
            "create": ["POST", "/accounts/{account_id}/shares/{share_id}/resources"],
            "read": ["GET", "/accounts/{account_id}/shares/{share_id}/resources/{id}"],
            "update": ["PUT", "/accounts/{account_id}/shares/{share_id}/resources/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/shares/{share_id}/resources/{id}"],
            "list": "/accounts/{account_id}/shares/{share_id}/resources",
            "match": ["resource_id", "resource_type"],
            "query": {"resource_type": "resource_type"},
            "required": ["meta", "resource_account_id", "resource_id", "resource_type"],
            "immutable": ["resource_account_id", "resource_id", "resource_type"],
            "path_refs": {"share_id": "share"},
            "targets": {
                "share": {
                    "label": "resource share",
                    "list": "/accounts/{account_id}/shares",
                    "name": "name",
                    "id": "id",
                }
            },
        }
    },
    "snippet": {
        "definition": {
            "name": "snippet",
            "fields": {
                "files": {"unordered": True, "fields": {"name": {}, "content": {}}},
                "main_module": {"hidden": True},
            },
            "create": ["PUT", "/zones/{zone_id}/snippets/{snippet_name}"],
            "read": ["GET", "/zones/{zone_id}/snippets/{snippet_name}"],
            "update": ["PUT", "/zones/{zone_id}/snippets/{snippet_name}"],
            "delete": ["DELETE", "/zones/{zone_id}/snippets/{snippet_name}"],
            "required": ["files", "main_module"],
        },
        "handler": delivery.Snippet,
        "every": {"snippet_name": {"label": "snippet", "list": "/zones/{zone_id}/snippets", "id": "snippet_name"}},
    },
    "snippet_rules": {
        "definition": {
            "name": "snippet_rules",
            "fields": {
                "rules": {
                    "hidden": True,
                    "fields": {
                        "description": {"kept": True},
                        "enabled": {"default": False},
                        "expression": {},
                        "snippet_name": {},
                    },
                }
            },
            "create": ["PUT", "/zones/{zone_id}/snippets/snippet_rules"],
            "read": ["GET", "/zones/{zone_id}/snippets/snippet_rules"],
            "update": ["PUT", "/zones/{zone_id}/snippets/snippet_rules"],
            "delete": ["DELETE", "/zones/{zone_id}/snippets/snippet_rules"],
            "required": ["rules"],
            "missing": [10003],
        }
    },
    "spectrum_application": {
        "definition": {
            "name": "spectrum_application",
            "fields": {
                "argo_smart_routing": {},
                "dns": {"fields": {"name": {"nocase": True}, "type": {"nocase": True}}},
                "edge_alpn_protocols": {},
                "edge_ips": {
                    "fields": {"connectivity": {"nocase": True}, "ips": {"unordered": True}, "type": {"nocase": True}}
                },
                "ip_firewall": {},
                "origin_direct": {"unordered": True},
                "origin_dns": {"fields": {"name": {"nocase": True}, "ttl": {}, "type": {"nocase": True}}},
                "origin_port": {},
                "origin_worker_id": {},
                "protocol": {"nocase": True},
                "proxy_protocol": {"nocase": True},
                "tls": {"nocase": True},
                "traffic_type": {"nocase": True},
                "virtual_network_id": {"ref": "virtual_network"},
            },
            "create": ["POST", "/zones/{zone_id}/spectrum/apps"],
            "read": ["GET", "/zones/{zone_id}/spectrum/apps/{id}"],
            "update": ["PUT", "/zones/{zone_id}/spectrum/apps/{id}"],
            "delete": ["DELETE", "/zones/{zone_id}/spectrum/apps/{id}"],
            "list": "/zones/{zone_id}/spectrum/apps",
            "match": ["protocol", "dns"],
            "required": ["dns", "protocol"],
            "defaults": {"argo_smart_routing": False, "ip_firewall": False, "tls": "off", "traffic_type": "direct"},
            "targets": {
                "virtual_network": {
                    "label": "virtual network",
                    "list": "/accounts/{account_id}/teamnet/virtual_networks",
                    "name": "name",
                    "id": "id",
                    "list_query": {"is_deleted": False},
                    "dead": {"deleted_at": ["*"]},
                }
            },
        }
    },
    "sso_connector": {
        "definition": {
            "name": "sso_connector",
            "fields": {
                "begin_verification": {"hidden": True},
                "email_domain": {"nocase": True},
                "enabled": {},
                "use_fedramp_language": {},
            },
            "create": ["POST", "/accounts/{account_id}/sso_connectors"],
            "read": ["GET", "/accounts/{account_id}/sso_connectors/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/sso_connectors/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/sso_connectors/{id}"],
            "list": "/accounts/{account_id}/sso_connectors",
            "match": ["email_domain"],
            "required": ["email_domain"],
            "immutable": ["begin_verification", "email_domain"],
            "defaults": {"begin_verification": True, "use_fedramp_language": False},
        }
    },
    "stream": {
        "definition": {
            "name": "stream",
            "fields": {
                "allowed_origins": {"wire": "allowedOrigins", "unordered": True},
                "creator": {},
                "meta": {},
                "public_details": {
                    "wire": "publicDetails",
                    "fields": {"channel_link": {}, "logo": {}, "share_link": {}, "title": {}},
                },
                "require_signed_urls": {"wire": "requireSignedURLs"},
                "scheduled_deletion": {"wire": "scheduledDeletion"},
                "thumbnail_timestamp_pct": {"wire": "thumbnailTimestampPct"},
            },
            "create": ["POST", "/accounts/{account_id}/stream/copy"],
            "read": ["GET", "/accounts/{account_id}/stream/{id}"],
            "update": ["POST", "/accounts/{account_id}/stream/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/stream/{id}"],
            "list": "/accounts/{account_id}/stream",
            "id": "uid",
            "match": ["name"],
            "required": ["name", "url"],
            "defaults": {"requireSignedURLs": False, "thumbnailTimestampPct": 0},
        },
        "handler": media.Video,
    },
    "stream_audio_track": {
        "definition": {
            "name": "stream_audio_track",
            "fields": {"default": {"hidden": True}, "label": {"hidden": True}},
            "create": ["POST", "/accounts/{account_id}/stream/{identifier}/audio/copy"],
            "update": ["PATCH", "/accounts/{account_id}/stream/{identifier}/audio/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/stream/{identifier}/audio/{id}"],
            "list": "/accounts/{account_id}/stream/{identifier}/audio",
            "id": "uid",
            "match": ["label"],
            "required": ["label", "url"],
            "defaults": {"default": False},
        },
        "handler": media.AudioTrack,
        "every": {"identifier": {"label": "video", "list": "/accounts/{account_id}/stream", "id": "uid"}},
    },
    "stream_caption_language": {
        "definition": {
            "name": "stream_caption_language",
            "fields": {},
            "create": ["POST", "/accounts/{account_id}/stream/{identifier}/captions/{language}/generate"],
            "read": ["GET", "/accounts/{account_id}/stream/{identifier}/captions/{language}"],
            "update": ["PUT", "/accounts/{account_id}/stream/{identifier}/captions/{language}"],
            "delete": ["DELETE", "/accounts/{account_id}/stream/{identifier}/captions/{language}"],
        },
        "handler": media.Captions,
        "every": {
            "identifier": {"label": "video", "list": "/accounts/{account_id}/stream", "id": "uid"},
            "language": {
                "label": "language",
                "list": "/accounts/{account_id}/stream/{identifier}/captions",
                "id": "language",
            },
        },
    },
    "stream_download": {
        "definition": {
            "name": "stream_download",
            "fields": {},
            "create": ["POST", "/accounts/{account_id}/stream/{identifier}/downloads"],
            "read": ["GET", "/accounts/{account_id}/stream/{identifier}/downloads"],
            "delete": ["DELETE", "/accounts/{account_id}/stream/{identifier}/downloads"],
        },
        "every": {"identifier": {"label": "video", "list": "/accounts/{account_id}/stream", "id": "uid"}},
    },
    "stream_key": {
        "definition": {
            "name": "stream_key",
            "fields": {},
            "create": ["POST", "/accounts/{account_id}/stream/keys"],
            "delete": ["DELETE", "/accounts/{account_id}/stream/keys/{id}"],
            "list": "/accounts/{account_id}/stream/keys",
        },
        "handler": media.SigningKey,
    },
    "stream_live_input": {
        "definition": {
            "name": "stream_live_input",
            "fields": {
                "default_creator": {"wire": "defaultCreator", "hidden": True},
                "delete_recording_after_days": {"wire": "deleteRecordingAfterDays"},
                "enabled": {},
                "meta": {},
                "prefer_low_latency": {"wire": "preferLowLatency"},
                "recording": {
                    "fields": {
                        "allowed_origins": {"wire": "allowedOrigins", "unordered": True},
                        "hide_live_viewer_count": {"wire": "hideLiveViewerCount"},
                        "mode": {"nocase": True},
                        "require_signed_urls": {"wire": "requireSignedURLs"},
                        "timeout_seconds": {"wire": "timeoutSeconds"},
                    }
                },
            },
            "create": ["POST", "/accounts/{account_id}/stream/live_inputs"],
            "read": ["GET", "/accounts/{account_id}/stream/live_inputs/{id}"],
            "update": ["PUT", "/accounts/{account_id}/stream/live_inputs/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/stream/live_inputs/{id}"],
            "list": "/accounts/{account_id}/stream/live_inputs",
            "id": "uid",
            "match": ["name"],
            "required": ["name"],
            "defaults": {"enabled": True, "preferLowLatency": False},
        },
        "handler": media.NamedByMeta,
    },
    "stream_watermark": {
        "definition": {
            "name": "stream_watermark",
            "fields": {"name": {}, "opacity": {}, "padding": {}, "position": {}, "scale": {}, "url": {"hidden": True}},
            "create": ["POST", "/accounts/{account_id}/stream/watermarks"],
            "read": ["GET", "/accounts/{account_id}/stream/watermarks/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/stream/watermarks/{id}"],
            "list": "/accounts/{account_id}/stream/watermarks",
            "id": "uid",
            "match": ["name"],
            "required": ["name"],
            "immutable": ["name", "opacity", "padding", "position", "scale", "url"],
            "defaults": {"opacity": 1, "padding": 0.05, "position": "upperRight", "scale": 0.15},
        },
        "handler": media.Watermark,
    },
    "stream_webhook": {
        "definition": {
            "name": "stream_webhook",
            "fields": {"notification_url": {"wire": "notificationUrl"}},
            "create": ["PUT", "/accounts/{account_id}/stream/webhook"],
            "read": ["GET", "/accounts/{account_id}/stream/webhook"],
            "update": ["PUT", "/accounts/{account_id}/stream/webhook"],
            "delete": ["DELETE", "/accounts/{account_id}/stream/webhook"],
            "missing": [10003],
        }
    },
    "tiered_cache": {
        "definition": {
            "name": "tiered_cache",
            "fields": {"value": {"nocase": True}},
            "create": ["PATCH", "/zones/{zone_id}/cache/tiered_cache_smart_topology_enable"],
            "read": ["GET", "/zones/{zone_id}/cache/tiered_cache_smart_topology_enable"],
            "update": ["PATCH", "/zones/{zone_id}/cache/tiered_cache_smart_topology_enable"],
            "delete": ["DELETE", "/zones/{zone_id}/cache/tiered_cache_smart_topology_enable"],
            "required": ["value"],
            "gone": {"value": ["off"]},
        }
    },
    "token_validation_config": {
        "definition": {
            "name": "token_validation_config",
            "fields": {
                "credentials": {
                    "fields": {
                        "keys": {
                            "unordered": True,
                            "fields": {
                                "alg": {"nocase": True},
                                "crv": {"nocase": True},
                                "e": {},
                                "k": {"hidden": True},
                                "kid": {},
                                "kty": {"nocase": True},
                                "n": {},
                                "x": {},
                                "y": {},
                            },
                        }
                    }
                },
                "description": {},
                "title": {},
                "token_sources": {"unordered": True},
                "token_type": {"nocase": True},
            },
            "create": ["POST", "/zones/{zone_id}/token_validation/config"],
            "read": ["GET", "/zones/{zone_id}/token_validation/config/{id}"],
            "update": ["PATCH", "/zones/{zone_id}/token_validation/config/{id}"],
            "delete": ["DELETE", "/zones/{zone_id}/token_validation/config/{id}"],
            "list": "/zones/{zone_id}/token_validation/config",
            "match": ["title"],
            "required": ["credentials", "description", "title", "token_sources", "token_type"],
            "immutable": ["credentials", "token_type"],
        }
    },
    "token_validation_rules": {
        "definition": {
            "name": "token_validation_rules",
            "fields": {
                "action": {"nocase": True},
                "description": {},
                "enabled": {},
                "expression": {},
                "position": {"hidden": True, "fields": {"after": {}, "before": {}, "index": {}}},
                "selector": {
                    "fields": {"exclude": {"fields": {"operation_ids": {}}}, "include": {"fields": {"host": {}}}}
                },
                "title": {},
            },
            "create": ["POST", "/zones/{zone_id}/token_validation/rules"],
            "read": ["GET", "/zones/{zone_id}/token_validation/rules/{id}"],
            "update": ["PATCH", "/zones/{zone_id}/token_validation/rules/{id}"],
            "delete": ["DELETE", "/zones/{zone_id}/token_validation/rules/{id}"],
            "list": "/zones/{zone_id}/token_validation/rules",
            "match": ["title"],
            "required": ["action", "description", "enabled", "expression", "selector", "title"],
        }
    },
    "total_tls": {
        "definition": {
            "name": "total_tls",
            "fields": {"certificate_authority": {"nocase": True}, "enabled": {}},
            "create": ["POST", "/zones/{zone_id}/acm/total_tls"],
            "read": ["GET", "/zones/{zone_id}/acm/total_tls"],
            "update": ["POST", "/zones/{zone_id}/acm/total_tls"],
            "required": ["enabled"],
        }
    },
    "turnstile_widget": {
        "definition": {
            "name": "turnstile_widget",
            "fields": {
                "bot_fight_mode": {},
                "clearance_level": {"nocase": True},
                "domains": {"unordered": True},
                "ephemeral_id": {},
                "mode": {"nocase": True},
                "name": {},
                "offlabel": {},
                "region": {"nocase": True},
            },
            "create": ["POST", "/accounts/{account_id}/challenges/widgets"],
            "read": ["GET", "/accounts/{account_id}/challenges/widgets/{id}"],
            "update": ["PUT", "/accounts/{account_id}/challenges/widgets/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/challenges/widgets/{id}"],
            "list": "/accounts/{account_id}/challenges/widgets",
            "id": "sitekey",
            "match": ["name"],
            "required": ["domains", "mode", "name"],
            "immutable": ["region"],
            "defaults": {"offlabel": False, "region": "world"},
        }
    },
    "universal_ssl_setting": {
        "definition": {
            "name": "universal_ssl_setting",
            "fields": {"enabled": {}},
            "create": ["PATCH", "/zones/{zone_id}/ssl/universal/settings"],
            "read": ["GET", "/zones/{zone_id}/ssl/universal/settings"],
            "update": ["PATCH", "/zones/{zone_id}/ssl/universal/settings"],
        }
    },
    "url_normalization_settings": {
        "definition": {
            "name": "url_normalization_settings",
            "fields": {"scope": {"nocase": True}, "type": {"nocase": True}},
            "create": ["PUT", "/zones/{zone_id}/url_normalization"],
            "read": ["GET", "/zones/{zone_id}/url_normalization"],
            "update": ["PUT", "/zones/{zone_id}/url_normalization"],
            "delete": ["DELETE", "/zones/{zone_id}/url_normalization"],
            "required": ["scope", "type"],
        }
    },
    "user": {
        "definition": {
            "name": "user",
            "fields": {"country": {}, "first_name": {}, "last_name": {}, "telephone": {}, "zipcode": {}},
            "create": ["PATCH", "/user"],
            "read": ["GET", "/user"],
            "update": ["PATCH", "/user"],
        }
    },
    "user_agent_blocking_rule": {
        "definition": {
            "name": "user_agent_blocking_rule",
            "fields": {
                "configuration": {"fields": {"target": {"nocase": True}, "value": {}}},
                "description": {},
                "mode": {"nocase": True},
                "paused": {},
            },
            "create": ["POST", "/zones/{zone_id}/firewall/ua_rules"],
            "read": ["GET", "/zones/{zone_id}/firewall/ua_rules/{id}"],
            "update": ["PUT", "/zones/{zone_id}/firewall/ua_rules/{id}"],
            "delete": ["DELETE", "/zones/{zone_id}/firewall/ua_rules/{id}"],
            "list": "/zones/{zone_id}/firewall/ua_rules",
            "match": ["configuration"],
            "required": ["configuration", "mode"],
            "defaults": {"paused": False},
        }
    },
    "user_group": {
        "definition": {
            "name": "user_group",
            "fields": {
                "name": {},
                "policies": {
                    "unordered": True,
                    "fields": {
                        "access": {"nocase": True},
                        "permission_groups": {"unordered": True, "fields": {"id": {"ref": "permission_group"}}},
                        "resource_groups": {"unordered": True, "fields": {"id": {"ref": "resource_group"}}},
                    },
                },
            },
            "create": ["POST", "/accounts/{account_id}/iam/user_groups"],
            "read": ["GET", "/accounts/{account_id}/iam/user_groups/{id}"],
            "update": ["PUT", "/accounts/{account_id}/iam/user_groups/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/iam/user_groups/{id}"],
            "list": "/accounts/{account_id}/iam/user_groups",
            "match": ["name"],
            "query": {"name": "name"},
            "required": ["name"],
            "targets": {
                "permission_group": {
                    "label": "permission group",
                    "list": "/accounts/{account_id}/iam/permission_groups",
                    "name": "name",
                    "id": "id",
                },
                "resource_group": {
                    "label": "resource group",
                    "list": "/accounts/{account_id}/iam/resource_groups",
                    "name": "name",
                    "id": "id",
                },
            },
        },
        "handler": accounts.UserGroup,
    },
    "user_group_members": {
        "definition": {
            "name": "user_group_members",
            "fields": {"members": {"unordered": True, "fields": {"id": {"ref": "member"}}}},
            "create": ["PUT", "/accounts/{account_id}/iam/user_groups/{user_group_id}/members"],
            "read": ["GET", "/accounts/{account_id}/iam/user_groups/{user_group_id}/members"],
            "update": ["PUT", "/accounts/{account_id}/iam/user_groups/{user_group_id}/members"],
            "delete": ["PUT", "/accounts/{account_id}/iam/user_groups/{user_group_id}/members", []],
            "required": ["members"],
            "gone": {"members": [[]]},
            "whole": "members",
            "path_refs": {"user_group_id": "user_group"},
            "targets": {
                "member": {
                    "label": "account member",
                    "list": "/accounts/{account_id}/members",
                    "name": "user.email",
                    "id": "id",
                },
                "user_group": {
                    "label": "user group",
                    "list": "/accounts/{account_id}/iam/user_groups",
                    "name": "name",
                    "id": "id",
                },
            },
        }
    },
    "vulnerability_scanner_credential": {
        "definition": {
            "name": "vulnerability_scanner_credential",
            "fields": {
                "location": {"nocase": True},
                "location_name": {},
                "name": {},
                "value": {"secret": True, "needed": True},
            },
            "create": ["POST", "/accounts/{account_id}/vuln_scanner/credential_sets/{credential_set_id}/credentials"],
            "read": ["GET", "/accounts/{account_id}/vuln_scanner/credential_sets/{credential_set_id}/credentials/{id}"],
            "update": [
                "PUT",
                "/accounts/{account_id}/vuln_scanner/credential_sets/{credential_set_id}/credentials/{id}",
            ],
            "delete": [
                "DELETE",
                "/accounts/{account_id}/vuln_scanner/credential_sets/{credential_set_id}/credentials/{id}",
            ],
            "list": "/accounts/{account_id}/vuln_scanner/credential_sets/{credential_set_id}/credentials",
            "match": ["name"],
            "required": ["location", "location_name", "name", "value"],
            "path_refs": {"credential_set_id": "credential_set"},
            "targets": {
                "credential_set": {
                    "label": "credential set",
                    "list": "/accounts/{account_id}/vuln_scanner/credential_sets",
                    "name": "name",
                    "id": "id",
                }
            },
        }
    },
    "vulnerability_scanner_credential_set": {
        "definition": {
            "name": "vulnerability_scanner_credential_set",
            "fields": {"name": {}},
            "create": ["POST", "/accounts/{account_id}/vuln_scanner/credential_sets"],
            "read": ["GET", "/accounts/{account_id}/vuln_scanner/credential_sets/{id}"],
            "update": ["PUT", "/accounts/{account_id}/vuln_scanner/credential_sets/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/vuln_scanner/credential_sets/{id}"],
            "list": "/accounts/{account_id}/vuln_scanner/credential_sets",
            "match": ["name"],
            "required": ["name"],
        }
    },
    "vulnerability_scanner_target_environment": {
        "definition": {
            "name": "vulnerability_scanner_target_environment",
            "fields": {"description": {}, "name": {}, "target": {"fields": {"type": {"nocase": True}, "zone_tag": {}}}},
            "create": ["POST", "/accounts/{account_id}/vuln_scanner/target_environments"],
            "read": ["GET", "/accounts/{account_id}/vuln_scanner/target_environments/{id}"],
            "update": ["PUT", "/accounts/{account_id}/vuln_scanner/target_environments/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/vuln_scanner/target_environments/{id}"],
            "list": "/accounts/{account_id}/vuln_scanner/target_environments",
            "match": ["name"],
            "required": ["name", "target"],
        }
    },
    "waf_payload_logging_key": {
        "definition": {
            "name": "waf_payload_logging_key",
            "fields": {"public_key": {}},
            "create": ["PUT", "/{scope}/firewall/payload_logging/key"],
            "read": ["GET", "/{scope}/firewall/payload_logging/key"],
            "update": ["PUT", "/{scope}/firewall/payload_logging/key"],
            "delete": ["DELETE", "/{scope}/firewall/payload_logging/key"],
            "required": ["public_key"],
        }
    },
    "waiting_room": {
        "definition": {
            "name": "waiting_room",
            "fields": {
                "additional_routes": {"unordered": True, "fields": {"host": {}, "path": {"default": "/"}}},
                "cookie_attributes": {"fields": {"samesite": {"nocase": True}, "secure": {"nocase": True}}},
                "cookie_suffix": {"hidden": True},
                "custom_page_html": {},
                "default_template_language": {"nocase": True},
                "description": {},
                "disable_session_renewal": {},
                "enabled_origin_commands": {"unordered": True, "nocase": True},
                "host": {"nocase": True},
                "json_response_enabled": {},
                "name": {},
                "new_users_per_minute": {},
                "path": {},
                "queue_all": {},
                "queueing_method": {"nocase": True},
                "queueing_status_code": {},
                "session_duration": {},
                "suspended": {},
                "total_active_users": {},
                "turnstile_action": {"nocase": True},
                "turnstile_mode": {"nocase": True},
            },
            "create": ["POST", "/zones/{zone_id}/waiting_rooms"],
            "read": ["GET", "/zones/{zone_id}/waiting_rooms/{id}"],
            "update": ["PUT", "/zones/{zone_id}/waiting_rooms/{id}"],
            "delete": ["DELETE", "/zones/{zone_id}/waiting_rooms/{id}"],
            "list": "/zones/{zone_id}/waiting_rooms",
            "match": ["name"],
            "required": ["host", "name", "new_users_per_minute", "total_active_users"],
            "defaults": {
                "default_template_language": "en-US",
                "disable_session_renewal": False,
                "json_response_enabled": False,
                "path": "/",
                "queue_all": False,
                "queueing_method": "fifo",
                "queueing_status_code": 200,
                "session_duration": 5,
                "suspended": False,
                "turnstile_action": "log",
                "turnstile_mode": "invisible",
            },
        }
    },
    "waiting_room_event": {
        "definition": {
            "name": "waiting_room_event",
            "fields": {
                "custom_page_html": {},
                "description": {},
                "disable_session_renewal": {},
                "event_end_time": {},
                "event_start_time": {},
                "name": {},
                "new_users_per_minute": {},
                "prequeue_start_time": {},
                "queueing_method": {},
                "session_duration": {},
                "shuffle_at_event_start": {},
                "suspended": {},
                "total_active_users": {},
                "turnstile_action": {"nocase": True},
                "turnstile_mode": {"nocase": True},
            },
            "create": ["POST", "/zones/{zone_id}/waiting_rooms/{waiting_room_id}/events"],
            "read": ["GET", "/zones/{zone_id}/waiting_rooms/{waiting_room_id}/events/{id}"],
            "update": ["PUT", "/zones/{zone_id}/waiting_rooms/{waiting_room_id}/events/{id}"],
            "delete": ["DELETE", "/zones/{zone_id}/waiting_rooms/{waiting_room_id}/events/{id}"],
            "list": "/zones/{zone_id}/waiting_rooms/{waiting_room_id}/events",
            "match": ["name"],
            "required": ["event_end_time", "event_start_time", "name"],
            "defaults": {"shuffle_at_event_start": False, "suspended": False},
            "path_refs": {"waiting_room_id": "waiting_room"},
            "targets": {
                "waiting_room": {
                    "label": "waiting room",
                    "list": "/zones/{zone_id}/waiting_rooms",
                    "name": "name",
                    "id": "id",
                }
            },
        }
    },
    "waiting_room_rules": {
        "definition": {
            "name": "waiting_room_rules",
            "fields": {
                "rules": {
                    "fields": {
                        "action": {"nocase": True},
                        "description": {"kept": True},
                        "enabled": {"default": True},
                        "expression": {},
                    }
                }
            },
            "create": ["PUT", "/zones/{zone_id}/waiting_rooms/{waiting_room_id}/rules"],
            "read": ["GET", "/zones/{zone_id}/waiting_rooms/{waiting_room_id}/rules"],
            "update": ["PUT", "/zones/{zone_id}/waiting_rooms/{waiting_room_id}/rules"],
            "delete": ["PUT", "/zones/{zone_id}/waiting_rooms/{waiting_room_id}/rules", []],
            "required": ["rules"],
            "gone": {"rules": [[]]},
            "whole": "rules",
            "path_refs": {"waiting_room_id": "waiting_room"},
            "targets": {
                "waiting_room": {
                    "label": "waiting room",
                    "list": "/zones/{zone_id}/waiting_rooms",
                    "name": "name",
                    "id": "id",
                }
            },
        }
    },
    "waiting_room_settings": {
        "definition": {
            "name": "waiting_room_settings",
            "fields": {"search_engine_crawler_bypass": {}},
            "create": ["PUT", "/zones/{zone_id}/waiting_rooms/settings"],
            "read": ["GET", "/zones/{zone_id}/waiting_rooms/settings"],
            "update": ["PUT", "/zones/{zone_id}/waiting_rooms/settings"],
            "required": ["search_engine_crawler_bypass"],
            "defaults": {"search_engine_crawler_bypass": False},
        }
    },
    "web3_hostname": {
        "definition": {
            "name": "web3_hostname",
            "fields": {"description": {}, "dnslink": {}, "name": {"nocase": True}, "target": {"nocase": True}},
            "create": ["POST", "/zones/{zone_id}/web3/hostnames"],
            "read": ["GET", "/zones/{zone_id}/web3/hostnames/{id}"],
            "update": ["PATCH", "/zones/{zone_id}/web3/hostnames/{id}"],
            "delete": ["DELETE", "/zones/{zone_id}/web3/hostnames/{id}"],
            "list": "/zones/{zone_id}/web3/hostnames",
            "match": ["name"],
            "required": ["name", "target"],
            "immutable": ["name", "target"],
        }
    },
    "web_analytics_rule": {
        "definition": {
            "name": "web_analytics_rule",
            "fields": {"host": {}, "inclusive": {}, "is_paused": {}, "paths": {"unordered": True}},
            "create": ["POST", "/accounts/{account_id}/rum/v2/{ruleset_id}/rule"],
            "update": ["PUT", "/accounts/{account_id}/rum/v2/{ruleset_id}/rule/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/rum/v2/{ruleset_id}/rule/{id}"],
            "list": "/accounts/{account_id}/rum/v2/{ruleset_id}/rules",
            "match": ["host", "paths"],
            "required": ["host", "paths"],
        },
        "handler": delivery.AnalyticsRule,
        "every": {
            "ruleset_id": {"label": "site", "list": "/accounts/{account_id}/rum/site_info/list", "id": "ruleset.id"}
        },
    },
    "web_analytics_site": {
        "definition": {
            "name": "web_analytics_site",
            "fields": {
                "auto_install": {},
                "enabled": {"hidden": True},
                "host": {"hidden": True, "nocase": True},
                "lite": {"hidden": True},
                "zone_tag": {"hidden": True},
            },
            "create": ["POST", "/accounts/{account_id}/rum/site_info"],
            "read": ["GET", "/accounts/{account_id}/rum/site_info/{id}"],
            "update": ["PUT", "/accounts/{account_id}/rum/site_info/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/rum/site_info/{id}"],
            "list": "/accounts/{account_id}/rum/site_info/list",
            "id": "site_tag",
            "match": ["host"],
        },
        "handler": delivery.AnalyticsSite,
    },
    "worker": {
        "definition": {
            "name": "worker",
            "fields": {
                "logpush": {},
                "name": {},
                "observability": {
                    "fields": {
                        "agents": {"fields": {"enabled": {}, "head_sampling_rate": {}, "persist": {}}},
                        "enabled": {},
                        "head_sampling_rate": {},
                        "issues": {"fields": {"enabled": {}}},
                        "logs": {
                            "fields": {
                                "destinations": {},
                                "enabled": {},
                                "head_sampling_rate": {},
                                "invocation_logs": {},
                                "persist": {},
                            }
                        },
                        "redact_query_string": {},
                        "traces": {
                            "fields": {
                                "destinations": {},
                                "enabled": {},
                                "head_sampling_rate": {},
                                "persist": {},
                                "propagation_policy": {"hidden": True, "nocase": True},
                            }
                        },
                    }
                },
                "previews_base_config": {
                    "hidden": True,
                    "fields": {
                        "cache_options": {"fields": {"cross_version_cache": {}, "enabled": {}}},
                        "env": {"map": True, "fields": {"type": {}}},
                        "limits": {"fields": {"cpu_ms": {}, "subrequests": {}}},
                        "logpush": {},
                        "observability": {
                            "fields": {
                                "agents": {"fields": {"enabled": {}, "head_sampling_rate": {}, "persist": {}}},
                                "enabled": {},
                                "head_sampling_rate": {},
                                "issues": {"fields": {"enabled": {}}},
                                "logs": {
                                    "fields": {
                                        "destinations": {},
                                        "enabled": {},
                                        "head_sampling_rate": {},
                                        "invocation_logs": {},
                                        "persist": {},
                                    }
                                },
                                "redact_query_string": {},
                                "traces": {
                                    "fields": {
                                        "destinations": {},
                                        "enabled": {},
                                        "head_sampling_rate": {},
                                        "persist": {},
                                        "propagation_policy": {"nocase": True},
                                    }
                                },
                            }
                        },
                        "placement": {
                            "fields": {
                                "host": {},
                                "hostname": {},
                                "mode": {"nocase": True},
                                "region": {},
                                "target": {"fields": {"host": {}, "hostname": {}, "region": {}}},
                            }
                        },
                        "tail_consumers": {"unordered": True, "fields": {"name": {}}},
                    },
                },
                "subdomain": {"fields": {"enabled": {}, "previews_enabled": {}}},
                "tags": {"unordered": True},
                "tail_consumers": {"unordered": True, "fields": {"name": {}}},
            },
            "create": ["POST", "/accounts/{account_id}/workers/workers"],
            "read": ["GET", "/accounts/{account_id}/workers/workers/{id}"],
            "update": ["PUT", "/accounts/{account_id}/workers/workers/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/workers/workers/{id}"],
            "list": "/accounts/{account_id}/workers/workers",
            "match": ["name"],
            "required": ["name"],
            "defaults": {"logpush": False},
        }
    },
    "worker_version": {
        "definition": {
            "name": "worker_version",
            "fields": {
                "bindings": {
                    "unordered": True,
                    "fields": {
                        "algorithm": {},
                        "allowed_destination_addresses": {},
                        "allowed_sender_addresses": {},
                        "app_id": {},
                        "bucket_name": {},
                        "certificate_id": {"ref": "mtls_certificate"},
                        "class_name": {"kept": True},
                        "database_id": {"ref": "d1_database", "kept": True},
                        "dataset": {},
                        "destination_address": {},
                        "dispatch_namespace": {},
                        "entrypoint": {},
                        "environment": {"kept": True},
                        "format": {"nocase": True},
                        "id": {},
                        "identity": {"nocase": True},
                        "index_name": {},
                        "instance_name": {},
                        "json": {},
                        "jurisdiction": {"nocase": True},
                        "key_base64": {"secret": True},
                        "key_jwk": {"secret": True},
                        "name": {},
                        "namespace": {},
                        "namespace_id": {"ref": "kv_namespace", "kept": True},
                        "network_id": {},
                        "old_name": {},
                        "outbound": {
                            "fields": {
                                "params": {"fields": {"name": {}}},
                                "worker": {"fields": {"entrypoint": {}, "environment": {}, "service": {}}},
                            }
                        },
                        "part": {},
                        "pipeline": {},
                        "queue_name": {},
                        "script_name": {"kept": True},
                        "secret_name": {},
                        "service": {},
                        "service_id": {"ref": "vpc_service"},
                        "simple": {"fields": {"limit": {}, "mitigation_timeout": {}, "period": {}}},
                        "store_id": {"ref": "secrets_store"},
                        "stream": {},
                        "text": {"hidden": True},
                        "tunnel_id": {"ref": "tunnel"},
                        "type": {"nocase": True},
                        "usages": {"unordered": True},
                        "version_id": {},
                        "workflow_name": {},
                    },
                },
                "cache_options": {"fields": {"cross_version_cache": {}, "enabled": {}}},
                "compatibility_date": {},
                "compatibility_flags": {"unordered": True},
                "limits": {"fields": {"cpu_ms": {}, "subrequests": {}}},
                "main_module": {},
                "migrations": {
                    "fields": {
                        "deleted_classes": {},
                        "new_classes": {},
                        "new_sqlite_classes": {},
                        "new_tag": {},
                        "old_tag": {},
                        "renamed_classes": {"fields": {"from": {}, "to": {}}},
                        "steps": {
                            "fields": {
                                "deleted_classes": {},
                                "new_classes": {},
                                "new_sqlite_classes": {},
                                "renamed_classes": {"fields": {"from": {}, "to": {}}},
                                "transferred_classes": {"fields": {"from": {}, "from_script": {}, "to": {}}},
                            }
                        },
                        "transferred_classes": {"fields": {"from": {}, "from_script": {}, "to": {}}},
                    }
                },
                "modules": {"unordered": True, "fields": {"content_type": {}, "name": {}}},
                "placement": {
                    "fields": {
                        "host": {},
                        "hostname": {},
                        "mode": {"nocase": True},
                        "region": {},
                        "target": {"fields": {"host": {}, "hostname": {}, "region": {}}},
                    }
                },
                "usage_model": {"nocase": True},
            },
            "create": ["POST", "/accounts/{account_id}/workers/workers/{worker_id}/versions"],
            "read": ["GET", "/accounts/{account_id}/workers/workers/{worker_id}/versions/{id}"],
            "list": "/accounts/{account_id}/workers/workers/{worker_id}/versions",
            "required": ["modules"],
            "immutable": [
                "bindings",
                "cache_options",
                "compatibility_date",
                "compatibility_flags",
                "limits",
                "main_module",
                "migrations",
                "placement",
                "usage_model",
            ],
            "defaults": {"usage_model": "standard"},
            "path_refs": {"worker_id": "worker"},
            "targets": {
                "d1_database": {
                    "label": "D1 database",
                    "list": "/accounts/{account_id}/d1/database",
                    "name": "name",
                    "id": "uuid",
                },
                "kv_namespace": {
                    "label": "KV namespace",
                    "list": "/accounts/{account_id}/storage/kv/namespaces",
                    "name": "title",
                    "id": "id",
                },
                "mtls_certificate": {
                    "label": "mTLS certificate",
                    "list": "/accounts/{account_id}/mtls_certificates",
                    "name": "name",
                    "id": "id",
                },
                "secrets_store": {
                    "label": "secrets store",
                    "list": "/accounts/{account_id}/secrets_store/stores",
                    "name": "name",
                    "id": "id",
                },
                "tunnel": {
                    "label": "tunnel",
                    "list": "/accounts/{account_id}/tunnels",
                    "name": "name",
                    "id": "id",
                    "list_query": {"is_deleted": False},
                    "dead": {"deleted_at": ["*"]},
                },
                "vpc_service": {
                    "label": "Workers VPC service",
                    "list": "/accounts/{account_id}/connectivity/directory/services",
                    "name": "name",
                    "id": "service_id",
                },
                "worker": {
                    "label": "Worker",
                    "list": "/accounts/{account_id}/workers/workers",
                    "name": "name",
                    "id": "id",
                },
            },
        },
        "handler": workers.WorkerVersion,
    },
    "workers_cron_trigger": {
        "definition": {
            "name": "workers_cron_trigger",
            "fields": {"schedules": {"unordered": True, "fields": {"cron": {}}}},
            "create": ["PUT", "/accounts/{account_id}/workers/scripts/{script_name}/schedules"],
            "read": ["GET", "/accounts/{account_id}/workers/scripts/{script_name}/schedules"],
            "update": ["PUT", "/accounts/{account_id}/workers/scripts/{script_name}/schedules"],
            "delete": ["PUT", "/accounts/{account_id}/workers/scripts/{script_name}/schedules", []],
            "required": ["schedules"],
            "gone": {"schedules": [[]]},
            "whole": "schedules",
        },
        "every": {"script_name": {"label": "Worker", "list": "/accounts/{account_id}/workers/scripts", "id": "id"}},
    },
    "workers_custom_domain": {
        "definition": {
            "name": "workers_custom_domain",
            "fields": {
                "enabled": {},
                "hostname": {"nocase": True},
                "previews_enabled": {},
                "service": {},
                "zone_id": {"hidden": True},
                "zone_name": {"hidden": True},
            },
            "create": ["PUT", "/accounts/{account_id}/workers/domains"],
            "read": ["GET", "/accounts/{account_id}/workers/domains/{id}"],
            "update": ["PUT", "/accounts/{account_id}/workers/domains"],
            "delete": ["DELETE", "/accounts/{account_id}/workers/domains/{id}"],
            "list": "/accounts/{account_id}/workers/domains",
            "match": ["hostname"],
            "query": {"hostname": "hostname"},
            "required": ["hostname", "service"],
            "immutable": ["hostname"],
            "defaults": {"enabled": True, "previews_enabled": False},
        }
    },
    "workers_deployment": {
        "definition": {
            "name": "workers_deployment",
            "fields": {
                "code_update_strategy": {"hidden": True, "fields": {"max_delay": {}, "mode": {"nocase": True}}},
                "strategy": {"nocase": True},
                "versions": {"unordered": True, "fields": {"percentage": {}, "version_id": {}}},
            },
            "create": ["POST", "/accounts/{account_id}/workers/scripts/{script_name}/deployments"],
            "read": ["GET", "/accounts/{account_id}/workers/scripts/{script_name}/deployments/{id}"],
            "list": "/accounts/{account_id}/workers/scripts/{script_name}/deployments",
            "required": ["strategy", "versions"],
            "immutable": ["code_update_strategy", "strategy", "versions"],
            "path_query": {"force": "force"},
        },
        "handler": workers.WorkerDeployment,
        "every": {"script_name": {"label": "Worker", "list": "/accounts/{account_id}/workers/scripts", "id": "id"}},
    },
    "workers_for_platforms_dispatch_namespace": {
        "definition": {
            "name": "workers_for_platforms_dispatch_namespace",
            "fields": {"trusted_workers": {}, "name": {"hidden": True}},
            "create": ["POST", "/accounts/{account_id}/workers/dispatch/namespaces"],
            "read": ["GET", "/accounts/{account_id}/workers/dispatch/namespaces/{name}"],
            "update": ["PATCH", "/accounts/{account_id}/workers/dispatch/namespaces/{name}"],
            "delete": ["DELETE", "/accounts/{account_id}/workers/dispatch/namespaces/{name}"],
            "list": "/accounts/{account_id}/workers/dispatch/namespaces",
            "id": "namespace_id",
            "required": ["name"],
        },
        "handler": workers.DispatchNamespace,
    },
    "workers_kv": {
        "definition": {
            "name": "workers_kv",
            "fields": {"metadata": {"map": True}, "value": {}},
            "create": ["PUT", "/accounts/{account_id}/storage/kv/namespaces/{namespace_id}/values/{key_name}"],
            "read": ["GET", "/accounts/{account_id}/storage/kv/namespaces/{namespace_id}/values/{key_name}"],
            "update": ["PUT", "/accounts/{account_id}/storage/kv/namespaces/{namespace_id}/values/{key_name}"],
            "delete": ["DELETE", "/accounts/{account_id}/storage/kv/namespaces/{namespace_id}/values/{key_name}"],
            "required": ["value"],
            "path_query": {"expiration": "expiration", "expiration_ttl": "expiration_ttl"},
            "path_refs": {"namespace_id": "kv_namespace"},
            "targets": {
                "kv_namespace": {
                    "label": "KV namespace",
                    "list": "/accounts/{account_id}/storage/kv/namespaces",
                    "name": "title",
                    "id": "id",
                }
            },
        },
        "handler": storage.KvValue,
        "every": {
            "key_name": {
                "label": "key",
                "list": "/accounts/{account_id}/storage/kv/namespaces/{namespace_id}/keys",
                "id": "name",
            }
        },
    },
    "workers_kv_namespace": {
        "definition": {
            "name": "workers_kv_namespace",
            "fields": {"jurisdiction": {"nocase": True}, "mode": {"nocase": True}, "title": {}},
            "create": ["POST", "/accounts/{account_id}/storage/kv/namespaces"],
            "read": ["GET", "/accounts/{account_id}/storage/kv/namespaces/{id}"],
            "update": ["PUT", "/accounts/{account_id}/storage/kv/namespaces/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/storage/kv/namespaces/{id}"],
            "list": "/accounts/{account_id}/storage/kv/namespaces",
            "match": ["title"],
            "required": ["title"],
            "immutable": ["jurisdiction", "mode"],
        }
    },
    "workers_route": {
        "definition": {
            "name": "workers_route",
            "fields": {"pattern": {}, "script": {}},
            "create": ["POST", "/zones/{zone_id}/workers/routes"],
            "read": ["GET", "/zones/{zone_id}/workers/routes/{id}"],
            "update": ["PUT", "/zones/{zone_id}/workers/routes/{id}"],
            "delete": ["DELETE", "/zones/{zone_id}/workers/routes/{id}"],
            "list": "/zones/{zone_id}/workers/routes",
            "match": ["pattern"],
            "required": ["pattern"],
        }
    },
    "workers_script": {
        "definition": {
            "name": "workers_script",
            "fields": {
                "assets": {
                    "fields": {
                        "config": {
                            "fields": {
                                "base_path": {},
                                "headers": {},
                                "html_handling": {"nocase": True},
                                "not_found_handling": {"nocase": True},
                                "redirects": {},
                                "run_worker_first": {},
                                "serve_directly": {},
                            }
                        },
                        "directory": {},
                    }
                },
                "bindings": {
                    "unordered": True,
                    "fields": {
                        "algorithm": {},
                        "allowed_destination_addresses": {},
                        "allowed_sender_addresses": {},
                        "app_id": {},
                        "bucket_name": {},
                        "certificate_id": {"ref": "mtls_certificate"},
                        "class_name": {"kept": True},
                        "database_id": {"ref": "d1_database"},
                        "dataset": {},
                        "destination_address": {},
                        "dispatch_namespace": {},
                        "entrypoint": {},
                        "environment": {},
                        "format": {"nocase": True},
                        "id": {},
                        "index_name": {},
                        "instance_name": {},
                        "json": {},
                        "jurisdiction": {"nocase": True},
                        "key_base64": {"secret": True},
                        "key_jwk": {"secret": True},
                        "name": {},
                        "namespace": {},
                        "namespace_id": {"ref": "kv_namespace", "kept": True},
                        "network_id": {},
                        "old_name": {},
                        "outbound": {
                            "fields": {
                                "params": {"fields": {"name": {}}},
                                "worker": {"fields": {"entrypoint": {}, "environment": {}, "service": {}}},
                            }
                        },
                        "part": {},
                        "pipeline": {},
                        "queue_name": {},
                        "retry": {"fields": {"max_attempts": {}, "timeout_ms": {}}},
                        "script_name": {},
                        "secret_name": {},
                        "service": {},
                        "service_id": {"ref": "vpc_service"},
                        "simple": {"fields": {"limit": {}, "mitigation_timeout": {}, "period": {}}},
                        "store_id": {"ref": "secrets_store"},
                        "stream": {},
                        "text": {"hidden": True},
                        "tunnel_id": {"ref": "tunnel"},
                        "type": {"nocase": True},
                        "usages": {"unordered": True, "nocase": True},
                        "version_id": {},
                        "workflow_name": {},
                    },
                },
                "cache_options": {"hidden": True, "fields": {"cross_version_cache": {}, "enabled": {}}},
                "code_update_strategy": {"hidden": True, "fields": {"max_delay": {}, "mode": {"nocase": True}}},
                "compatibility_date": {},
                "compatibility_flags": {"unordered": True},
                "limits": {"hidden": True, "fields": {"cpu_ms": {}, "subrequests": {}}},
                "logpush": {},
                "main_module": {},
                "migrations": {
                    "fields": {
                        "deleted_classes": {},
                        "new_classes": {},
                        "new_sqlite_classes": {},
                        "new_tag": {},
                        "old_tag": {},
                        "renamed_classes": {"fields": {"from": {}, "to": {}}},
                        "steps": {
                            "fields": {
                                "deleted_classes": {},
                                "new_classes": {},
                                "new_sqlite_classes": {},
                                "renamed_classes": {"fields": {"from": {}, "to": {}}},
                                "transferred_classes": {"fields": {"from": {}, "from_script": {}, "to": {}}},
                            }
                        },
                        "transferred_classes": {"fields": {"from": {}, "from_script": {}, "to": {}}},
                    }
                },
                "observability": {
                    "fields": {
                        "agents": {"fields": {"enabled": {}, "head_sampling_rate": {}, "persist": {}}},
                        "enabled": {},
                        "head_sampling_rate": {},
                        "issues": {"fields": {"enabled": {}}},
                        "logs": {
                            "fields": {
                                "destinations": {},
                                "enabled": {},
                                "head_sampling_rate": {},
                                "invocation_logs": {},
                                "persist": {},
                            }
                        },
                        "redact_query_string": {},
                        "traces": {
                            "fields": {
                                "destinations": {},
                                "enabled": {},
                                "head_sampling_rate": {},
                                "persist": {},
                                "propagation_policy": {},
                            }
                        },
                    }
                },
                "placement": {
                    "fields": {
                        "host": {},
                        "hostname": {},
                        "mode": {"nocase": True},
                        "region": {},
                        "target": {"fields": {"host": {}, "hostname": {}, "region": {}}},
                    }
                },
                "tail_consumers": {"unordered": True, "fields": {"environment": {}, "namespace": {}, "service": {}}},
                "usage_model": {"nocase": True},
                "files": {"unordered": True, "fields": {"name": {}, "content": {}}},
            },
            "create": ["PUT", "/accounts/{account_id}/workers/scripts/{script_name}"],
            "read": ["GET", "/accounts/{account_id}/workers/scripts/{script_name}/content/v2"],
            "update": ["PUT", "/accounts/{account_id}/workers/scripts/{script_name}"],
            "delete": ["DELETE", "/accounts/{account_id}/workers/scripts/{script_name}"],
            "id": "script_name",
            "required": ["files"],
            "defaults": {"logpush": False, "usage_model": "standard"},
            "targets": {
                "d1_database": {
                    "label": "D1 database",
                    "list": "/accounts/{account_id}/d1/database",
                    "name": "name",
                    "id": "uuid",
                },
                "kv_namespace": {
                    "label": "KV namespace",
                    "list": "/accounts/{account_id}/storage/kv/namespaces",
                    "name": "title",
                    "id": "id",
                },
                "mtls_certificate": {
                    "label": "mTLS certificate",
                    "list": "/accounts/{account_id}/mtls_certificates",
                    "name": "name",
                    "id": "id",
                },
                "secrets_store": {
                    "label": "secrets store",
                    "list": "/accounts/{account_id}/secrets_store/stores",
                    "name": "name",
                    "id": "id",
                },
                "tunnel": {
                    "label": "tunnel",
                    "list": "/accounts/{account_id}/tunnels",
                    "name": "name",
                    "id": "id",
                    "list_query": {"is_deleted": False},
                    "dead": {"deleted_at": ["*"]},
                },
                "vpc_service": {
                    "label": "Workers VPC service",
                    "list": "/accounts/{account_id}/connectivity/directory/services",
                    "name": "name",
                    "id": "service_id",
                },
            },
        },
        "handler": workers.WorkerScript,
        "every": {"script_name": {"label": "Worker", "list": "/accounts/{account_id}/workers/scripts", "id": "id"}},
    },
    "workers_script_subdomain": {
        "definition": {
            "name": "workers_script_subdomain",
            "fields": {"enabled": {}, "previews_enabled": {}},
            "create": ["POST", "/accounts/{account_id}/workers/scripts/{script_name}/subdomain"],
            "read": ["GET", "/accounts/{account_id}/workers/scripts/{script_name}/subdomain"],
            "update": ["POST", "/accounts/{account_id}/workers/scripts/{script_name}/subdomain"],
            "delete": ["DELETE", "/accounts/{account_id}/workers/scripts/{script_name}/subdomain"],
            "required": ["enabled"],
            "gone": {"enabled": [False]},
        },
        "every": {"script_name": {"label": "Worker", "list": "/accounts/{account_id}/workers/scripts", "id": "id"}},
    },
    "workflow": {
        "definition": {
            "name": "workflow",
            "fields": {
                "class_name": {},
                "concurrency": {"hidden": True, "fields": {"limit": {}}},
                "default_retention": {"hidden": True, "fields": {"error_retention": {}, "success_retention": {}}},
                "jurisdiction": {"hidden": True, "nocase": True},
                "limits": {"hidden": True, "fields": {"steps": {}}},
                "schedules": {"unordered": True, "fields": {"cron": {}}},
                "script_name": {},
            },
            "create": ["PUT", "/accounts/{account_id}/workflows/{workflow_name}"],
            "read": ["GET", "/accounts/{account_id}/workflows/{workflow_name}"],
            "update": ["PUT", "/accounts/{account_id}/workflows/{workflow_name}"],
            "delete": ["DELETE", "/accounts/{account_id}/workflows/{workflow_name}"],
            "required": ["class_name", "script_name"],
        },
        "every": {"workflow_name": {"label": "workflow", "list": "/accounts/{account_id}/workflows", "id": "name"}},
    },
    "zero_trust_access_ai_controls_mcp_portal": {
        "definition": {
            "name": "zero_trust_access_ai_controls_mcp_portal",
            "fields": {
                "allow_code_mode": {},
                "code_mode": {"nocase": True},
                "description": {},
                "hostname": {"nocase": True},
                "id": {},
                "name": {},
                "secure_web_gateway": {},
                "servers": {
                    "unordered": True,
                    "fields": {
                        "default_disabled": {"default": False},
                        "on_behalf": {"default": True},
                        "server_id": {},
                        "updated_prompts": {
                            "unordered": True,
                            "fields": {
                                "alias": {"hidden": True},
                                "description": {"hidden": True},
                                "enabled": {},
                                "name": {},
                            },
                        },
                        "updated_tools": {
                            "unordered": True,
                            "fields": {
                                "alias": {"hidden": True},
                                "description": {"hidden": True},
                                "enabled": {},
                                "name": {},
                            },
                        },
                    },
                },
            },
            "create": ["POST", "/accounts/{account_id}/access/ai-controls/mcp/portals"],
            "read": ["GET", "/accounts/{account_id}/access/ai-controls/mcp/portals/{id}"],
            "update": ["PUT", "/accounts/{account_id}/access/ai-controls/mcp/portals/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/access/ai-controls/mcp/portals/{id}"],
            "list": "/accounts/{account_id}/access/ai-controls/mcp/portals",
            "required": ["hostname", "name"],
            "defaults": {"secure_web_gateway": False},
        },
        "handler": access.McpPortal,
    },
    "zero_trust_access_ai_controls_mcp_server": {
        "definition": {
            "name": "zero_trust_access_ai_controls_mcp_server",
            "fields": {
                "auth_credentials": {"secret": True},
                "auth_type": {"nocase": True},
                "client_secret": {"secret": True},
                "description": {},
                "hostname": {},
                "id": {},
                "is_shared_oauth_callback_enabled": {},
                "name": {},
                "secure_web_gateway": {},
                "updated_prompts": {
                    "unordered": True,
                    "fields": {"alias": {}, "description": {}, "enabled": {}, "name": {}},
                },
                "updated_tools": {
                    "unordered": True,
                    "fields": {"alias": {}, "description": {}, "enabled": {}, "name": {}},
                },
            },
            "create": ["POST", "/accounts/{account_id}/access/ai-controls/mcp/servers"],
            "read": ["GET", "/accounts/{account_id}/access/ai-controls/mcp/servers/{id}"],
            "update": ["PUT", "/accounts/{account_id}/access/ai-controls/mcp/servers/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/access/ai-controls/mcp/servers/{id}"],
            "list": "/accounts/{account_id}/access/ai-controls/mcp/servers",
            "required": ["auth_type", "hostname", "name"],
            "immutable": ["auth_type", "hostname"],
            "defaults": {"is_shared_oauth_callback_enabled": False, "secure_web_gateway": False},
        }
    },
    "zero_trust_access_application": {
        "definition": {
            "name": "zero_trust_access_application",
            "fields": {
                "allow_authenticate_via_warp": {},
                "allow_iframe": {},
                "allowed_idps": {"unordered": True, "ref": "identity_provider"},
                "app_launcher_logo_url": {},
                "app_launcher_visible": {},
                "auto_redirect_to_identity": {},
                "bg_color": {},
                "cors_headers": {
                    "fields": {
                        "allow_all_headers": {},
                        "allow_all_methods": {},
                        "allow_all_origins": {},
                        "allow_credentials": {},
                        "allowed_headers": {"unordered": True},
                        "allowed_methods": {"unordered": True, "nocase": True},
                        "allowed_origins": {"unordered": True},
                        "max_age": {},
                    }
                },
                "custom_deny_message": {},
                "custom_deny_url": {},
                "custom_non_identity_deny_url": {},
                "custom_pages": {"unordered": True, "ref": "access_custom_page"},
                "destinations": {
                    "unordered": True,
                    "fields": {
                        "cidr": {},
                        "hostname": {},
                        "l4_protocol": {"nocase": True},
                        "mcp_server_id": {},
                        "overrides": {"fields": {"behavior": {"nocase": True}, "path_pattern": {}}},
                        "port_range": {},
                        "type": {"nocase": True, "default": "public"},
                        "uri": {},
                        "vnet_id": {"ref": "virtual_network"},
                        "worker_id": {},
                    },
                },
                "domain": {},
                "enable_binding_cookie": {},
                "footer_links": {"fields": {"name": {}, "url": {}}},
                "header_bg_color": {},
                "http_only_cookie_attribute": {},
                "landing_page_design": {
                    "fields": {"button_color": {}, "button_text_color": {}, "image_url": {}, "message": {}, "title": {}}
                },
                "logo_url": {},
                "mfa_config": {
                    "fields": {
                        "allowed_authenticators": {"unordered": True, "nocase": True},
                        "mfa_disabled": {},
                        "session_duration": {"duration": True},
                    }
                },
                "name": {},
                "oauth_configuration": {
                    "fields": {
                        "dynamic_client_registration": {
                            "fields": {
                                "allow_any_on_localhost": {},
                                "allow_any_on_loopback": {},
                                "allowed_uris": {},
                                "enabled": {},
                            }
                        },
                        "enabled": {},
                        "grant": {
                            "fields": {
                                "access_token_lifetime": {"duration": True},
                                "session_duration": {"duration": True},
                            }
                        },
                    }
                },
                "options_preflight_bypass": {},
                "path_cookie_attribute": {},
                "policies": {
                    "unordered": True,
                    "fields": {
                        "connection_rules": {
                            "fields": {
                                "rdp": {
                                    "fields": {
                                        "allowed_clipboard_local_to_remote_formats": {"nocase": True},
                                        "allowed_clipboard_remote_to_local_formats": {"nocase": True},
                                    }
                                },
                                "ssh": {"fields": {"allow_email_alias": {}, "usernames": {}}},
                            }
                        },
                        "decision": {"nocase": True},
                        "exclude": {
                            "unordered": True,
                            "fields": {
                                "any_valid_service_token": {},
                                "auth_context": {
                                    "fields": {
                                        "ac_id": {},
                                        "id": {},
                                        "identity_provider_id": {"ref": "identity_provider"},
                                    }
                                },
                                "auth_method": {"fields": {"auth_method": {}}},
                                "azure_ad": {
                                    "wire": "azureAD",
                                    "fields": {"id": {}, "identity_provider_id": {"ref": "identity_provider"}},
                                },
                                "certificate": {},
                                "common_name": {"fields": {"common_name": {}}},
                                "device_posture": {"fields": {"integration_uid": {"ref": "posture_rule"}}},
                                "email": {"fields": {"email": {}}},
                                "email_domain": {"fields": {"domain": {}}},
                                "email_list": {"fields": {"id": {"ref": "gateway_list"}}},
                                "everyone": {},
                                "external_evaluation": {"fields": {"evaluate_url": {}, "keys_url": {}}},
                                "geo": {"fields": {"country_code": {}}},
                                "github_organization": {
                                    "wire": "github-organization",
                                    "fields": {
                                        "identity_provider_id": {"ref": "identity_provider"},
                                        "name": {},
                                        "team": {},
                                    },
                                },
                                "group": {"fields": {"id": {"ref": "access_group"}}},
                                "gsuite": {
                                    "fields": {"email": {}, "identity_provider_id": {"ref": "identity_provider"}}
                                },
                                "ip": {"fields": {"ip": {}}},
                                "ip_list": {"fields": {"id": {"ref": "gateway_list"}}},
                                "linked_app_token": {"fields": {"app_uid": {"ref": "access_application"}}},
                                "login_method": {"fields": {"id": {"ref": "identity_provider"}}},
                                "oidc": {
                                    "fields": {
                                        "claim_name": {},
                                        "claim_value": {},
                                        "identity_provider_id": {"ref": "identity_provider"},
                                    }
                                },
                                "okta": {"fields": {"identity_provider_id": {"ref": "identity_provider"}, "name": {}}},
                                "saml": {
                                    "fields": {
                                        "attribute_name": {},
                                        "attribute_value": {},
                                        "identity_provider_id": {"ref": "identity_provider"},
                                    }
                                },
                                "service_token": {"fields": {"token_id": {"ref": "service_token"}}},
                            },
                        },
                        "id": {"ref": "access_policy"},
                        "include": {
                            "unordered": True,
                            "fields": {
                                "any_valid_service_token": {},
                                "auth_context": {
                                    "fields": {
                                        "ac_id": {},
                                        "id": {},
                                        "identity_provider_id": {"ref": "identity_provider"},
                                    }
                                },
                                "auth_method": {"fields": {"auth_method": {}}},
                                "azure_ad": {
                                    "wire": "azureAD",
                                    "fields": {"id": {}, "identity_provider_id": {"ref": "identity_provider"}},
                                },
                                "certificate": {},
                                "common_name": {"fields": {"common_name": {}}},
                                "device_posture": {"fields": {"integration_uid": {"ref": "posture_rule"}}},
                                "email": {"fields": {"email": {}}},
                                "email_domain": {"fields": {"domain": {}}},
                                "email_list": {"fields": {"id": {"ref": "gateway_list"}}},
                                "everyone": {},
                                "external_evaluation": {"fields": {"evaluate_url": {}, "keys_url": {}}},
                                "geo": {"fields": {"country_code": {}}},
                                "github_organization": {
                                    "wire": "github-organization",
                                    "fields": {
                                        "identity_provider_id": {"ref": "identity_provider"},
                                        "name": {},
                                        "team": {},
                                    },
                                },
                                "group": {"fields": {"id": {"ref": "access_group"}}},
                                "gsuite": {
                                    "fields": {"email": {}, "identity_provider_id": {"ref": "identity_provider"}}
                                },
                                "ip": {"fields": {"ip": {}}},
                                "ip_list": {"fields": {"id": {"ref": "gateway_list"}}},
                                "linked_app_token": {"fields": {"app_uid": {"ref": "access_application"}}},
                                "login_method": {"fields": {"id": {"ref": "identity_provider"}}},
                                "oidc": {
                                    "fields": {
                                        "claim_name": {},
                                        "claim_value": {},
                                        "identity_provider_id": {"ref": "identity_provider"},
                                    }
                                },
                                "okta": {"fields": {"identity_provider_id": {"ref": "identity_provider"}, "name": {}}},
                                "saml": {
                                    "fields": {
                                        "attribute_name": {},
                                        "attribute_value": {},
                                        "identity_provider_id": {"ref": "identity_provider"},
                                    }
                                },
                                "service_token": {"fields": {"token_id": {"ref": "service_token"}}},
                            },
                        },
                        "mfa_config": {
                            "fields": {
                                "allowed_authenticators": {"unordered": True, "nocase": True},
                                "mfa_disabled": {},
                                "session_duration": {"duration": True},
                            }
                        },
                        "name": {},
                        "precedence": {"kept": True},
                        "require": {
                            "unordered": True,
                            "fields": {
                                "any_valid_service_token": {},
                                "auth_context": {
                                    "fields": {
                                        "ac_id": {},
                                        "id": {},
                                        "identity_provider_id": {"ref": "identity_provider"},
                                    }
                                },
                                "auth_method": {"fields": {"auth_method": {}}},
                                "azure_ad": {
                                    "wire": "azureAD",
                                    "fields": {"id": {}, "identity_provider_id": {"ref": "identity_provider"}},
                                },
                                "certificate": {},
                                "common_name": {"fields": {"common_name": {}}},
                                "device_posture": {"fields": {"integration_uid": {"ref": "posture_rule"}}},
                                "email": {"fields": {"email": {}}},
                                "email_domain": {"fields": {"domain": {}}},
                                "email_list": {"fields": {"id": {"ref": "gateway_list"}}},
                                "everyone": {},
                                "external_evaluation": {"fields": {"evaluate_url": {}, "keys_url": {}}},
                                "geo": {"fields": {"country_code": {}}},
                                "github_organization": {
                                    "wire": "github-organization",
                                    "fields": {
                                        "identity_provider_id": {"ref": "identity_provider"},
                                        "name": {},
                                        "team": {},
                                    },
                                },
                                "group": {"fields": {"id": {"ref": "access_group"}}},
                                "gsuite": {
                                    "fields": {"email": {}, "identity_provider_id": {"ref": "identity_provider"}}
                                },
                                "ip": {"fields": {"ip": {}}},
                                "ip_list": {"fields": {"id": {"ref": "gateway_list"}}},
                                "linked_app_token": {"fields": {"app_uid": {"ref": "access_application"}}},
                                "login_method": {"fields": {"id": {"ref": "identity_provider"}}},
                                "oidc": {
                                    "fields": {
                                        "claim_name": {},
                                        "claim_value": {},
                                        "identity_provider_id": {"ref": "identity_provider"},
                                    }
                                },
                                "okta": {"fields": {"identity_provider_id": {"ref": "identity_provider"}, "name": {}}},
                                "saml": {
                                    "fields": {
                                        "attribute_name": {},
                                        "attribute_value": {},
                                        "identity_provider_id": {"ref": "identity_provider"},
                                    }
                                },
                                "service_token": {"fields": {"token_id": {"ref": "service_token"}}},
                            },
                        },
                        "session_duration": {"duration": True},
                    },
                },
                "read_service_tokens_from_header": {},
                "saas_app": {
                    "fields": {
                        "access_token_lifetime": {"duration": True},
                        "allow_pkce_without_client_secret": {},
                        "app_launcher_url": {},
                        "auth_type": {"nocase": True},
                        "consumer_service_url": {},
                        "custom_attributes": {
                            "fields": {
                                "friendly_name": {},
                                "name": {},
                                "name_format": {"nocase": True},
                                "required": {},
                                "source": {
                                    "fields": {
                                        "name": {},
                                        "name_by_idp": {
                                            "fields": {"idp_id": {"ref": "identity_provider"}, "source_name": {}}
                                        },
                                    }
                                },
                            }
                        },
                        "custom_claims": {
                            "fields": {
                                "name": {},
                                "required": {},
                                "scope": {"nocase": True},
                                "source": {"fields": {"name": {}, "name_by_idp": {"map": True}}},
                            }
                        },
                        "default_relay_state": {},
                        "grant_types": {"unordered": True, "nocase": True},
                        "group_filter_regex": {},
                        "hybrid_and_implicit_options": {
                            "fields": {
                                "return_access_token_from_authorization_endpoint": {},
                                "return_id_token_from_authorization_endpoint": {},
                            }
                        },
                        "idp_entity_id": {},
                        "name_id_format": {"nocase": True},
                        "name_id_transform_jsonata": {},
                        "redirect_uris": {"unordered": True},
                        "refresh_token_options": {"fields": {"lifetime": {"duration": True}}},
                        "saml_attribute_transform_jsonata": {},
                        "scopes": {"unordered": True, "nocase": True},
                        "sp_entity_id": {},
                        "sso_endpoint": {},
                    }
                },
                "same_site_cookie_attribute": {},
                "scim_config": {
                    "fields": {
                        "authentication": {
                            "fields": {
                                "authorization_url": {},
                                "client_id": {},
                                "client_secret": {"secret": True},
                                "password": {"secret": True},
                                "scheme": {"nocase": True},
                                "scopes": {},
                                "token": {"secret": True},
                                "token_url": {},
                                "user": {},
                            }
                        },
                        "deactivate_on_delete": {},
                        "enabled": {},
                        "idp_uid": {"ref": "identity_provider"},
                        "mappings": {
                            "fields": {
                                "enabled": {},
                                "filter": {},
                                "operations": {"fields": {"create": {}, "delete": {}, "update": {}}},
                                "schema": {},
                                "strictness": {"nocase": True},
                                "transform_jsonata": {},
                            }
                        },
                        "remote_uri": {},
                    }
                },
                "self_hosted_domains": {"unordered": True},
                "service_auth_401_redirect": {},
                "session_duration": {"duration": True},
                "skip_app_launcher_login_page": {},
                "skip_interstitial": {},
                "tags": {"unordered": True},
                "target_criteria": {
                    "fields": {
                        "exclude": {
                            "fields": {"tags": {"map": True}, "target_attributes": {"fields": {"hostname": {}}}}
                        },
                        "include": {
                            "fields": {"tags": {"map": True}, "target_attributes": {"fields": {"hostname": {}}}}
                        },
                        "port": {},
                        "protocol": {"nocase": True},
                        "require": {
                            "fields": {"tags": {"map": True}, "target_attributes": {"fields": {"hostname": {}}}}
                        },
                        "target_attributes": {"map": True},
                    }
                },
                "type": {"nocase": True},
            },
            "create": ["POST", "/{scope}/access/apps"],
            "read": ["GET", "/{scope}/access/apps/{id}"],
            "update": ["PUT", "/{scope}/access/apps/{id}"],
            "delete": ["DELETE", "/{scope}/access/apps/{id}"],
            "list": "/{scope}/access/apps",
            "match": ["name"],
            "required": ["type"],
            "targets": {
                "access_application": {
                    "label": "Access application",
                    "list": "/{scope}/access/apps",
                    "name": "name",
                    "id": "id",
                },
                "access_custom_page": {
                    "label": "Access page",
                    "list": "/accounts/{account_id}/access/custom_pages",
                    "name": "name",
                    "id": "uid",
                },
                "access_group": {"label": "Access group", "list": "/{scope}/access/groups", "name": "name", "id": "id"},
                "access_policy": {
                    "label": "Access policy",
                    "list": "/accounts/{account_id}/access/policies",
                    "name": "name",
                    "id": "id",
                },
                "gateway_list": {
                    "label": "list",
                    "list": "/accounts/{account_id}/gateway/lists",
                    "name": "name",
                    "id": "id",
                },
                "identity_provider": {
                    "label": "identity provider",
                    "list": "/{scope}/access/identity_providers",
                    "name": "name",
                    "id": "id",
                },
                "posture_rule": {
                    "label": "posture check",
                    "list": "/accounts/{account_id}/devices/posture",
                    "name": "name",
                    "id": "id",
                },
                "service_token": {
                    "label": "service token",
                    "list": "/{scope}/access/service_tokens",
                    "name": "name",
                    "id": "id",
                },
                "virtual_network": {
                    "label": "virtual network",
                    "list": "/accounts/{account_id}/teamnet/virtual_networks",
                    "name": "name",
                    "id": "id",
                    "list_query": {"is_deleted": False},
                    "dead": {"deleted_at": ["*"]},
                },
            },
        },
        "handler": access.Application,
    },
    "zero_trust_access_custom_page": {
        "definition": {
            "name": "zero_trust_access_custom_page",
            "fields": {"contract_version": {}, "custom_html": {}, "name": {}, "type": {"nocase": True}},
            "create": ["POST", "/accounts/{account_id}/access/custom_pages"],
            "read": ["GET", "/accounts/{account_id}/access/custom_pages/{id}"],
            "update": ["PUT", "/accounts/{account_id}/access/custom_pages/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/access/custom_pages/{id}"],
            "list": "/accounts/{account_id}/access/custom_pages",
            "id": "uid",
            "match": ["name"],
            "required": ["custom_html", "name", "type"],
        },
        "handler": access.CustomPage,
    },
    "zero_trust_access_group": {
        "definition": {
            "name": "zero_trust_access_group",
            "fields": {
                "exclude": {
                    "unordered": True,
                    "fields": {
                        "any_valid_service_token": {},
                        "auth_context": {
                            "fields": {"ac_id": {}, "id": {}, "identity_provider_id": {"ref": "identity_provider"}}
                        },
                        "auth_method": {"fields": {"auth_method": {}}},
                        "azure_ad": {
                            "wire": "azureAD",
                            "fields": {"id": {}, "identity_provider_id": {"ref": "identity_provider"}},
                        },
                        "certificate": {},
                        "cloudflare_account_member": {"fields": {"account_id": {}}},
                        "common_name": {"fields": {"common_name": {}}},
                        "device_posture": {"fields": {"account_id": {}, "integration_uid": {"ref": "posture_rule"}}},
                        "email": {"fields": {"email": {}}},
                        "email_domain": {"fields": {"domain": {}}},
                        "email_list": {"fields": {"id": {"ref": "gateway_list"}}},
                        "everyone": {},
                        "external_evaluation": {"fields": {"evaluate_url": {}, "keys_url": {}}},
                        "geo": {"fields": {"country_code": {}}},
                        "github_organization": {
                            "wire": "github-organization",
                            "fields": {"identity_provider_id": {"ref": "identity_provider"}, "name": {}, "team": {}},
                        },
                        "group": {"fields": {"id": {"ref": "access_group"}}},
                        "gsuite": {"fields": {"email": {}, "identity_provider_id": {"ref": "identity_provider"}}},
                        "ip": {"fields": {"ip": {}}},
                        "ip_list": {"fields": {"id": {"ref": "gateway_list"}}},
                        "linked_app_token": {"fields": {"app_uid": {"ref": "access_application"}}},
                        "login_method": {"fields": {"id": {"ref": "identity_provider"}}},
                        "oidc": {
                            "fields": {
                                "claim_name": {},
                                "claim_value": {},
                                "identity_provider_id": {"ref": "identity_provider"},
                            }
                        },
                        "okta": {"fields": {"identity_provider_id": {"ref": "identity_provider"}, "name": {}}},
                        "saml": {
                            "fields": {
                                "attribute_name": {},
                                "attribute_value": {},
                                "identity_provider_id": {"ref": "identity_provider"},
                            }
                        },
                        "service_token": {"fields": {"token_id": {"ref": "service_token"}}},
                        "service_token_tag": {"fields": {"key": {}, "value": {}}},
                        "user_risk_score": {"fields": {"user_risk_score": {"nocase": True}}},
                    },
                },
                "include": {
                    "unordered": True,
                    "fields": {
                        "any_valid_service_token": {},
                        "auth_context": {
                            "fields": {"ac_id": {}, "id": {}, "identity_provider_id": {"ref": "identity_provider"}}
                        },
                        "auth_method": {"fields": {"auth_method": {}}},
                        "azure_ad": {
                            "wire": "azureAD",
                            "fields": {"id": {}, "identity_provider_id": {"ref": "identity_provider"}},
                        },
                        "certificate": {},
                        "cloudflare_account_member": {"fields": {"account_id": {}}},
                        "common_name": {"fields": {"common_name": {}}},
                        "device_posture": {"fields": {"account_id": {}, "integration_uid": {"ref": "posture_rule"}}},
                        "email": {"fields": {"email": {}}},
                        "email_domain": {"fields": {"domain": {}}},
                        "email_list": {"fields": {"id": {"ref": "gateway_list"}}},
                        "everyone": {},
                        "external_evaluation": {"fields": {"evaluate_url": {}, "keys_url": {}}},
                        "geo": {"fields": {"country_code": {}}},
                        "github_organization": {
                            "wire": "github-organization",
                            "fields": {"identity_provider_id": {"ref": "identity_provider"}, "name": {}, "team": {}},
                        },
                        "group": {"fields": {"id": {"ref": "access_group"}}},
                        "gsuite": {"fields": {"email": {}, "identity_provider_id": {"ref": "identity_provider"}}},
                        "ip": {"fields": {"ip": {}}},
                        "ip_list": {"fields": {"id": {"ref": "gateway_list"}}},
                        "linked_app_token": {"fields": {"app_uid": {"ref": "access_application"}}},
                        "login_method": {"fields": {"id": {"ref": "identity_provider"}}},
                        "oidc": {
                            "fields": {
                                "claim_name": {},
                                "claim_value": {},
                                "identity_provider_id": {"ref": "identity_provider"},
                            }
                        },
                        "okta": {"fields": {"identity_provider_id": {"ref": "identity_provider"}, "name": {}}},
                        "saml": {
                            "fields": {
                                "attribute_name": {},
                                "attribute_value": {},
                                "identity_provider_id": {"ref": "identity_provider"},
                            }
                        },
                        "service_token": {"fields": {"token_id": {"ref": "service_token"}}},
                        "service_token_tag": {"fields": {"key": {}, "value": {}}},
                        "user_risk_score": {"fields": {"user_risk_score": {"nocase": True}}},
                    },
                },
                "is_default": {"hidden": True},
                "name": {},
                "require": {
                    "unordered": True,
                    "fields": {
                        "any_valid_service_token": {},
                        "auth_context": {
                            "fields": {"ac_id": {}, "id": {}, "identity_provider_id": {"ref": "identity_provider"}}
                        },
                        "auth_method": {"fields": {"auth_method": {}}},
                        "azure_ad": {
                            "wire": "azureAD",
                            "fields": {"id": {}, "identity_provider_id": {"ref": "identity_provider"}},
                        },
                        "certificate": {},
                        "cloudflare_account_member": {"fields": {"account_id": {}}},
                        "common_name": {"fields": {"common_name": {}}},
                        "device_posture": {"fields": {"account_id": {}, "integration_uid": {"ref": "posture_rule"}}},
                        "email": {"fields": {"email": {}}},
                        "email_domain": {"fields": {"domain": {}}},
                        "email_list": {"fields": {"id": {"ref": "gateway_list"}}},
                        "everyone": {},
                        "external_evaluation": {"fields": {"evaluate_url": {}, "keys_url": {}}},
                        "geo": {"fields": {"country_code": {}}},
                        "github_organization": {
                            "wire": "github-organization",
                            "fields": {"identity_provider_id": {"ref": "identity_provider"}, "name": {}, "team": {}},
                        },
                        "group": {"fields": {"id": {"ref": "access_group"}}},
                        "gsuite": {"fields": {"email": {}, "identity_provider_id": {"ref": "identity_provider"}}},
                        "ip": {"fields": {"ip": {}}},
                        "ip_list": {"fields": {"id": {"ref": "gateway_list"}}},
                        "linked_app_token": {"fields": {"app_uid": {"ref": "access_application"}}},
                        "login_method": {"fields": {"id": {"ref": "identity_provider"}}},
                        "oidc": {
                            "fields": {
                                "claim_name": {},
                                "claim_value": {},
                                "identity_provider_id": {"ref": "identity_provider"},
                            }
                        },
                        "okta": {"fields": {"identity_provider_id": {"ref": "identity_provider"}, "name": {}}},
                        "saml": {
                            "fields": {
                                "attribute_name": {},
                                "attribute_value": {},
                                "identity_provider_id": {"ref": "identity_provider"},
                            }
                        },
                        "service_token": {"fields": {"token_id": {"ref": "service_token"}}},
                        "service_token_tag": {"fields": {"key": {}, "value": {}}},
                        "user_risk_score": {"fields": {"user_risk_score": {"nocase": True}}},
                    },
                },
            },
            "create": ["POST", "/{scope}/access/groups"],
            "read": ["GET", "/{scope}/access/groups/{id}"],
            "update": ["PUT", "/{scope}/access/groups/{id}"],
            "delete": ["DELETE", "/{scope}/access/groups/{id}"],
            "list": "/{scope}/access/groups",
            "match": ["name"],
            "required": ["include", "name"],
            "targets": {
                "access_application": {
                    "label": "Access application",
                    "list": "/{scope}/access/apps",
                    "name": "name",
                    "id": "id",
                },
                "access_group": {"label": "Access group", "list": "/{scope}/access/groups", "name": "name", "id": "id"},
                "gateway_list": {
                    "label": "list",
                    "list": "/accounts/{account_id}/gateway/lists",
                    "name": "name",
                    "id": "id",
                },
                "identity_provider": {
                    "label": "identity provider",
                    "list": "/{scope}/access/identity_providers",
                    "name": "name",
                    "id": "id",
                },
                "posture_rule": {
                    "label": "posture check",
                    "list": "/accounts/{account_id}/devices/posture",
                    "name": "name",
                    "id": "id",
                },
                "service_token": {
                    "label": "service token",
                    "list": "/{scope}/access/service_tokens",
                    "name": "name",
                    "id": "id",
                },
            },
        }
    },
    "zero_trust_access_identity_provider": {
        "definition": {
            "name": "zero_trust_access_identity_provider",
            "fields": {
                "config": {
                    "fields": {
                        "apps_domain": {},
                        "attributes": {"unordered": True},
                        "auth_url": {},
                        "authorization_server_id": {},
                        "centrify_account": {},
                        "centrify_app_id": {},
                        "certs_url": {},
                        "claims": {"unordered": True},
                        "client_id": {},
                        "client_secret": {"secret": True},
                        "conditional_access_enabled": {},
                        "directory_id": {},
                        "email_attribute_name": {},
                        "email_claim_name": {},
                        "enable_encryption": {},
                        "force_authn": {},
                        "header_attributes": {"fields": {"attribute_name": {}, "header_name": {}}},
                        "idp_public_certs": {},
                        "issuer_url": {},
                        "login_page_auto_prompt": {},
                        "max_sso_url_length": {},
                        "metadata_url": {},
                        "okta_account": {},
                        "onelogin_account": {},
                        "ping_env_id": {},
                        "pkce_enabled": {},
                        "prompt": {"nocase": True},
                        "restrict_to_account_members": {},
                        "scopes": {"unordered": True},
                        "sign_request": {},
                        "sso_target_url": {},
                        "support_groups": {},
                        "token_url": {},
                        "use_login_hint": {},
                    }
                },
                "name": {},
                "read_only": {"hidden": True},
                "saml_certificate_set_id": {},
                "scim_config": {
                    "fields": {
                        "enabled": {},
                        "identity_update_behavior": {"nocase": True},
                        "seat_deprovision": {},
                        "user_deprovision": {},
                    }
                },
                "type": {"nocase": True},
            },
            "create": ["POST", "/{scope}/access/identity_providers"],
            "read": ["GET", "/{scope}/access/identity_providers/{id}"],
            "update": ["PUT", "/{scope}/access/identity_providers/{id}"],
            "delete": ["DELETE", "/{scope}/access/identity_providers/{id}"],
            "list": "/{scope}/access/identity_providers",
            "match": ["name"],
            "required": ["config", "name", "type"],
            "immutable": ["type"],
        }
    },
    "zero_trust_access_infrastructure_target": {
        "definition": {
            "name": "zero_trust_access_infrastructure_target",
            "fields": {
                "hostname": {},
                "ip": {
                    "fields": {
                        "ipv4": {"fields": {"ip_addr": {}, "virtual_network_id": {"ref": "virtual_network"}}},
                        "ipv6": {"fields": {"ip_addr": {}, "virtual_network_id": {"ref": "virtual_network"}}},
                    }
                },
                "tags": {"map": True},
            },
            "create": ["POST", "/accounts/{account_id}/infrastructure/targets"],
            "read": ["GET", "/accounts/{account_id}/infrastructure/targets/{id}"],
            "update": ["PUT", "/accounts/{account_id}/infrastructure/targets/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/infrastructure/targets/{id}"],
            "list": "/accounts/{account_id}/infrastructure/targets",
            "match": ["hostname"],
            "required": ["hostname", "ip"],
            "targets": {
                "virtual_network": {
                    "label": "virtual network",
                    "list": "/accounts/{account_id}/teamnet/virtual_networks",
                    "name": "name",
                    "id": "id",
                    "list_query": {"is_deleted": False},
                    "dead": {"deleted_at": ["*"]},
                }
            },
        }
    },
    "zero_trust_access_key_configuration": {
        "definition": {
            "name": "zero_trust_access_key_configuration",
            "fields": {"key_rotation_interval_days": {}},
            "create": ["PUT", "/accounts/{account_id}/access/keys"],
            "read": ["GET", "/accounts/{account_id}/access/keys"],
            "update": ["PUT", "/accounts/{account_id}/access/keys"],
            "required": ["key_rotation_interval_days"],
        }
    },
    "zero_trust_access_mtls_certificate": {
        "definition": {
            "name": "zero_trust_access_mtls_certificate",
            "fields": {"associated_hostnames": {"unordered": True}, "certificate": {"hidden": True}, "name": {}},
            "create": ["POST", "/{scope}/access/certificates"],
            "read": ["GET", "/{scope}/access/certificates/{id}"],
            "update": ["PUT", "/{scope}/access/certificates/{id}"],
            "delete": ["DELETE", "/{scope}/access/certificates/{id}"],
            "list": "/{scope}/access/certificates",
            "match": ["name"],
            "required": ["certificate", "name"],
            "immutable": ["certificate"],
        },
        "handler": access.MtlsCertificate,
    },
    "zero_trust_access_mtls_hostname_settings": {
        "definition": {
            "name": "zero_trust_access_mtls_hostname_settings",
            "fields": {
                "settings": {
                    "unordered": True,
                    "hidden": True,
                    "fields": {
                        "china_network": {"default": False},
                        "client_certificate_forwarding": {"default": False},
                        "hostname": {"nocase": True},
                    },
                }
            },
            "create": ["PUT", "/{scope}/access/certificates/settings"],
            "read": ["GET", "/{scope}/access/certificates/settings"],
            "update": ["PUT", "/{scope}/access/certificates/settings"],
            "required": ["settings"],
        },
        "handler": access.HostnameSettings,
    },
    "zero_trust_access_policy": {
        "definition": {
            "name": "zero_trust_access_policy",
            "fields": {
                "approval_groups": {
                    "unordered": True,
                    "fields": {
                        "approvals_needed": {},
                        "email_addresses": {},
                        "email_list_uuid": {"ref": "gateway_list"},
                    },
                },
                "approval_required": {},
                "connection_rules": {
                    "fields": {
                        "rdp": {
                            "fields": {
                                "allowed_clipboard_local_to_remote_formats": {"unordered": True, "nocase": True},
                                "allowed_clipboard_remote_to_local_formats": {"unordered": True, "nocase": True},
                            }
                        }
                    }
                },
                "decision": {"nocase": True},
                "exclude": {
                    "unordered": True,
                    "fields": {
                        "any_valid_service_token": {},
                        "auth_context": {
                            "fields": {"ac_id": {}, "id": {}, "identity_provider_id": {"ref": "identity_provider"}}
                        },
                        "auth_method": {"fields": {"auth_method": {}}},
                        "azure_ad": {
                            "wire": "azureAD",
                            "fields": {"id": {}, "identity_provider_id": {"ref": "identity_provider"}},
                        },
                        "certificate": {},
                        "cloudflare_account_member": {"fields": {"account_id": {}}},
                        "common_name": {"fields": {"common_name": {}}},
                        "device_posture": {"fields": {"account_id": {}, "integration_uid": {"ref": "posture_rule"}}},
                        "email": {"fields": {"email": {}}},
                        "email_domain": {"fields": {"domain": {}}},
                        "email_list": {"fields": {"id": {"ref": "gateway_list"}}},
                        "everyone": {},
                        "external_evaluation": {"fields": {"evaluate_url": {}, "keys_url": {}}},
                        "geo": {"fields": {"country_code": {}}},
                        "github_organization": {
                            "wire": "github-organization",
                            "fields": {"identity_provider_id": {"ref": "identity_provider"}, "name": {}, "team": {}},
                        },
                        "group": {"fields": {"id": {"ref": "access_group"}}},
                        "gsuite": {"fields": {"email": {}, "identity_provider_id": {"ref": "identity_provider"}}},
                        "ip": {"fields": {"ip": {}}},
                        "ip_list": {"fields": {"id": {"ref": "gateway_list"}}},
                        "linked_app_token": {"fields": {"app_uid": {"ref": "access_application"}}},
                        "login_method": {"fields": {"id": {"ref": "identity_provider"}}},
                        "oidc": {
                            "fields": {
                                "claim_name": {},
                                "claim_value": {},
                                "identity_provider_id": {"ref": "identity_provider"},
                            }
                        },
                        "okta": {"fields": {"identity_provider_id": {"ref": "identity_provider"}, "name": {}}},
                        "saml": {
                            "fields": {
                                "attribute_name": {},
                                "attribute_value": {},
                                "identity_provider_id": {"ref": "identity_provider"},
                            }
                        },
                        "service_token": {"fields": {"token_id": {"ref": "service_token"}}},
                        "service_token_tag": {"fields": {"key": {}, "value": {}}},
                        "user_risk_score": {"fields": {"user_risk_score": {"nocase": True}}},
                    },
                },
                "include": {
                    "unordered": True,
                    "fields": {
                        "any_valid_service_token": {},
                        "auth_context": {
                            "fields": {"ac_id": {}, "id": {}, "identity_provider_id": {"ref": "identity_provider"}}
                        },
                        "auth_method": {"fields": {"auth_method": {}}},
                        "azure_ad": {
                            "wire": "azureAD",
                            "fields": {"id": {}, "identity_provider_id": {"ref": "identity_provider"}},
                        },
                        "certificate": {},
                        "cloudflare_account_member": {"fields": {"account_id": {}}},
                        "common_name": {"fields": {"common_name": {}}},
                        "device_posture": {"fields": {"account_id": {}, "integration_uid": {"ref": "posture_rule"}}},
                        "email": {"fields": {"email": {}}},
                        "email_domain": {"fields": {"domain": {}}},
                        "email_list": {"fields": {"id": {"ref": "gateway_list"}}},
                        "everyone": {},
                        "external_evaluation": {"fields": {"evaluate_url": {}, "keys_url": {}}},
                        "geo": {"fields": {"country_code": {}}},
                        "github_organization": {
                            "wire": "github-organization",
                            "fields": {"identity_provider_id": {"ref": "identity_provider"}, "name": {}, "team": {}},
                        },
                        "group": {"fields": {"id": {"ref": "access_group"}}},
                        "gsuite": {"fields": {"email": {}, "identity_provider_id": {"ref": "identity_provider"}}},
                        "ip": {"fields": {"ip": {}}},
                        "ip_list": {"fields": {"id": {"ref": "gateway_list"}}},
                        "linked_app_token": {"fields": {"app_uid": {"ref": "access_application"}}},
                        "login_method": {"fields": {"id": {"ref": "identity_provider"}}},
                        "oidc": {
                            "fields": {
                                "claim_name": {},
                                "claim_value": {},
                                "identity_provider_id": {"ref": "identity_provider"},
                            }
                        },
                        "okta": {"fields": {"identity_provider_id": {"ref": "identity_provider"}, "name": {}}},
                        "saml": {
                            "fields": {
                                "attribute_name": {},
                                "attribute_value": {},
                                "identity_provider_id": {"ref": "identity_provider"},
                            }
                        },
                        "service_token": {"fields": {"token_id": {"ref": "service_token"}}},
                        "service_token_tag": {"fields": {"key": {}, "value": {}}},
                        "user_risk_score": {"fields": {"user_risk_score": {"nocase": True}}},
                    },
                },
                "isolation_required": {},
                "mfa_config": {
                    "fields": {
                        "allowed_authenticators": {"unordered": True, "nocase": True},
                        "mfa_disabled": {},
                        "session_duration": {"duration": True},
                    }
                },
                "name": {},
                "policy_resolution_account_id": {"hidden": True},
                "purpose_justification_prompt": {},
                "purpose_justification_required": {},
                "require": {
                    "unordered": True,
                    "fields": {
                        "any_valid_service_token": {},
                        "auth_context": {
                            "fields": {"ac_id": {}, "id": {}, "identity_provider_id": {"ref": "identity_provider"}}
                        },
                        "auth_method": {"fields": {"auth_method": {}}},
                        "azure_ad": {
                            "wire": "azureAD",
                            "fields": {"id": {}, "identity_provider_id": {"ref": "identity_provider"}},
                        },
                        "certificate": {},
                        "cloudflare_account_member": {"fields": {"account_id": {}}},
                        "common_name": {"fields": {"common_name": {}}},
                        "device_posture": {"fields": {"account_id": {}, "integration_uid": {"ref": "posture_rule"}}},
                        "email": {"fields": {"email": {}}},
                        "email_domain": {"fields": {"domain": {}}},
                        "email_list": {"fields": {"id": {"ref": "gateway_list"}}},
                        "everyone": {},
                        "external_evaluation": {"fields": {"evaluate_url": {}, "keys_url": {}}},
                        "geo": {"fields": {"country_code": {}}},
                        "github_organization": {
                            "wire": "github-organization",
                            "fields": {"identity_provider_id": {"ref": "identity_provider"}, "name": {}, "team": {}},
                        },
                        "group": {"fields": {"id": {"ref": "access_group"}}},
                        "gsuite": {"fields": {"email": {}, "identity_provider_id": {"ref": "identity_provider"}}},
                        "ip": {"fields": {"ip": {}}},
                        "ip_list": {"fields": {"id": {"ref": "gateway_list"}}},
                        "linked_app_token": {"fields": {"app_uid": {"ref": "access_application"}}},
                        "login_method": {"fields": {"id": {"ref": "identity_provider"}}},
                        "oidc": {
                            "fields": {
                                "claim_name": {},
                                "claim_value": {},
                                "identity_provider_id": {"ref": "identity_provider"},
                            }
                        },
                        "okta": {"fields": {"identity_provider_id": {"ref": "identity_provider"}, "name": {}}},
                        "saml": {
                            "fields": {
                                "attribute_name": {},
                                "attribute_value": {},
                                "identity_provider_id": {"ref": "identity_provider"},
                            }
                        },
                        "service_token": {"fields": {"token_id": {"ref": "service_token"}}},
                        "service_token_tag": {"fields": {"key": {}, "value": {}}},
                        "user_risk_score": {"fields": {"user_risk_score": {"nocase": True}}},
                    },
                },
                "session_duration": {"duration": True},
            },
            "create": ["POST", "/accounts/{account_id}/access/policies"],
            "read": ["GET", "/accounts/{account_id}/access/policies/{id}"],
            "update": ["PUT", "/accounts/{account_id}/access/policies/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/access/policies/{id}"],
            "list": "/accounts/{account_id}/access/policies",
            "match": ["name"],
            "required": ["decision", "name"],
            "targets": {
                "access_application": {
                    "label": "Access application",
                    "list": "/{scope}/access/apps",
                    "name": "name",
                    "id": "id",
                },
                "access_group": {"label": "Access group", "list": "/{scope}/access/groups", "name": "name", "id": "id"},
                "gateway_list": {
                    "label": "list",
                    "list": "/accounts/{account_id}/gateway/lists",
                    "name": "name",
                    "id": "id",
                },
                "identity_provider": {
                    "label": "identity provider",
                    "list": "/{scope}/access/identity_providers",
                    "name": "name",
                    "id": "id",
                },
                "posture_rule": {
                    "label": "posture check",
                    "list": "/accounts/{account_id}/devices/posture",
                    "name": "name",
                    "id": "id",
                },
                "service_token": {
                    "label": "service token",
                    "list": "/{scope}/access/service_tokens",
                    "name": "name",
                    "id": "id",
                },
            },
        }
    },
    "zero_trust_access_service_token": {
        "definition": {
            "name": "zero_trust_access_service_token",
            "fields": {"duration": {"duration": True}, "enabled": {}, "name": {}, "tags": {"map": True}},
            "create": ["POST", "/{scope}/access/service_tokens"],
            "read": ["GET", "/{scope}/access/service_tokens/{id}"],
            "update": ["PUT", "/{scope}/access/service_tokens/{id}"],
            "delete": ["DELETE", "/{scope}/access/service_tokens/{id}"],
            "list": "/{scope}/access/service_tokens",
            "match": ["name"],
            "required": ["name"],
            "defaults": {"duration": "8760h"},
        },
        "handler": access.ServiceToken,
    },
    "zero_trust_access_short_lived_certificate": {
        "definition": {
            "name": "zero_trust_access_short_lived_certificate",
            "fields": {},
            "create": ["POST", "/{scope}/access/apps/{app_id}/ca"],
            "read": ["GET", "/{scope}/access/apps/{app_id}/ca"],
            "delete": ["DELETE", "/{scope}/access/apps/{app_id}/ca"],
            "path_refs": {"app_id": "access_application"},
            "targets": {
                "access_application": {
                    "label": "Access application",
                    "list": "/{scope}/access/apps",
                    "name": "name",
                    "id": "id",
                }
            },
        }
    },
    "zero_trust_access_tag": {
        "definition": {
            "name": "zero_trust_access_tag",
            "fields": {"name": {}},
            "create": ["POST", "/accounts/{account_id}/access/tags"],
            "read": ["GET", "/accounts/{account_id}/access/tags/{name}"],
            "delete": ["DELETE", "/accounts/{account_id}/access/tags/{name}"],
            "id": "name",
        },
        "every": {"name": {"label": "tag", "list": "/accounts/{account_id}/access/tags", "id": "name"}},
    },
    "zero_trust_casb_finding_type": {
        "definition": {
            "name": "zero_trust_casb_finding_type",
            "fields": {
                "applies_to_all_integrations": {},
                "asset_class": {},
                "asset_vendor": {"nocase": True},
                "description": {},
                "expression": {},
                "integration_ids": {"unordered": True, "ref": "casb_integration"},
                "name": {},
                "severity": {"nocase": True},
            },
            "create": ["POST", "/accounts/{account_id}/data-security/posture/finding_types"],
            "read": ["GET", "/accounts/{account_id}/data-security/posture/finding_types/{id}"],
            "update": ["PUT", "/accounts/{account_id}/data-security/posture/finding_types/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/data-security/posture/finding_types/{id}"],
            "list": "/accounts/{account_id}/data-security/posture/finding_types",
            "match": ["name"],
            "required": [
                "applies_to_all_integrations",
                "asset_class",
                "asset_vendor",
                "description",
                "expression",
                "name",
                "severity",
            ],
            "immutable": ["asset_class", "asset_vendor", "expression"],
            "targets": {
                "casb_integration": {
                    "label": "CASB integration",
                    "list": "/accounts/{account_id}/one/integrations",
                    "name": "name",
                    "id": "id",
                }
            },
        }
    },
    "zero_trust_casb_integration": {
        "definition": {
            "name": "zero_trust_casb_integration",
            "fields": {
                "anthropic": {
                    "hidden": True,
                    "fields": {
                        "anthropic_admin_api_key": {
                            "fields": {"api_key": {"secret": True, "needed": True}, "tenant_id": {}}
                        },
                        "anthropic_compliance_api_key": {
                            "fields": {"compliance_api_key": {"secret": True, "needed": True}, "tenant_id": {}}
                        },
                        "anthropic_workspace_api_key": {
                            "fields": {"api_key": {"secret": True, "needed": True}, "tenant_id": {}}
                        },
                    },
                },
                "aws": {"hidden": True, "fields": {"aws_iam_role": {"fields": {"external_id": {}, "role_arn": {}}}}},
                "box": {"hidden": True, "fields": {"box_server_authentication": {"fields": {"enterprise_id": {}}}}},
                "dlp_profiles": {"unordered": True, "ref": "dlp_profile"},
                "google_cloud_platform": {
                    "hidden": True,
                    "fields": {
                        "google_cloud_platform_service_account": {
                            "fields": {
                                "service_account_key_json": {
                                    "wire": "service_account_credentials",
                                    "secret": True,
                                    "needed": True,
                                }
                            }
                        }
                    },
                },
                "google_workspace": {
                    "hidden": True,
                    "fields": {
                        "google_domain_wide_delegation_service_account": {
                            "fields": {
                                "administrator_email": {},
                                "service_account_key_json": {
                                    "wire": "service_account_credentials",
                                    "secret": True,
                                    "needed": True,
                                },
                            }
                        }
                    },
                },
                "name": {},
                "openai": {
                    "hidden": True,
                    "fields": {
                        "chatgpt_compliance_api_key": {
                            "fields": {
                                "admin_api_key": {"secret": True, "needed": True},
                                "compliance_api_key": {"secret": True, "needed": True},
                                "organization_id": {},
                                "project_api_key": {"secret": True},
                                "project_id": {},
                                "workspace_id": {},
                            }
                        },
                        "chatgpt_standard_api_key": {
                            "fields": {
                                "admin_api_key": {"secret": True, "needed": True},
                                "organization_id": {},
                                "project_api_key": {"secret": True},
                                "project_id": {},
                            }
                        },
                    },
                },
                "paused": {},
                "permissions": {"unordered": True, "hidden": True},
                "use_cases": {"unordered": True},
            },
            "create": ["POST", "/accounts/{account_id}/one/integrations"],
            "read": ["GET", "/accounts/{account_id}/one/integrations/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/one/integrations/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/one/integrations/{id}"],
            "list": "/accounts/{account_id}/one/integrations",
            "match": ["name"],
            "required": ["name", "use_cases"],
            "targets": {
                "dlp_profile": {
                    "label": "DLP profile",
                    "list": "/accounts/{account_id}/dlp/profiles",
                    "name": "name",
                    "id": "id",
                    "list_query": {"all": True},
                }
            },
        },
        "handler": data_protection.CasbIntegration,
    },
    "zero_trust_casb_policy": {
        "definition": {
            "name": "zero_trust_casb_policy",
            "fields": {
                "actions": {
                    "fields": {
                        "remediation_types": {"unordered": True, "fields": {"remediation_type_id": {}}},
                        "webhook_configs": {
                            "unordered": True,
                            "fields": {"webhook_config_id": {"ref": "casb_webhook"}},
                        },
                    }
                },
                "applies_to_all_integrations": {},
                "description": {},
                "display_name": {},
                "enabled": {},
                "finding_type_id": {"ref": "finding_type"},
                "integration_ids": {"unordered": True, "ref": "casb_integration"},
            },
            "create": ["POST", "/accounts/{account_id}/data-security/posture/policies"],
            "read": ["GET", "/accounts/{account_id}/data-security/posture/policies/{id}"],
            "update": ["PUT", "/accounts/{account_id}/data-security/posture/policies/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/data-security/posture/policies/{id}"],
            "list": "/accounts/{account_id}/data-security/posture/policies",
            "match": ["display_name"],
            "required": ["actions", "applies_to_all_integrations", "display_name", "enabled", "finding_type_id"],
            "immutable": ["finding_type_id"],
            "targets": {
                "casb_integration": {
                    "label": "CASB integration",
                    "list": "/accounts/{account_id}/one/integrations",
                    "name": "name",
                    "id": "id",
                },
                "casb_webhook": {
                    "label": "CASB webhook",
                    "list": "/accounts/{account_id}/data-security/posture/webhooks",
                    "name": "label",
                    "id": "id",
                },
                "finding_type": {
                    "label": "finding type",
                    "list": "/accounts/{account_id}/data-security/posture/finding_types",
                    "name": "name",
                    "id": "id",
                },
            },
        }
    },
    "zero_trust_casb_webhook": {
        "definition": {
            "name": "zero_trust_casb_webhook",
            "fields": {
                "authentication_type": {"nocase": True},
                "destination_url": {},
                "headers": {"unordered": True, "fields": {"key": {}, "value": {"secret": True}}},
                "label": {},
                "signing_secret": {"secret": True},
                "status": {"nocase": True},
            },
            "create": ["POST", "/accounts/{account_id}/data-security/posture/webhooks"],
            "read": ["GET", "/accounts/{account_id}/data-security/posture/webhooks/{id}"],
            "update": ["PUT", "/accounts/{account_id}/data-security/posture/webhooks/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/data-security/posture/webhooks/{id}"],
            "list": "/accounts/{account_id}/data-security/posture/webhooks",
            "match": ["label"],
            "required": ["authentication_type", "destination_url", "label"],
            "defaults": {"status": "enabled"},
        }
    },
    "zero_trust_connectivity_settings": {
        "definition": {
            "name": "zero_trust_connectivity_settings",
            "fields": {"icmp_proxy_enabled": {}, "offramp_warp_enabled": {}},
            "create": ["PATCH", "/accounts/{account_id}/zerotrust/connectivity_settings"],
            "read": ["GET", "/accounts/{account_id}/zerotrust/connectivity_settings"],
            "update": ["PATCH", "/accounts/{account_id}/zerotrust/connectivity_settings"],
        }
    },
    "zero_trust_cws_basic_auth_credential": {
        "definition": {
            "name": "zero_trust_cws_basic_auth_credential",
            "fields": {"username": {}},
            "create": ["POST", "/accounts/{account_id}/cws/basic-auth-credentials"],
            "read": ["GET", "/accounts/{account_id}/cws/basic-auth-credentials/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/cws/basic-auth-credentials/{id}"],
            "list": "/accounts/{account_id}/cws/basic-auth-credentials",
            "match": ["username"],
            "required": ["username"],
            "immutable": ["username"],
        }
    },
    "zero_trust_cws_basic_auth_secret": {
        "definition": {
            "name": "zero_trust_cws_basic_auth_secret",
            "fields": {"expires_at": {}, "password": {"secret": True}},
            "create": ["POST", "/accounts/{account_id}/cws/basic-auth-credentials/{credential_id}/secrets"],
            "read": ["GET", "/accounts/{account_id}/cws/basic-auth-credentials/{credential_id}/secrets/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/cws/basic-auth-credentials/{credential_id}/secrets/{id}"],
            "list": "/accounts/{account_id}/cws/basic-auth-credentials/{credential_id}/secrets",
            "match": ["expires_at"],
            "required": ["password"],
            "immutable": ["expires_at", "password"],
            "path_refs": {"credential_id": "cws_credential"},
            "targets": {
                "cws_credential": {
                    "label": "credential",
                    "list": "/accounts/{account_id}/cws/basic-auth-credentials",
                    "name": "username",
                    "id": "id",
                }
            },
        }
    },
    "zero_trust_cws_deployment": {
        "definition": {
            "name": "zero_trust_cws_deployment",
            "fields": {
                "basic_auth_credential_ids": {"unordered": True, "ref": "cws_credential"},
                "default_mode": {"nocase": True},
                "description": {},
                "domain_acl_id": {"ref": "cws_domain_acl"},
                "name": {},
                "on_error_action": {"nocase": True},
                "policy_set_ids": {"unordered": True, "ref": "cws_policy_set"},
                "rego_raise_error": {},
                "tags": {"map": True},
            },
            "create": ["POST", "/accounts/{account_id}/cws/deployments"],
            "read": ["GET", "/accounts/{account_id}/cws/deployments/{id}"],
            "update": ["PUT", "/accounts/{account_id}/cws/deployments/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/cws/deployments/{id}"],
            "list": "/accounts/{account_id}/cws/deployments",
            "match": ["name"],
            "required": ["basic_auth_credential_ids", "default_mode", "name", "policy_set_ids"],
            "defaults": {"on_error_action": "BLOCK", "rego_raise_error": True},
            "targets": {
                "cws_credential": {
                    "label": "credential",
                    "list": "/accounts/{account_id}/cws/basic-auth-credentials",
                    "name": "username",
                    "id": "id",
                },
                "cws_domain_acl": {
                    "label": "domain list",
                    "list": "/accounts/{account_id}/cws/domain-acls",
                    "name": "name",
                    "id": "id",
                },
                "cws_policy_set": {
                    "label": "policy set",
                    "list": "/accounts/{account_id}/cws/policy-sets",
                    "name": "name",
                    "id": "id",
                },
            },
        }
    },
    "zero_trust_cws_domain_acl": {
        "definition": {
            "name": "zero_trust_cws_domain_acl",
            "fields": {
                "default_action": {"nocase": True},
                "entries": {"unordered": True, "fields": {"action": {"nocase": True}, "domain": {}}},
                "name": {},
            },
            "create": ["POST", "/accounts/{account_id}/cws/domain-acls"],
            "read": ["GET", "/accounts/{account_id}/cws/domain-acls/{id}"],
            "update": ["PUT", "/accounts/{account_id}/cws/domain-acls/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/cws/domain-acls/{id}"],
            "list": "/accounts/{account_id}/cws/domain-acls",
            "match": ["name"],
            "required": ["default_action", "entries", "name"],
        }
    },
    "zero_trust_cws_policy": {
        "definition": {
            "name": "zero_trust_cws_policy",
            "fields": {
                "description": {},
                "entrypoint": {},
                "filter": {},
                "name": {},
                "rego_source": {},
                "tags": {"map": True},
            },
            "create": ["POST", "/accounts/{account_id}/cws/policies"],
            "read": ["GET", "/accounts/{account_id}/cws/policies/{id}"],
            "update": ["PUT", "/accounts/{account_id}/cws/policies/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/cws/policies/{id}"],
            "list": "/accounts/{account_id}/cws/policies",
            "match": ["name"],
            "required": ["entrypoint", "filter", "name", "rego_source"],
        }
    },
    "zero_trust_cws_policy_set": {
        "definition": {
            "name": "zero_trust_cws_policy_set",
            "fields": {
                "description": {},
                "exclude_workload_ids": {"unordered": True, "ref": "cws_workload"},
                "include_workload_ids": {"unordered": True, "ref": "cws_workload"},
                "name": {},
                "policies": {
                    "unordered": True,
                    "fields": {"enforce": {"kept": True}, "policy_id": {"ref": "cws_policy"}},
                },
                "tags": {"map": True},
            },
            "create": ["POST", "/accounts/{account_id}/cws/policy-sets"],
            "read": ["GET", "/accounts/{account_id}/cws/policy-sets/{id}"],
            "update": ["PUT", "/accounts/{account_id}/cws/policy-sets/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/cws/policy-sets/{id}"],
            "list": "/accounts/{account_id}/cws/policy-sets",
            "match": ["name"],
            "required": ["name", "policies"],
            "targets": {
                "cws_policy": {
                    "label": "policy",
                    "list": "/accounts/{account_id}/cws/policies",
                    "name": "name",
                    "id": "id",
                },
                "cws_workload": {
                    "label": "workload",
                    "list": "/accounts/{account_id}/cws/workloads",
                    "name": "name",
                    "id": "id",
                },
            },
        }
    },
    "zero_trust_cws_rego_metadata": {
        "definition": {
            "name": "zero_trust_cws_rego_metadata",
            "fields": {"data": {}, "import_path": {}, "name": {}},
            "create": ["POST", "/accounts/{account_id}/cws/rego-metadata"],
            "read": ["GET", "/accounts/{account_id}/cws/rego-metadata/{id}"],
            "update": ["PUT", "/accounts/{account_id}/cws/rego-metadata/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/cws/rego-metadata/{id}"],
            "list": "/accounts/{account_id}/cws/rego-metadata",
            "match": ["name"],
            "required": ["data", "import_path", "name"],
        }
    },
    "zero_trust_cws_rego_module": {
        "definition": {
            "name": "zero_trust_cws_rego_module",
            "fields": {"name": {}, "rego_source": {}},
            "create": ["POST", "/accounts/{account_id}/cws/rego-modules"],
            "read": ["GET", "/accounts/{account_id}/cws/rego-modules/{id}"],
            "update": ["PUT", "/accounts/{account_id}/cws/rego-modules/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/cws/rego-modules/{id}"],
            "list": "/accounts/{account_id}/cws/rego-modules",
            "match": ["name"],
            "required": ["name", "rego_source"],
        }
    },
    "zero_trust_cws_tenant_structure": {
        "definition": {
            "name": "zero_trust_cws_tenant_structure",
            "fields": {"application": {"nocase": True}, "import_path": {}, "name": {}},
            "create": ["POST", "/accounts/{account_id}/cws/tenant-structures"],
            "read": ["GET", "/accounts/{account_id}/cws/tenant-structures/{id}"],
            "update": ["PUT", "/accounts/{account_id}/cws/tenant-structures/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/cws/tenant-structures/{id}"],
            "list": "/accounts/{account_id}/cws/tenant-structures",
            "match": ["name"],
            "required": ["application", "name"],
        }
    },
    "zero_trust_cws_tenant_structure_node": {
        "definition": {
            "name": "zero_trust_cws_tenant_structure_node",
            "fields": {"name": {}, "native_id": {}, "node_kind": {}, "parent": {}},
            "create": ["POST", "/accounts/{account_id}/cws/tenant-structures/{structure_id}/nodes"],
            "read": ["GET", "/accounts/{account_id}/cws/tenant-structures/{structure_id}/nodes/{id}"],
            "update": ["PUT", "/accounts/{account_id}/cws/tenant-structures/{structure_id}/nodes/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/cws/tenant-structures/{structure_id}/nodes/{id}"],
            "list": "/accounts/{account_id}/cws/tenant-structures/{structure_id}/nodes",
            "match": ["native_id"],
            "required": ["native_id", "node_kind"],
            "path_refs": {"structure_id": "cws_structure"},
            "targets": {
                "cws_structure": {
                    "label": "tenant structure",
                    "list": "/accounts/{account_id}/cws/tenant-structures",
                    "name": "name",
                    "id": "id",
                }
            },
        }
    },
    "zero_trust_cws_workload": {
        "definition": {
            "name": "zero_trust_cws_workload",
            "fields": {"description": {}, "filter": {}, "name": {}, "tags": {"map": True}},
            "create": ["POST", "/accounts/{account_id}/cws/workloads"],
            "read": ["GET", "/accounts/{account_id}/cws/workloads/{id}"],
            "update": ["PUT", "/accounts/{account_id}/cws/workloads/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/cws/workloads/{id}"],
            "list": "/accounts/{account_id}/cws/workloads",
            "match": ["name"],
            "required": ["filter", "name"],
        }
    },
    "zero_trust_device_custom_profile": {
        "definition": {
            "name": "zero_trust_device_custom_profile",
            "fields": {
                "allow_mode_switch": {},
                "allow_updates": {},
                "allowed_to_leave": {},
                "always_exclude": {"hidden": True},
                "always_include": {"hidden": True},
                "auto_connect": {},
                "browser_extension_config": {"fields": {"proxy_control": {"nocase": True}, "proxy_enabled": {}}},
                "captive_portal": {},
                "description": {},
                "disable_auto_fallback": {},
                "dns_search_suffixes": {"fields": {"description": {"kept": True}, "suffix": {}}},
                "enable_device_credential_authentication": {},
                "enable_netbt": {},
                "enabled": {},
                "exclude": {
                    "unordered": True,
                    "fields": {"address": {"kept": True}, "description": {"kept": True}, "host": {"kept": True}},
                },
                "exclude_office_ips": {},
                "global_acceleration": {
                    "fields": {
                        "allow_manual_override": {},
                        "api_endpoints": {},
                        "autoswitch": {},
                        "enabled": {},
                        "masque_endpoints": {},
                        "wireguard_endpoints": {},
                    }
                },
                "include": {
                    "unordered": True,
                    "fields": {"address": {"kept": True}, "description": {"kept": True}, "host": {"kept": True}},
                },
                "lan_allow_minutes": {},
                "lan_allow_subnet_size": {},
                "match": {},
                "name": {},
                "precedence": {},
                "profile_type": {"nocase": True},
                "register_interface_ip_with_dns": {},
                "sccm_vpn_boundary_support": {},
                "service_mode_v2": {"fields": {"mode": {}, "port": {}}},
                "speed_test_settings": {"map": True, "hidden": True},
                "support_url": {},
                "switch_locked": {},
                "tunnel_protocol": {},
                "uninstall_protection": {},
                "virtual_networks": {"fields": {"allowed": {}, "default": {}}},
            },
            "create": ["POST", "/accounts/{account_id}/devices/policy"],
            "read": ["GET", "/accounts/{account_id}/devices/policy/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/devices/policy/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/devices/policy/{id}"],
            "list": "/accounts/{account_id}/devices/policies",
            "id": "policy_id",
            "match": ["name"],
            "required": ["name", "match", "precedence"],
            "defaults": {
                "allow_mode_switch": False,
                "allow_updates": False,
                "allowed_to_leave": True,
                "auto_connect": 0,
                "captive_portal": 180,
                "disable_auto_fallback": False,
                "enable_device_credential_authentication": False,
                "enable_netbt": False,
                "enabled": True,
                "exclude_office_ips": False,
                "profile_type": "warp",
                "register_interface_ip_with_dns": True,
                "sccm_vpn_boundary_support": False,
                "switch_locked": False,
                "uninstall_protection": False,
            },
        },
        "builtin": {"default": [True]},
    },
    "zero_trust_device_custom_profile_local_domain_fallback": {
        "definition": {
            "name": "zero_trust_device_custom_profile_local_domain_fallback",
            "fields": {"domains": {"unordered": True, "fields": {"description": {}, "dns_server": {}, "suffix": {}}}},
            "create": ["PUT", "/accounts/{account_id}/devices/policy/{policy_id}/fallback_domains"],
            "read": ["GET", "/accounts/{account_id}/devices/policy/{policy_id}/fallback_domains"],
            "update": ["PUT", "/accounts/{account_id}/devices/policy/{policy_id}/fallback_domains"],
            "required": ["domains"],
            "whole": "domains",
            "path_refs": {"policy_id": "device_profile"},
            "targets": {
                "device_profile": {
                    "label": "device profile",
                    "list": "/accounts/{account_id}/devices/policies",
                    "name": "name",
                    "id": "policy_id",
                }
            },
        }
    },
    "zero_trust_device_default_profile": {
        "definition": {
            "name": "zero_trust_device_default_profile",
            "fields": {
                "allow_mode_switch": {},
                "allow_updates": {},
                "allowed_to_leave": {},
                "always_exclude": {"hidden": True},
                "always_include": {"hidden": True},
                "auto_connect": {},
                "captive_portal": {},
                "description": {},
                "disable_auto_fallback": {},
                "dns_search_suffixes": {"fields": {"description": {"kept": True}, "suffix": {}}},
                "enable_device_credential_authentication": {},
                "enable_netbt": {},
                "exclude": {"unordered": True, "fields": {"address": {}, "description": {}, "host": {}}},
                "exclude_office_ips": {},
                "global_acceleration": {
                    "fields": {
                        "allow_manual_override": {},
                        "api_endpoints": {},
                        "autoswitch": {},
                        "enabled": {},
                        "masque_endpoints": {},
                        "wireguard_endpoints": {},
                    }
                },
                "include": {"unordered": True, "fields": {"address": {}, "description": {}, "host": {}}},
                "lan_allow_minutes": {"hidden": True},
                "lan_allow_subnet_size": {"hidden": True},
                "register_interface_ip_with_dns": {},
                "sccm_vpn_boundary_support": {},
                "service_mode_v2": {"fields": {"mode": {}, "port": {}}},
                "speed_test_settings": {"map": True, "hidden": True},
                "support_url": {},
                "switch_locked": {},
                "tunnel_protocol": {},
                "uninstall_protection": {},
                "virtual_networks": {"fields": {"allowed": {}, "default": {}}},
            },
            "create": ["PATCH", "/accounts/{account_id}/devices/policy"],
            "read": ["GET", "/accounts/{account_id}/devices/policy"],
            "update": ["PATCH", "/accounts/{account_id}/devices/policy"],
            "defaults": {
                "allow_mode_switch": False,
                "allow_updates": False,
                "allowed_to_leave": True,
                "auto_connect": 0,
                "captive_portal": 180,
                "disable_auto_fallback": False,
                "enable_device_credential_authentication": False,
                "enable_netbt": False,
                "exclude_office_ips": False,
                "register_interface_ip_with_dns": True,
                "sccm_vpn_boundary_support": False,
                "switch_locked": False,
                "uninstall_protection": False,
            },
        }
    },
    "zero_trust_device_default_profile_certificates": {
        "definition": {
            "name": "zero_trust_device_default_profile_certificates",
            "fields": {"enabled": {}},
            "create": ["PATCH", "/zones/{zone_id}/devices/policy/certificates"],
            "read": ["GET", "/zones/{zone_id}/devices/policy/certificates"],
            "update": ["PATCH", "/zones/{zone_id}/devices/policy/certificates"],
            "required": ["enabled"],
        }
    },
    "zero_trust_device_default_profile_local_domain_fallback": {
        "definition": {
            "name": "zero_trust_device_default_profile_local_domain_fallback",
            "fields": {"domains": {"unordered": True, "fields": {"description": {}, "dns_server": {}, "suffix": {}}}},
            "create": ["PUT", "/accounts/{account_id}/devices/policy/fallback_domains"],
            "read": ["GET", "/accounts/{account_id}/devices/policy/fallback_domains"],
            "update": ["PUT", "/accounts/{account_id}/devices/policy/fallback_domains"],
            "required": ["domains"],
            "whole": "domains",
        }
    },
    "zero_trust_device_deployment_groups": {
        "definition": {
            "name": "zero_trust_device_deployment_groups",
            "fields": {
                "name": {},
                "policy_ids": {"unordered": True, "ref": "device_profile"},
                "version_config": {"unordered": True, "fields": {"target_environment": {}, "version": {}}},
            },
            "create": ["POST", "/accounts/{account_id}/devices/deployment-groups"],
            "read": ["GET", "/accounts/{account_id}/devices/deployment-groups/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/devices/deployment-groups/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/devices/deployment-groups/{id}"],
            "list": "/accounts/{account_id}/devices/deployment-groups",
            "match": ["name"],
            "required": ["name", "version_config"],
            "targets": {
                "device_profile": {
                    "label": "device profile",
                    "list": "/accounts/{account_id}/devices/policies",
                    "name": "name",
                    "id": "policy_id",
                }
            },
        }
    },
    "zero_trust_device_ip_profile": {
        "definition": {
            "name": "zero_trust_device_ip_profile",
            "fields": {
                "description": {},
                "enabled": {},
                "match": {},
                "name": {},
                "precedence": {},
                "subnet_id": {"ref": "device_subnet"},
            },
            "create": ["POST", "/accounts/{account_id}/devices/ip-profiles"],
            "read": ["GET", "/accounts/{account_id}/devices/ip-profiles/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/devices/ip-profiles/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/devices/ip-profiles/{id}"],
            "list": "/accounts/{account_id}/devices/ip-profiles",
            "match": ["name"],
            "required": ["match", "name", "precedence", "subnet_id"],
            "defaults": {"enabled": True},
            "targets": {
                "device_subnet": {
                    "label": "address range",
                    "list": "/accounts/{account_id}/zerotrust/subnets",
                    "name": "name",
                    "id": "id",
                    "list_query": {"is_deleted": False},
                    "dead": {"deleted_at": ["*"]},
                }
            },
        }
    },
    "zero_trust_device_managed_networks": {
        "definition": {
            "name": "zero_trust_device_managed_networks",
            "fields": {
                "config": {"fields": {"sha256": {"nocase": True}, "tls_sockaddr": {}}},
                "name": {},
                "type": {"nocase": True},
            },
            "create": ["POST", "/accounts/{account_id}/devices/networks"],
            "read": ["GET", "/accounts/{account_id}/devices/networks/{id}"],
            "update": ["PUT", "/accounts/{account_id}/devices/networks/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/devices/networks/{id}"],
            "list": "/accounts/{account_id}/devices/networks",
            "id": "network_id",
            "match": ["name"],
            "required": ["config", "name", "type"],
            "missing": [2053],
        }
    },
    "zero_trust_device_posture_integration": {
        "definition": {
            "name": "zero_trust_device_posture_integration",
            "fields": {
                "config": {
                    "fields": {
                        "access_client_id": {"hidden": True},
                        "access_client_secret": {"secret": True},
                        "api_url": {},
                        "auth_url": {},
                        "client_id": {},
                        "client_key": {"secret": True},
                        "client_secret": {"secret": True},
                        "customer_id": {"hidden": True},
                    }
                },
                "interval": {"duration": True},
                "name": {},
                "type": {"nocase": True},
            },
            "create": ["POST", "/accounts/{account_id}/devices/posture/integration"],
            "read": ["GET", "/accounts/{account_id}/devices/posture/integration/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/devices/posture/integration/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/devices/posture/integration/{id}"],
            "list": "/accounts/{account_id}/devices/posture/integration",
            "match": ["name"],
            "required": ["config", "interval", "name", "type"],
        }
    },
    "zero_trust_device_posture_rule": {
        "definition": {
            "name": "zero_trust_device_posture_rule",
            "fields": {
                "description": {},
                "expiration": {},
                "input": {
                    "fields": {
                        "active_threats": {},
                        "auth_state": {"nocase": True},
                        "certificate_id": {},
                        "check_disks": {"wire": "checkDisks", "unordered": True},
                        "check_private_key": {},
                        "cn": {},
                        "compliance_status": {"nocase": True},
                        "connection_id": {"ref": "posture_integration"},
                        "count_operator": {"wire": "countOperator", "nocase": True},
                        "domain": {},
                        "eid_last_seen": {},
                        "enabled": {},
                        "exists": {},
                        "extended_key_usage": {"unordered": True, "nocase": True},
                        "id": {"ref": "gateway_list"},
                        "infected": {},
                        "is_active": {},
                        "issue_count": {},
                        "last_seen": {},
                        "locations": {"fields": {"paths": {}, "trust_stores": {"nocase": True}}},
                        "network_status": {"nocase": True},
                        "operating_system": {"hidden": True, "nocase": True},
                        "operational_state": {"nocase": True},
                        "operator": {"nocase": True},
                        "os": {},
                        "os_distro_name": {},
                        "os_distro_revision": {},
                        "os_version_extra": {},
                        "overall": {},
                        "path": {},
                        "require_all": {"wire": "requireAll"},
                        "risk_level": {"nocase": True},
                        "score": {},
                        "score_operator": {"wire": "scoreOperator", "nocase": True},
                        "sensor_config": {},
                        "sha256": {},
                        "state": {"nocase": True},
                        "subject_alternative_names": {},
                        "thumbprint": {},
                        "total_score": {},
                        "update_window_days": {},
                        "version": {},
                        "version_operator": {"wire": "versionOperator", "hidden": True, "nocase": True},
                    }
                },
                "match": {"unordered": True, "fields": {"platform": {"nocase": True}}},
                "name": {},
                "schedule": {},
                "type": {"nocase": True},
            },
            "create": ["POST", "/accounts/{account_id}/devices/posture"],
            "read": ["GET", "/accounts/{account_id}/devices/posture/{id}"],
            "update": ["PUT", "/accounts/{account_id}/devices/posture/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/devices/posture/{id}"],
            "list": "/accounts/{account_id}/devices/posture",
            "match": ["name"],
            "required": ["name", "type"],
            "targets": {
                "gateway_list": {
                    "label": "list",
                    "list": "/accounts/{account_id}/gateway/lists",
                    "name": "name",
                    "id": "id",
                },
                "posture_integration": {
                    "label": "posture integration",
                    "list": "/accounts/{account_id}/devices/posture/integration",
                    "name": "name",
                    "id": "id",
                },
            },
        },
        "handler": zero_trust.PostureRule,
    },
    "zero_trust_device_settings": {
        "definition": {
            "name": "zero_trust_device_settings",
            "fields": {
                "disable_for_time": {},
                "external_emergency_signal_enabled": {},
                "external_emergency_signal_fingerprint": {},
                "external_emergency_signal_interval": {"duration": True},
                "external_emergency_signal_url": {},
                "gateway_proxy_enabled": {},
                "gateway_udp_proxy_enabled": {},
                "root_certificate_installation_enabled": {},
                "use_zt_virtual_ip": {},
            },
            "create": ["PUT", "/accounts/{account_id}/devices/settings"],
            "read": ["GET", "/accounts/{account_id}/devices/settings"],
            "update": ["PUT", "/accounts/{account_id}/devices/settings"],
        }
    },
    "zero_trust_device_subnet": {
        "definition": {
            "name": "zero_trust_device_subnet",
            "fields": {"comment": {}, "is_default_network": {}, "name": {}, "network": {}},
            "create": ["POST", "/accounts/{account_id}/zerotrust/subnets/warp"],
            "read": ["GET", "/accounts/{account_id}/zerotrust/subnets/warp/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/zerotrust/subnets/warp/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/zerotrust/subnets/warp/{id}"],
            "list": "/accounts/{account_id}/zerotrust/subnets",
            "match": ["name"],
            "required": ["name", "network"],
            "immutable": ["network"],
            "defaults": {"is_default_network": False},
            "dead": {"deleted_at": ["*"]},
            "list_query": {"is_deleted": False},
        },
        "only": {"subnet_type": ["warp"]},
    },
    "zero_trust_dex_rule": {
        "definition": {
            "name": "zero_trust_dex_rule",
            "fields": {"description": {}, "match": {}, "name": {}},
            "create": ["POST", "/accounts/{account_id}/dex/rules"],
            "read": ["GET", "/accounts/{account_id}/dex/rules/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/dex/rules/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/dex/rules/{id}"],
            "list": "/accounts/{account_id}/dex/rules",
            "match": ["name"],
            "required": ["match", "name"],
        }
    },
    "zero_trust_dex_test": {
        "definition": {
            "name": "zero_trust_dex_test",
            "fields": {
                "data": {"fields": {"host": {}, "kind": {}, "method": {}}},
                "description": {},
                "enabled": {},
                "interval": {"duration": True},
                "name": {},
                "target_policies": {"unordered": True, "fields": {"id": {"ref": "dex_rule"}}},
            },
            "create": ["POST", "/accounts/{account_id}/dex/devices/dex_tests"],
            "read": ["GET", "/accounts/{account_id}/dex/devices/dex_tests/{id}"],
            "update": ["PUT", "/accounts/{account_id}/dex/devices/dex_tests/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/dex/devices/dex_tests/{id}"],
            "list": "/accounts/{account_id}/dex/devices/dex_tests",
            "id": "test_id",
            "match": ["name"],
            "required": ["data", "enabled", "interval", "name"],
            "targets": {
                "dex_rule": {
                    "label": "DEX rule",
                    "list": "/accounts/{account_id}/dex/rules",
                    "name": "name",
                    "id": "id",
                }
            },
        },
        "handler": zero_trust.DexTest,
    },
    "zero_trust_dlp_custom_entry": {
        "definition": {
            "name": "zero_trust_dlp_custom_entry",
            "fields": {
                "description": {},
                "enabled": {},
                "name": {},
                "pattern": {"fields": {"regex": {}, "validation": {"nocase": True}}},
                "profile_id": {"hidden": True, "ref": "dlp_profile"},
                "validator_ids": {"unordered": True, "ref": "word_check"},
            },
            "create": ["POST", "/accounts/{account_id}/dlp/entries"],
            "read": ["GET", "/accounts/{account_id}/dlp/entries/{id}"],
            "update": ["PUT", "/accounts/{account_id}/dlp/entries/custom/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/dlp/entries/{id}"],
            "list": "/accounts/{account_id}/dlp/entries",
            "match": ["name"],
            "required": ["enabled", "name", "pattern"],
            "immutable": ["profile_id"],
            "targets": {
                "dlp_profile": {
                    "label": "DLP profile",
                    "list": "/accounts/{account_id}/dlp/profiles",
                    "name": "name",
                    "id": "id",
                    "list_query": {"all": True},
                },
                "word_check": {
                    "label": "DLP word check",
                    "list": "/accounts/{account_id}/dlp/validators/proximity_words",
                    "name": "name",
                    "id": "id",
                },
            },
        },
        "only": {"type": ["custom"]},
    },
    "zero_trust_dlp_custom_profile": {
        "definition": {
            "name": "zero_trust_dlp_custom_profile",
            "fields": {
                "ai_context_enabled": {},
                "allowed_match_count": {},
                "confidence_threshold": {},
                "data_classes": {"unordered": True, "ref": "data_class"},
                "data_tags": {"unordered": True},
                "description": {},
                "name": {},
                "ocr_enabled": {},
                "sensitivity_levels": {
                    "unordered": True,
                    "fields": {"group_id": {"ref": "sensitivity_group"}, "level_id": {"ref": "sensitivity_level"}},
                },
                "shared_entries": {
                    "unordered": True,
                    "fields": {"enabled": {}, "entry_id": {"ref": "dlp_entry"}, "entry_type": {"nocase": True}},
                },
            },
            "create": ["POST", "/accounts/{account_id}/dlp/profiles/custom"],
            "read": ["GET", "/accounts/{account_id}/dlp/profiles/custom/{id}"],
            "update": ["PUT", "/accounts/{account_id}/dlp/profiles/custom/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/dlp/profiles/custom/{id}"],
            "list": "/accounts/{account_id}/dlp/profiles",
            "match": ["name"],
            "required": ["name"],
            "defaults": {
                "ai_context_enabled": False,
                "allowed_match_count": 0,
                "confidence_threshold": "low",
                "ocr_enabled": False,
            },
            "targets": {
                "data_class": {
                    "label": "data class",
                    "list": "/accounts/{account_id}/dlp/data_classes",
                    "name": "name",
                    "id": "id",
                },
                "dlp_entry": {
                    "label": "DLP detection",
                    "list": "/accounts/{account_id}/dlp/entries",
                    "name": "name",
                    "id": "id",
                },
                "sensitivity_group": {
                    "label": "sensitivity schema",
                    "list": "/accounts/{account_id}/dlp/sensitivity_groups",
                    "name": "name",
                    "id": "id",
                },
                "sensitivity_level": {
                    "label": "sensitivity level",
                    "list": "/accounts/{account_id}/dlp/sensitivity_groups/{group_id}/levels",
                    "name": "name",
                    "id": "id",
                },
            },
        },
        "handler": data_protection.CustomProfile,
        "only": {"type": ["custom"]},
    },
    "zero_trust_dlp_data_class": {
        "definition": {
            "name": "zero_trust_dlp_data_class",
            "fields": {
                "data_tags": {"unordered": True},
                "description": {},
                "expression": {},
                "name": {},
                "sensitivity_levels": {
                    "unordered": True,
                    "fields": {"group_id": {"ref": "sensitivity_group"}, "level_id": {"ref": "sensitivity_level"}},
                },
            },
            "create": ["POST", "/accounts/{account_id}/dlp/data_classes"],
            "read": ["GET", "/accounts/{account_id}/dlp/data_classes/{id}"],
            "update": ["PUT", "/accounts/{account_id}/dlp/data_classes/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/dlp/data_classes/{id}"],
            "list": "/accounts/{account_id}/dlp/data_classes",
            "match": ["name"],
            "required": ["data_tags", "expression", "name", "sensitivity_levels"],
            "targets": {
                "sensitivity_group": {
                    "label": "sensitivity schema",
                    "list": "/accounts/{account_id}/dlp/sensitivity_groups",
                    "name": "name",
                    "id": "id",
                },
                "sensitivity_level": {
                    "label": "sensitivity level",
                    "list": "/accounts/{account_id}/dlp/sensitivity_groups/{group_id}/levels",
                    "name": "name",
                    "id": "id",
                },
            },
        }
    },
    "zero_trust_dlp_data_tag": {
        "definition": {
            "name": "zero_trust_dlp_data_tag",
            "fields": {"description": {}, "name": {}},
            "create": ["POST", "/accounts/{account_id}/dlp/data_tag_categories/{category_id}/data_tags"],
            "read": ["GET", "/accounts/{account_id}/dlp/data_tag_categories/{category_id}/data_tags/{id}"],
            "update": ["PUT", "/accounts/{account_id}/dlp/data_tag_categories/{category_id}/data_tags/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/dlp/data_tag_categories/{category_id}/data_tags/{id}"],
            "list": "/accounts/{account_id}/dlp/data_tag_categories/{category_id}/data_tags",
            "match": ["name"],
            "required": ["name"],
            "path_refs": {"category_id": "data_tag_category"},
            "targets": {
                "data_tag_category": {
                    "label": "data tag group",
                    "list": "/accounts/{account_id}/dlp/data_tag_categories",
                    "name": "name",
                    "id": "id",
                }
            },
        }
    },
    "zero_trust_dlp_data_tag_category": {
        "definition": {
            "name": "zero_trust_dlp_data_tag_category",
            "fields": {"description": {}, "name": {}},
            "create": ["POST", "/accounts/{account_id}/dlp/data_tag_categories"],
            "read": ["GET", "/accounts/{account_id}/dlp/data_tag_categories/{id}"],
            "update": ["PUT", "/accounts/{account_id}/dlp/data_tag_categories/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/dlp/data_tag_categories/{id}"],
            "list": "/accounts/{account_id}/dlp/data_tag_categories",
            "match": ["name"],
            "required": ["name"],
        }
    },
    "zero_trust_dlp_dataset": {
        "definition": {
            "name": "zero_trust_dlp_dataset",
            "fields": {"case_sensitive": {}, "description": {}, "encoding_version": {}, "name": {}, "secret": {}},
            "create": ["POST", "/accounts/{account_id}/dlp/datasets"],
            "read": ["GET", "/accounts/{account_id}/dlp/datasets/{id}"],
            "update": ["PUT", "/accounts/{account_id}/dlp/datasets/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/dlp/datasets/{id}"],
            "list": "/accounts/{account_id}/dlp/datasets",
            "match": ["name"],
            "required": ["name"],
            "immutable": ["encoding_version", "secret"],
        }
    },
    "zero_trust_dlp_integration_entry": {
        "definition": {
            "name": "zero_trust_dlp_integration_entry",
            "fields": {"enabled": {}},
            "create": ["PUT", "/accounts/{account_id}/dlp/entries/integration/{entry_id}"],
            "read": ["GET", "/accounts/{account_id}/dlp/entries/{entry_id}"],
            "update": ["PUT", "/accounts/{account_id}/dlp/entries/integration/{entry_id}"],
            "list": "/accounts/{account_id}/dlp/entries",
            "required": ["enabled"],
        },
        "handler": data_protection.BuiltIn,
        "only": {"type": ["integration"], "enabled": [True]},
    },
    "zero_trust_dlp_predefined_entry": {
        "definition": {
            "name": "zero_trust_dlp_predefined_entry",
            "fields": {"enabled": {}},
            "create": ["PUT", "/accounts/{account_id}/dlp/entries/predefined/{entry_id}"],
            "read": ["GET", "/accounts/{account_id}/dlp/entries/{entry_id}"],
            "update": ["PUT", "/accounts/{account_id}/dlp/entries/predefined/{entry_id}"],
            "list": "/accounts/{account_id}/dlp/entries",
            "required": ["enabled"],
        },
        "handler": data_protection.BuiltIn,
        "only": {"type": ["predefined"], "enabled": [True]},
    },
    "zero_trust_dlp_predefined_profile": {
        "definition": {
            "name": "zero_trust_dlp_predefined_profile",
            "fields": {
                "ai_context_enabled": {},
                "allowed_match_count": {},
                "confidence_threshold": {},
                "enabled_entries": {"unordered": True},
                "ocr_enabled": {},
            },
            "create": ["PUT", "/accounts/{account_id}/dlp/profiles/predefined/{profile_id}/config"],
            "read": ["GET", "/accounts/{account_id}/dlp/profiles/predefined/{profile_id}/config"],
            "update": ["PUT", "/accounts/{account_id}/dlp/profiles/predefined/{profile_id}/config"],
            "list": "/accounts/{account_id}/dlp/profiles",
            "defaults": {
                "ai_context_enabled": False,
                "allowed_match_count": 0,
                "confidence_threshold": "low",
                "ocr_enabled": False,
            },
            "list_query": {"all": True},
        },
        "handler": data_protection.PredefinedProfile,
        "only": {"type": ["predefined"]},
    },
    "zero_trust_dlp_proximity_validator": {
        "definition": {
            "name": "zero_trust_dlp_proximity_validator",
            "fields": {"name": {}, "words": {"unordered": True, "fields": {"weight": {"nocase": True}, "word": {}}}},
            "create": ["POST", "/accounts/{account_id}/dlp/validators/proximity_words"],
            "read": ["GET", "/accounts/{account_id}/dlp/validators/proximity_words/{id}"],
            "update": ["PUT", "/accounts/{account_id}/dlp/validators/proximity_words/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/dlp/validators/proximity_words/{id}"],
            "list": "/accounts/{account_id}/dlp/validators/proximity_words",
            "match": ["name"],
            "required": ["name", "words"],
        }
    },
    "zero_trust_dlp_sensitivity_group": {
        "definition": {
            "name": "zero_trust_dlp_sensitivity_group",
            "fields": {"description": {}, "name": {}},
            "create": ["POST", "/accounts/{account_id}/dlp/sensitivity_groups"],
            "read": ["GET", "/accounts/{account_id}/dlp/sensitivity_groups/{id}"],
            "update": ["PUT", "/accounts/{account_id}/dlp/sensitivity_groups/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/dlp/sensitivity_groups/{id}"],
            "list": "/accounts/{account_id}/dlp/sensitivity_groups",
            "match": ["name"],
            "required": ["name"],
        }
    },
    "zero_trust_dlp_sensitivity_level": {
        "definition": {
            "name": "zero_trust_dlp_sensitivity_level",
            "fields": {"description": {}, "name": {}},
            "create": ["POST", "/accounts/{account_id}/dlp/sensitivity_groups/{sensitivity_group_id}/levels"],
            "read": ["GET", "/accounts/{account_id}/dlp/sensitivity_groups/{sensitivity_group_id}/levels/{id}"],
            "update": ["PUT", "/accounts/{account_id}/dlp/sensitivity_groups/{sensitivity_group_id}/levels/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/dlp/sensitivity_groups/{sensitivity_group_id}/levels/{id}"],
            "list": "/accounts/{account_id}/dlp/sensitivity_groups/{sensitivity_group_id}/levels",
            "match": ["name"],
            "required": ["name"],
            "path_refs": {"sensitivity_group_id": "sensitivity_group"},
            "targets": {
                "sensitivity_group": {
                    "label": "sensitivity schema",
                    "list": "/accounts/{account_id}/dlp/sensitivity_groups",
                    "name": "name",
                    "id": "id",
                }
            },
        }
    },
    "zero_trust_dlp_sensitivity_level_order": {
        "definition": {
            "name": "zero_trust_dlp_sensitivity_level_order",
            "fields": {"level_ids": {"ref": "ordered_level"}},
            "create": ["PUT", "/accounts/{account_id}/dlp/sensitivity_groups/{sensitivity_group_id}/level_order"],
            "read": ["GET", "/accounts/{account_id}/dlp/sensitivity_groups/{sensitivity_group_id}/level_order"],
            "update": ["PUT", "/accounts/{account_id}/dlp/sensitivity_groups/{sensitivity_group_id}/level_order"],
            "required": ["level_ids"],
            "path_refs": {"sensitivity_group_id": "sensitivity_group"},
            "targets": {
                "ordered_level": {
                    "label": "sensitivity level",
                    "list": "/accounts/{account_id}/dlp/sensitivity_groups/{sensitivity_group_id}/levels",
                    "name": "name",
                    "id": "id",
                },
                "sensitivity_group": {
                    "label": "sensitivity schema",
                    "list": "/accounts/{account_id}/dlp/sensitivity_groups",
                    "name": "name",
                    "id": "id",
                },
            },
        }
    },
    "zero_trust_dlp_settings": {
        "definition": {
            "name": "zero_trust_dlp_settings",
            "fields": {
                "ai_context_analysis": {},
                "ocr": {},
                "payload_logging": {"fields": {"masking_level": {"nocase": True}, "public_key": {}}},
            },
            "create": ["PUT", "/accounts/{account_id}/dlp/settings"],
            "read": ["GET", "/accounts/{account_id}/dlp/settings"],
            "update": ["PUT", "/accounts/{account_id}/dlp/settings"],
            "defaults": {"ai_context_analysis": False, "ocr": False},
        }
    },
    "zero_trust_dns_location": {
        "definition": {
            "name": "zero_trust_dns_location",
            "fields": {
                "client_default": {},
                "dns64_enabled": {},
                "dns_destination_ips_id": {"hidden": True},
                "ecs_support": {},
                "endpoints": {
                    "fields": {
                        "doh": {
                            "fields": {
                                "enabled": {},
                                "networks": {"unordered": True, "fields": {"network": {}}},
                                "require_token": {},
                            }
                        },
                        "dot": {"fields": {"enabled": {}, "networks": {"unordered": True, "fields": {"network": {}}}}},
                        "ipv4": {"fields": {"enabled": {}}},
                        "ipv6": {"fields": {"enabled": {}, "networks": {"unordered": True, "fields": {"network": {}}}}},
                    }
                },
                "max_ttl": {"fields": {"mode": {"nocase": True}, "ttl_secs": {}}},
                "name": {},
                "networks": {"unordered": True, "fields": {"network": {}}},
            },
            "create": ["POST", "/accounts/{account_id}/gateway/locations"],
            "read": ["GET", "/accounts/{account_id}/gateway/locations/{id}"],
            "update": ["PUT", "/accounts/{account_id}/gateway/locations/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/gateway/locations/{id}"],
            "list": "/accounts/{account_id}/gateway/locations",
            "match": ["name"],
            "required": ["name"],
            "defaults": {"client_default": False, "dns64_enabled": False, "ecs_support": False},
            "missing": [1103],
        }
    },
    "zero_trust_gateway_certificate": {
        "definition": {
            "name": "zero_trust_gateway_certificate",
            "fields": {"region": {"hidden": True}, "validity_period_days": {"hidden": True}},
            "create": ["POST", "/accounts/{account_id}/gateway/certificates"],
            "read": ["GET", "/accounts/{account_id}/gateway/certificates/{id}"],
            "update": ["POST", "/accounts/{account_id}/gateway/certificates/{id}/activate"],
            "delete": ["DELETE", "/accounts/{account_id}/gateway/certificates/{id}"],
            "list": "/accounts/{account_id}/gateway/certificates",
        },
        "handler": zero_trust.GatewayCertificate,
    },
    "zero_trust_gateway_logging": {
        "definition": {
            "name": "zero_trust_gateway_logging",
            "fields": {
                "redact_pii": {},
                "settings_by_rule_type": {
                    "fields": {
                        "dns": {"fields": {"log_all": {}, "log_blocks": {}}},
                        "http": {"fields": {"log_all": {}, "log_blocks": {}}},
                        "l4": {"fields": {"log_all": {}, "log_blocks": {}}},
                    }
                },
            },
            "create": ["PUT", "/accounts/{account_id}/gateway/logging"],
            "read": ["GET", "/accounts/{account_id}/gateway/logging"],
            "update": ["PUT", "/accounts/{account_id}/gateway/logging"],
            "defaults": {"redact_pii": False},
        }
    },
    "zero_trust_gateway_pacfile": {
        "definition": {
            "name": "zero_trust_gateway_pacfile",
            "fields": {"contents": {}, "description": {}, "name": {}, "slug": {}},
            "create": ["POST", "/accounts/{account_id}/gateway/pacfiles"],
            "read": ["GET", "/accounts/{account_id}/gateway/pacfiles/{id}"],
            "update": ["PUT", "/accounts/{account_id}/gateway/pacfiles/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/gateway/pacfiles/{id}"],
            "list": "/accounts/{account_id}/gateway/pacfiles",
            "match": ["name"],
            "required": ["contents", "name"],
            "immutable": ["slug"],
        }
    },
    "zero_trust_gateway_policy": {
        "definition": {
            "name": "zero_trust_gateway_policy",
            "fields": {
                "action": {"nocase": True},
                "description": {},
                "device_posture": {},
                "enabled": {},
                "expiration": {"fields": {"duration": {}, "expires_at": {}}},
                "filters": {"unordered": True, "nocase": True},
                "identity": {},
                "name": {},
                "precedence": {},
                "rule_settings": {
                    "fields": {
                        "add_headers": {"map": True},
                        "allow_child_bypass": {},
                        "biso_admin_controls": {
                            "fields": {
                                "copy": {"nocase": True},
                                "dcp": {},
                                "dd": {},
                                "dk": {},
                                "download": {"nocase": True},
                                "dp": {},
                                "du": {},
                                "keyboard": {"nocase": True},
                                "paste": {"nocase": True},
                                "printing": {"nocase": True},
                                "upload": {"nocase": True},
                                "version": {"nocase": True},
                                "wm_id": {},
                            }
                        },
                        "block_page": {"fields": {"include_context": {}, "target_uri": {}}},
                        "block_page_enabled": {},
                        "block_reason": {},
                        "bypass_parent_rule": {},
                        "check_session": {"fields": {"duration": {"duration": True}, "enforce": {}}},
                        "delete_headers": {},
                        "dns_resolvers": {
                            "fields": {
                                "ipv4": {
                                    "fields": {
                                        "ip": {},
                                        "port": {},
                                        "route_through_private_network": {},
                                        "vnet_id": {"ref": "virtual_network"},
                                    }
                                },
                                "ipv6": {
                                    "fields": {
                                        "ip": {},
                                        "port": {},
                                        "route_through_private_network": {},
                                        "vnet_id": {"ref": "virtual_network"},
                                    }
                                },
                            }
                        },
                        "egress": {"fields": {"ipv4": {}, "ipv4_fallback": {}, "ipv6": {}}},
                        "forensic_copy": {"fields": {"enabled": {}}},
                        "forward": {"fields": {"worker_id": {}}},
                        "ignore_cname_category_matches": {},
                        "insecure_disable_dnssec_validation": {},
                        "ip_categories": {},
                        "ip_indicator_feeds": {},
                        "l4override": {"fields": {"ip": {}, "port": {}}},
                        "notification_settings": {
                            "fields": {"enabled": {}, "include_context": {}, "msg": {}, "support_url": {}}
                        },
                        "override_host": {},
                        "override_ips": {},
                        "payload_log": {"fields": {"enabled": {}}},
                        "quarantine": {"fields": {"file_types": {"unordered": True, "nocase": True}}},
                        "redirect": {
                            "fields": {"include_context": {}, "preserve_path_and_query": {}, "target_uri": {}}
                        },
                        "resolve_dns_internally": {
                            "fields": {"fallback": {"nocase": True}, "view_id": {"ref": "dns_view"}}
                        },
                        "resolve_dns_through_cloudflare": {},
                        "set_headers": {"map": True},
                        "untrusted_cert": {"fields": {"action": {"nocase": True}}},
                    }
                },
                "schedule": {
                    "fields": {
                        "fri": {},
                        "mon": {},
                        "sat": {},
                        "sun": {},
                        "thu": {},
                        "time_zone": {},
                        "tue": {},
                        "wed": {},
                    }
                },
                "traffic": {},
            },
            "create": ["POST", "/accounts/{account_id}/gateway/rules"],
            "read": ["GET", "/accounts/{account_id}/gateway/rules/{id}"],
            "update": ["PUT", "/accounts/{account_id}/gateway/rules/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/gateway/rules/{id}"],
            "list": "/accounts/{account_id}/gateway/rules",
            "match": ["name"],
            "required": ["action", "name"],
            "defaults": {"enabled": False},
            "dead": {"deleted_at": ["*"]},
            "targets": {
                "dns_view": {
                    "label": "internal DNS view",
                    "list": "/accounts/{account_id}/dns_settings/views",
                    "name": "name",
                    "id": "id",
                },
                "virtual_network": {
                    "label": "virtual network",
                    "list": "/accounts/{account_id}/teamnet/virtual_networks",
                    "name": "name",
                    "id": "id",
                    "list_query": {"is_deleted": False},
                    "dead": {"deleted_at": ["*"]},
                },
            },
        }
    },
    "zero_trust_gateway_proxy_endpoint": {
        "definition": {
            "name": "zero_trust_gateway_proxy_endpoint",
            "fields": {"ips": {"unordered": True}, "kind": {"nocase": True}, "name": {}},
            "create": ["POST", "/accounts/{account_id}/gateway/proxy_endpoints"],
            "read": ["GET", "/accounts/{account_id}/gateway/proxy_endpoints/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/gateway/proxy_endpoints/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/gateway/proxy_endpoints/{id}"],
            "list": "/accounts/{account_id}/gateway/proxy_endpoints",
            "match": ["name"],
            "required": ["name"],
            "immutable": ["kind"],
            "missing": [2002],
        }
    },
    "zero_trust_gateway_settings": {
        "definition": {
            "name": "zero_trust_gateway_settings",
            "fields": {
                "settings": {
                    "fields": {
                        "activity_log": {"fields": {"enabled": {}}},
                        "antivirus": {
                            "fields": {
                                "enabled_download_phase": {},
                                "enabled_upload_phase": {},
                                "fail_closed": {},
                                "notification_settings": {
                                    "fields": {"enabled": {}, "include_context": {}, "msg": {}, "support_url": {}}
                                },
                            }
                        },
                        "block_page": {
                            "fields": {
                                "background_color": {},
                                "enabled": {},
                                "footer_text": {},
                                "header_text": {},
                                "include_context": {},
                                "logo_path": {},
                                "mailto_address": {},
                                "mailto_subject": {},
                                "mode": {"nocase": True},
                                "name": {},
                                "suppress_footer": {},
                                "target_uri": {},
                            }
                        },
                        "body_scanning": {"fields": {"inspection_mode": {"nocase": True}}},
                        "browser_isolation": {
                            "fields": {"non_identity_enabled": {}, "url_browser_isolation_enabled": {}}
                        },
                        "certificate": {"fields": {"id": {}}},
                        "custom_certificate": {"fields": {"enabled": {}, "id": {}}},
                        "extended_email_matching": {"fields": {"enabled": {}}},
                        "fips": {"fields": {"tls": {}}},
                        "host_selector": {"fields": {"enabled": {}}},
                        "inspection": {"fields": {"mode": {"nocase": True}}},
                        "max_ttl_secs": {},
                        "protocol_detection": {"fields": {"enabled": {}}},
                        "regions": {
                            "map": True,
                            "fields": {
                                "certificate": {"fields": {"id": {}}},
                                "tls_decrypt": {"fields": {"enabled": {}}},
                            },
                        },
                        "sandbox": {"fields": {"enabled": {}, "fallback_action": {"nocase": True}}},
                        "tls_decrypt": {"fields": {"enabled": {}}},
                    }
                }
            },
            "create": ["PUT", "/accounts/{account_id}/gateway/configuration"],
            "read": ["GET", "/accounts/{account_id}/gateway/configuration"],
            "update": ["PUT", "/accounts/{account_id}/gateway/configuration"],
            "required": ["settings"],
        }
    },
    "zero_trust_list": {
        "definition": {
            "name": "zero_trust_list",
            "fields": {
                "description": {},
                "items": {"unordered": True, "fields": {"description": {}, "value": {"nocase": True}}},
                "name": {},
                "type": {"nocase": True},
            },
            "create": ["POST", "/accounts/{account_id}/gateway/lists"],
            "read": ["GET", "/accounts/{account_id}/gateway/lists/{id}"],
            "update": ["PUT", "/accounts/{account_id}/gateway/lists/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/gateway/lists/{id}"],
            "list": "/accounts/{account_id}/gateway/lists",
            "match": ["name"],
            "required": ["name", "type"],
            "immutable": ["type"],
        },
        "handler": zero_trust.GatewayList,
    },
    "zero_trust_network_hostname_route": {
        "definition": {
            "name": "zero_trust_network_hostname_route",
            "fields": {"comment": {}, "hostname": {"nocase": True}, "tunnel_id": {"ref": "tunnel"}},
            "create": ["POST", "/accounts/{account_id}/zerotrust/routes/hostname"],
            "read": ["GET", "/accounts/{account_id}/zerotrust/routes/hostname/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/zerotrust/routes/hostname/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/zerotrust/routes/hostname/{id}"],
            "list": "/accounts/{account_id}/zerotrust/routes/hostname",
            "match": ["hostname"],
            "required": ["hostname", "tunnel_id"],
            "dead": {"deleted_at": ["*"]},
            "list_query": {"is_deleted": False},
            "targets": {
                "tunnel": {
                    "label": "tunnel",
                    "list": "/accounts/{account_id}/tunnels",
                    "name": "name",
                    "id": "id",
                    "list_query": {"is_deleted": False},
                    "dead": {"deleted_at": ["*"]},
                }
            },
        }
    },
    "zero_trust_organization": {
        "definition": {
            "name": "zero_trust_organization",
            "fields": {
                "allow_authenticate_via_warp": {},
                "auth_domain": {},
                "auto_redirect_to_identity": {},
                "custom_pages": {"fields": {"forbidden": {}, "identity_denied": {}}},
                "deny_unmatched_requests": {},
                "deny_unmatched_requests_exempted_zone_names": {"unordered": True},
                "disable_end_user_app_creation": {},
                "is_ui_read_only": {},
                "login_design": {
                    "fields": {
                        "background_color": {},
                        "footer_text": {},
                        "header_text": {},
                        "logo_path": {},
                        "text_color": {},
                    }
                },
                "mfa_config": {
                    "fields": {
                        "allowed_authenticators": {"unordered": True, "nocase": True},
                        "amr_matching_session_duration": {"duration": True},
                        "required_aaguids": {},
                        "session_duration": {"duration": True},
                    }
                },
                "mfa_configuration_allowed": {},
                "mfa_piv_key_requirements": {
                    "fields": {
                        "pin_policy": {"nocase": True},
                        "require_fips_device": {},
                        "ssh_key_size": {},
                        "ssh_key_type": {"nocase": True},
                        "touch_policy": {"nocase": True},
                    }
                },
                "mfa_required_for_all_apps": {},
                "name": {},
                "service_token_inactivity": {
                    "fields": {"action": {"nocase": True}, "enabled": {}, "inactivity_threshold_days": {}}
                },
                "session_duration": {"duration": True},
                "strict_service_token_auth": {},
                "ui_read_only_toggle_reason": {},
                "user_seat_expiration_inactive_time": {},
                "warp_auth_non_browser_401": {},
                "warp_auth_session_duration": {"duration": True},
            },
            "create": ["PUT", "/{scope}/access/organizations"],
            "read": ["GET", "/{scope}/access/organizations"],
            "update": ["PUT", "/{scope}/access/organizations"],
            "defaults": {
                "allow_authenticate_via_warp": False,
                "auto_redirect_to_identity": False,
                "disable_end_user_app_creation": False,
                "is_ui_read_only": False,
                "mfa_required_for_all_apps": False,
                "warp_auth_non_browser_401": False,
            },
        }
    },
    "zero_trust_organization_trust_settings": {
        "definition": {
            "name": "zero_trust_organization_trust_settings",
            "fields": {"grant_trust_to_all_accounts_in_org": {}, "trusting_accounts": {"unordered": True}},
            "create": ["PUT", "/accounts/{account_id}/access/organizations/trust_settings"],
            "read": ["GET", "/accounts/{account_id}/access/organizations/trust_settings"],
            "update": ["PUT", "/accounts/{account_id}/access/organizations/trust_settings"],
            "delete": ["DELETE", "/accounts/{account_id}/access/organizations/trust_settings"],
            "required": ["grant_trust_to_all_accounts_in_org"],
            "gone": {"grant_trust_to_all_accounts_in_org": [False]},
        }
    },
    "zero_trust_resource_library_application": {
        "definition": {
            "name": "zero_trust_resource_library_application",
            "fields": {
                "category_id": {},
                "hostnames": {"unordered": True},
                "human_id": {},
                "ip_subnets": {"unordered": True},
                "name": {},
                "port_protocols": {"unordered": True},
                "support_domains": {"unordered": True},
            },
            "create": ["POST", "/accounts/{account_id}/resource-library/applications"],
            "read": ["GET", "/accounts/{account_id}/resource-library/applications/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/resource-library/applications/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/resource-library/applications/{id}"],
            "list": "/accounts/{account_id}/resource-library/applications",
            "match": ["human_id"],
            "required": ["human_id", "name", "category_id"],
            "immutable": ["category_id", "human_id", "name"],
            "list_query": {"limit": 250},
        },
        "builtin": {"application_source": ["cloudflare"]},
    },
    "zero_trust_risk_behavior": {
        "definition": {
            "name": "zero_trust_risk_behavior",
            "fields": {
                "behaviors": {
                    "map": True,
                    "fields": {"enabled": {}, "points": {"kept": True}, "risk_level": {"nocase": True, "kept": True}},
                }
            },
            "create": ["PUT", "/accounts/{account_id}/zt_risk_scoring/behaviors"],
            "read": ["GET", "/accounts/{account_id}/zt_risk_scoring/behaviors"],
            "update": ["PUT", "/accounts/{account_id}/zt_risk_scoring/behaviors"],
            "required": ["behaviors"],
        },
        "handler": data_protection.RiskBehaviors,
    },
    "zero_trust_risk_scoring_integration": {
        "definition": {
            "name": "zero_trust_risk_scoring_integration",
            "fields": {
                "active": {},
                "integration_type": {"nocase": True},
                "reference_id": {"ref": "identity_provider"},
                "tenant_url": {},
            },
            "create": ["POST", "/accounts/{account_id}/zt_risk_scoring/integrations"],
            "read": ["GET", "/accounts/{account_id}/zt_risk_scoring/integrations/{id}"],
            "update": ["PUT", "/accounts/{account_id}/zt_risk_scoring/integrations/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/zt_risk_scoring/integrations/{id}"],
            "list": "/accounts/{account_id}/zt_risk_scoring/integrations",
            "match": ["integration_type", "tenant_url"],
            "required": ["integration_type", "tenant_url"],
            "immutable": ["integration_type"],
            "targets": {
                "identity_provider": {
                    "label": "identity provider",
                    "list": "/{scope}/access/identity_providers",
                    "name": "name",
                    "id": "id",
                }
            },
        }
    },
    "zero_trust_tunnel_cloudflared": {
        "definition": {
            "name": "zero_trust_tunnel_cloudflared",
            "fields": {"config_src": {"nocase": True}, "name": {}, "tunnel_secret": {"secret": True}},
            "create": ["POST", "/accounts/{account_id}/cfd_tunnel"],
            "read": ["GET", "/accounts/{account_id}/cfd_tunnel/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/cfd_tunnel/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/cfd_tunnel/{id}"],
            "list": "/accounts/{account_id}/cfd_tunnel",
            "match": ["name"],
            "query": {"name": "name"},
            "required": ["name"],
            "immutable": ["config_src"],
            "defaults": {"config_src": "cloudflare"},
            "dead": {"deleted_at": ["*"]},
            "list_query": {"is_deleted": False},
        },
        "handler": zero_trust.Tunnel,
    },
    "zero_trust_tunnel_cloudflared_config": {
        "definition": {
            "name": "zero_trust_tunnel_cloudflared_config",
            "fields": {
                "config": {
                    "fields": {
                        "ingress": {
                            "fields": {
                                "hostname": {"nocase": True},
                                "origin_request": {
                                    "wire": "originRequest",
                                    "fields": {
                                        "access": {
                                            "fields": {
                                                "aud_tag": {"wire": "audTag"},
                                                "required": {},
                                                "team_name": {"wire": "teamName"},
                                            }
                                        },
                                        "ca_pool": {"wire": "caPool"},
                                        "connect_timeout": {"wire": "connectTimeout"},
                                        "disable_chunked_encoding": {"wire": "disableChunkedEncoding"},
                                        "http2_origin": {"wire": "http2Origin"},
                                        "http_host_header": {"wire": "httpHostHeader"},
                                        "keep_alive_connections": {"wire": "keepAliveConnections"},
                                        "keep_alive_timeout": {"wire": "keepAliveTimeout"},
                                        "no_happy_eyeballs": {"wire": "noHappyEyeballs"},
                                        "no_tls_verify": {"wire": "noTLSVerify"},
                                        "origin_server_name": {"wire": "originServerName"},
                                        "proxy_type": {"wire": "proxyType"},
                                        "tcp_keep_alive": {"wire": "tcpKeepAlive"},
                                        "tls_timeout": {"wire": "tlsTimeout"},
                                        "match_sni_to_host": {"wire": "matchSNItoHost"},
                                    },
                                },
                                "path": {},
                                "service": {},
                            }
                        },
                        "origin_request": {
                            "wire": "originRequest",
                            "fields": {
                                "access": {
                                    "fields": {
                                        "aud_tag": {"wire": "audTag"},
                                        "required": {},
                                        "team_name": {"wire": "teamName"},
                                    }
                                },
                                "ca_pool": {"wire": "caPool"},
                                "connect_timeout": {"wire": "connectTimeout"},
                                "disable_chunked_encoding": {"wire": "disableChunkedEncoding"},
                                "http2_origin": {"wire": "http2Origin"},
                                "http_host_header": {"wire": "httpHostHeader"},
                                "keep_alive_connections": {"wire": "keepAliveConnections"},
                                "keep_alive_timeout": {"wire": "keepAliveTimeout"},
                                "no_happy_eyeballs": {"wire": "noHappyEyeballs"},
                                "no_tls_verify": {"wire": "noTLSVerify"},
                                "origin_server_name": {"wire": "originServerName"},
                                "proxy_type": {"wire": "proxyType"},
                                "tcp_keep_alive": {"wire": "tcpKeepAlive"},
                                "tls_timeout": {"wire": "tlsTimeout"},
                                "match_sni_to_host": {"wire": "matchSNItoHost"},
                            },
                        },
                    }
                }
            },
            "create": ["PUT", "/accounts/{account_id}/cfd_tunnel/{tunnel_id}/configurations"],
            "read": ["GET", "/accounts/{account_id}/cfd_tunnel/{tunnel_id}/configurations"],
            "update": ["PUT", "/accounts/{account_id}/cfd_tunnel/{tunnel_id}/configurations"],
            "path_refs": {"tunnel_id": "tunnel"},
            "targets": {
                "tunnel": {
                    "label": "tunnel",
                    "list": "/accounts/{account_id}/tunnels",
                    "name": "name",
                    "id": "id",
                    "list_query": {"is_deleted": False},
                    "dead": {"deleted_at": ["*"]},
                }
            },
        }
    },
    "zero_trust_tunnel_cloudflared_route": {
        "definition": {
            "name": "zero_trust_tunnel_cloudflared_route",
            "fields": {
                "comment": {},
                "network": {},
                "tunnel_id": {"ref": "tunnel"},
                "virtual_network_id": {"ref": "virtual_network"},
            },
            "create": ["POST", "/accounts/{account_id}/teamnet/routes"],
            "read": ["GET", "/accounts/{account_id}/teamnet/routes/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/teamnet/routes/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/teamnet/routes/{id}"],
            "list": "/accounts/{account_id}/teamnet/routes",
            "match": ["network", "virtual_network_id"],
            "required": ["network", "tunnel_id"],
            "dead": {"deleted_at": ["*"]},
            "list_query": {"is_deleted": False},
            "targets": {
                "tunnel": {
                    "label": "tunnel",
                    "list": "/accounts/{account_id}/tunnels",
                    "name": "name",
                    "id": "id",
                    "list_query": {"is_deleted": False},
                    "dead": {"deleted_at": ["*"]},
                },
                "virtual_network": {
                    "label": "virtual network",
                    "list": "/accounts/{account_id}/teamnet/virtual_networks",
                    "name": "name",
                    "id": "id",
                    "list_query": {"is_deleted": False},
                    "dead": {"deleted_at": ["*"]},
                },
            },
        }
    },
    "zero_trust_tunnel_cloudflared_virtual_network": {
        "definition": {
            "name": "zero_trust_tunnel_cloudflared_virtual_network",
            "fields": {"comment": {}, "is_default_network": {}, "name": {}},
            "create": ["POST", "/accounts/{account_id}/teamnet/virtual_networks"],
            "read": ["GET", "/accounts/{account_id}/teamnet/virtual_networks/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/teamnet/virtual_networks/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/teamnet/virtual_networks/{id}"],
            "list": "/accounts/{account_id}/teamnet/virtual_networks",
            "match": ["name"],
            "query": {"name": "name"},
            "required": ["name"],
            "defaults": {"is_default_network": False},
            "dead": {"deleted_at": ["*"]},
            "list_query": {"is_deleted": False},
        }
    },
    "zero_trust_tunnel_warp_connector": {
        "definition": {
            "name": "zero_trust_tunnel_warp_connector",
            "fields": {"ha": {"hidden": True}, "name": {}, "tunnel_secret": {"secret": True}},
            "create": ["POST", "/accounts/{account_id}/warp_connector"],
            "read": ["GET", "/accounts/{account_id}/warp_connector/{id}"],
            "update": ["PATCH", "/accounts/{account_id}/warp_connector/{id}"],
            "delete": ["DELETE", "/accounts/{account_id}/warp_connector/{id}"],
            "list": "/accounts/{account_id}/warp_connector",
            "match": ["name"],
            "query": {"name": "name"},
            "required": ["name"],
            "immutable": ["ha"],
            "dead": {"deleted_at": ["*"]},
            "list_query": {"is_deleted": False},
        },
        "handler": zero_trust.Tunnel,
    },
    "zero_trust_tunnel_warp_connector_config": {
        "definition": {
            "name": "zero_trust_tunnel_warp_connector_config",
            "fields": {
                "config": {"fields": {"fnr_id": {}, "vips": {"fields": {"address": {}}}}},
                "ha_mode": {"nocase": True},
            },
            "create": ["PUT", "/accounts/{account_id}/warp_connector/{tunnel_id}/configurations"],
            "read": ["GET", "/accounts/{account_id}/warp_connector/{tunnel_id}/configurations"],
            "update": ["PUT", "/accounts/{account_id}/warp_connector/{tunnel_id}/configurations"],
            "required": ["ha_mode"],
            "path_refs": {"tunnel_id": "tunnel"},
            "targets": {
                "tunnel": {
                    "label": "tunnel",
                    "list": "/accounts/{account_id}/tunnels",
                    "name": "name",
                    "id": "id",
                    "list_query": {"is_deleted": False},
                    "dead": {"deleted_at": ["*"]},
                }
            },
        }
    },
    "zone": {
        "definition": {
            "name": "zone",
            "fields": {
                "name": {"nocase": True},
                "paused": {},
                "type": {"nocase": True},
                "vanity_name_servers": {"unordered": True},
            },
            "create": ["POST", "/zones"],
            "read": ["GET", "/zones/{id}"],
            "update": ["PATCH", "/zones/{id}"],
            "delete": ["DELETE", "/zones/{id}"],
            "list": "/zones",
            "match": ["name"],
            "query": {"name": "name", "account_id": "account.id"},
            "required": ["name"],
            "immutable": ["name"],
            "defaults": {"paused": False, "type": "full"},
        },
        "handler": accounts.Zone,
    },
    "zone_auto_origin_tls_kex": {
        "definition": {
            "name": "zone_auto_origin_tls_kex",
            "fields": {"enabled": {}},
            "create": ["PATCH", "/zones/{zone_id}/settings/auto_origin_tls_kex"],
            "read": ["GET", "/zones/{zone_id}/settings/auto_origin_tls_kex"],
            "update": ["PATCH", "/zones/{zone_id}/settings/auto_origin_tls_kex"],
            "required": ["enabled"],
        }
    },
    "zone_cache_reserve": {
        "definition": {
            "name": "zone_cache_reserve",
            "fields": {"value": {"nocase": True}},
            "create": ["PATCH", "/zones/{zone_id}/cache/cache_reserve"],
            "read": ["GET", "/zones/{zone_id}/cache/cache_reserve"],
            "update": ["PATCH", "/zones/{zone_id}/cache/cache_reserve"],
            "required": ["value"],
            "defaults": {"value": "off"},
        }
    },
    "zone_cache_variants": {
        "definition": {
            "name": "zone_cache_variants",
            "fields": {
                "value": {
                    "replace": True,
                    "fields": {
                        "avif": {},
                        "bmp": {},
                        "gif": {},
                        "jp2": {},
                        "jpeg": {},
                        "jpg": {},
                        "jpg2": {},
                        "png": {},
                        "tif": {},
                        "tiff": {},
                        "webp": {},
                    },
                }
            },
            "create": ["PATCH", "/zones/{zone_id}/cache/variants"],
            "read": ["GET", "/zones/{zone_id}/cache/variants"],
            "update": ["PATCH", "/zones/{zone_id}/cache/variants"],
            "delete": ["DELETE", "/zones/{zone_id}/cache/variants"],
            "required": ["value"],
            "missing": [1135],
        }
    },
    "zone_dns_settings": {
        "definition": {
            "name": "zone_dns_settings",
            "fields": {
                "flatten_all_cnames": {},
                "internal_dns": {"fields": {"reference_zone_id": {"ref": "zone"}}},
                "multi_provider": {},
                "nameservers": {"fields": {"nameserver_set_id": {}, "ns_set": {}, "type": {"nocase": True}}},
                "ns_ttl": {},
                "secondary_overrides": {},
                "soa": {
                    "fields": {
                        "expire": {},
                        "min_ttl": {},
                        "mname": {},
                        "refresh": {},
                        "retry": {},
                        "rname": {},
                        "ttl": {},
                    }
                },
                "zone_mode": {"nocase": True},
            },
            "create": ["PATCH", "/zones/{zone_id}/dns_settings"],
            "read": ["GET", "/zones/{zone_id}/dns_settings"],
            "update": ["PATCH", "/zones/{zone_id}/dns_settings"],
            "targets": {"zone": {"label": "zone", "list": "/zones", "name": "name", "id": "id"}},
        }
    },
    "zone_dnssec": {
        "definition": {
            "name": "zone_dnssec",
            "fields": {
                "dnssec_multi_signer": {},
                "dnssec_presigned": {},
                "dnssec_use_nsec3": {},
                "status": {"nocase": True, "accepts": {"active": ["pending"]}},
            },
            "create": ["PATCH", "/zones/{zone_id}/dnssec"],
            "read": ["GET", "/zones/{zone_id}/dnssec"],
            "update": ["PATCH", "/zones/{zone_id}/dnssec"],
            "delete": ["PATCH", "/zones/{zone_id}/dnssec", {"status": "disabled"}],
            "gone": {"status": ["disabled", "pending-disabled"]},
        }
    },
    "zone_hold": {
        "definition": {
            "name": "zone_hold",
            "fields": {"hold_after": {}, "include_subdomains": {}},
            "create": ["POST", "/zones/{zone_id}/hold"],
            "read": ["GET", "/zones/{zone_id}/hold"],
            "update": ["PATCH", "/zones/{zone_id}/hold"],
            "delete": ["DELETE", "/zones/{zone_id}/hold"],
            "defaults": {"include_subdomains": False},
            "gone": {"hold": [False]},
        },
        "handler": accounts.ZoneHold,
    },
    "zone_lockdown": {
        "definition": {
            "name": "zone_lockdown",
            "fields": {
                "configurations": {"unordered": True, "fields": {"target": {"nocase": True}, "value": {}}},
                "description": {},
                "paused": {},
                "priority": {"hidden": True},
                "urls": {"unordered": True},
            },
            "create": ["POST", "/zones/{zone_id}/firewall/lockdowns"],
            "read": ["GET", "/zones/{zone_id}/firewall/lockdowns/{id}"],
            "update": ["PUT", "/zones/{zone_id}/firewall/lockdowns/{id}"],
            "delete": ["DELETE", "/zones/{zone_id}/firewall/lockdowns/{id}"],
            "list": "/zones/{zone_id}/firewall/lockdowns",
            "match": ["urls"],
            "required": ["configurations", "urls"],
            "defaults": {"paused": False},
        }
    },
    "zone_setting": {
        "definition": {
            "name": "zone_setting",
            "fields": {"enabled": {"hidden": True}, "value": {}},
            "create": ["PATCH", "/zones/{zone_id}/settings/{setting_id}"],
            "read": ["GET", "/zones/{zone_id}/settings/{setting_id}"],
            "update": ["PATCH", "/zones/{zone_id}/settings/{setting_id}"],
        },
        "every": {"setting_id": {"label": "setting", "list": "/zones/{zone_id}/settings", "id": "id"}},
    },
    "zone_subscription": {
        "definition": {
            "name": "zone_subscription",
            "fields": {"frequency": {"nocase": True}, "rate_plan": {"fields": {"id": {"nocase": True}, "scope": {}}}},
            "create": ["POST", "/zones/{zone_id}/subscription"],
            "read": ["GET", "/zones/{zone_id}/subscription"],
            "update": ["PUT", "/zones/{zone_id}/subscription"],
        }
    },
    "zone_tracing": {
        "definition": {
            "name": "zone_tracing",
            "fields": {
                "destinations": {"unordered": True},
                "enabled": {},
                "forward_context": {},
                "persist": {},
                "propagation_policy": {"nocase": True},
                "sampling_ratio": {},
            },
            "create": ["PATCH", "/zones/{zone_id}/observability/tracing/settings"],
            "read": ["GET", "/zones/{zone_id}/observability/tracing/settings"],
            "update": ["PATCH", "/zones/{zone_id}/observability/tracing/settings"],
            "delete": ["DELETE", "/zones/{zone_id}/observability/tracing/settings"],
        }
    },
    "zone_tracing_rules": {
        "definition": {
            "name": "zone_tracing_rules",
            "fields": {
                "rules": {
                    "fields": {
                        "action": {"nocase": True},
                        "action_parameters": {"fields": {"sampling_ratio": {}}},
                        "description": {},
                        "enabled": {},
                        "expression": {},
                    }
                }
            },
            "create": ["PUT", "/zones/{zone_id}/observability/tracing/rules"],
            "read": ["GET", "/zones/{zone_id}/observability/tracing/rules"],
            "update": ["PUT", "/zones/{zone_id}/observability/tracing/rules"],
            "delete": ["DELETE", "/zones/{zone_id}/observability/tracing/rules"],
            "required": ["rules"],
        }
    },
}
