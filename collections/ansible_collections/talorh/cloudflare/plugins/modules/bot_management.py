#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: bot_management
short_description: Configure Cloudflare bot settings
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Sets how Cloudflare finds and handles bots, including AI crawlers.
  - The options you can use depend on the plan.
  - Free zones have Bot Fight Mode, Pro and Business zones have Super Bot Fight Mode, and Enterprise zones can
    add Bot Management.
extends_documentation_fragment:
  - talorh.cloudflare.auth
  - talorh.cloudflare.attributes
options:
  zone_id:
    description:
      - The ID or name of the zone.
      - If you leave it out, the module uses the E(CLOUDFLARE_ZONE_ID) environment variable.
    type: str
    required: true
  ai_agents:
    description:
      - What to do with AI agents that act for a person.
    type: dict
    suboptions:
      anthropic_agent:
        description:
          - Action to apply to one supported personal AI agent.
        type: str
        choices:
          - disabled
          - block
          - only_on_ad_pages
      google_agent:
        description:
          - Action to apply to one supported personal AI agent.
        type: str
        choices:
          - disabled
          - block
          - only_on_ad_pages
      instinct:
        description:
          - Action to apply to one supported personal AI agent.
        type: str
        choices:
          - disabled
          - block
          - only_on_ad_pages
      muse:
        description:
          - Action to apply to one supported personal AI agent.
        type: str
        choices:
          - disabled
          - block
          - only_on_ad_pages
      openai_agent:
        description:
          - Action to apply to one supported personal AI agent.
        type: str
        choices:
          - disabled
          - block
          - only_on_ad_pages
  ai_bots_migration_opt_out:
    description:
      - Temporary migration flag tracking zones opted out of AI bots managed-rule updates.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  ai_bots_protection:
    description:
      - Enable rule to block AI Scrapers and Crawlers.
    type: str
    choices:
      - block
      - disabled
      - only_on_ad_pages
  ai_training:
    description:
      - Configure robots.txt policy for AI model training bots.
    type: str
    choices:
      - disabled
      - disallow
      - block
      - only_on_ad_pages
  ai_user:
    description:
      - Configure robots.txt policy for AI assistant and agent bots.
    type: str
    choices:
      - disabled
      - block
      - only_on_ad_pages
  aisearch:
    description:
      - Configure robots.txt policy for AI search bots.
    type: str
    choices:
      - disabled
      - block
      - only_on_ad_pages
  auto_update_model:
    description:
      - Automatically update to the newest bot detection models created by Cloudflare as they are released.
        L(Learn more.,
        https://developers.cloudflare.com/bots/reference/machine-learning-models#model-versions-and-release-notes).
    type: bool
  bm_cookie_enabled:
    description:
      - Indicates that the bot management cookie can be placed on end user devices accessing the site.
        Defaults to true.
    type: bool
  bot_preference_sync_enabled:
    description:
      - Enable Bot Preference Sync for this zone. When enabled, Cloudflare can serve robots.txt content
        derived from the zone's AI Search, AI User, and AI Training preferences.
    type: bool
  cf_robots_variant:
    description:
      - Specifies the Robots Access Control License variant to use.
    type: str
    choices:
      - "off"
      - policy_only
  content_bots_protection:
    description:
      - Enable rule to block content bots. When enabled, blocks automated traffic with low bot scores,
        excluding safe verified bot categories. Exceptions should be managed via skip rules.
    type: str
    choices:
      - block
      - disabled
  crawler_protection:
    description:
      - Enable rule to punish AI Scrapers and Crawlers via a link maze.
    type: str
    choices:
      - enabled
      - disabled
  enable_js:
    description:
      - Use lightweight, invisible JavaScript detections to improve Bot Management. L(Learn more about
        JavaScript Detections, https://developers.cloudflare.com/bots/reference/javascript-detections/).
    type: bool
  fight_mode:
    description:
      - Whether to enable Bot Fight Mode.
    type: bool
  is_robots_txt_managed:
    description:
      - Enable cloudflare managed robots.txt. If an existing robots.txt is detected, then managed robots.txt
        will be prepended to the existing robots.txt.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  jsd_api_results_enabled:
    description:
      - Whether to use JavaScript Detection results submitted through the API for this zone.
    type: bool
  optimize_wordpress:
    description:
      - Whether to optimize Super Bot Fight Mode protections for Wordpress.
    type: bool
  sbfm_definitely_automated:
    description:
      - Super Bot Fight Mode (SBFM) action to take on definitely automated requests.
    type: str
    choices:
      - allow
      - block
      - managed_challenge
  sbfm_likely_automated:
    description:
      - Super Bot Fight Mode (SBFM) action to take on likely automated requests.
    type: str
    choices:
      - allow
      - block
      - managed_challenge
  sbfm_static_resource_protection:
    description:
      - 'Super Bot Fight Mode (SBFM) to enable static resource protection. Enable if static resources on your
        application need bot protection. Note: Static resource protection can also result in legitimate
        traffic being blocked.'
    type: bool
  sbfm_verified_bots:
    description:
      - Super Bot Fight Mode (SBFM) action to take on verified bots requests.
    type: str
    choices:
      - allow
      - block
  suppress_session_score:
    description:
      - Whether to disable tracking the highest bot score for a session in the Bot Management cookie.
    type: bool
notes:
  - The API token needs the C(Bot Management Write) permission.
  - Cloudflare has no way to delete this setting, so the module has no O(ignore:state) option.
seealso:
  - name: Cloudflare documentation for bot settings
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/bots/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Turn on Bot Fight Mode on a Free zone
  talorh.cloudflare.bot_management:
    zone_id: example.com
    fight_mode: true
    enable_js: true
- name: Challenge likely bots on a Business zone
  talorh.cloudflare.bot_management:
    zone_id: example.com
    sbfm_definitely_automated: block
    sbfm_likely_automated: managed_challenge
    sbfm_verified_bots: allow
    enable_js: true
- name: Block AI crawlers
  talorh.cloudflare.bot_management:
    zone_id: example.com
    ai_bots_protection: block
"""

RETURN = r"""
resource:
  description:
    - The object as Cloudflare returns it, with option names in place of API names.
    - The settings after the module ran.
  returned: success
  type: dict
  contains:
    ai_agents:
      description:
        - What to do with AI agents that act for a person.
      returned: when Cloudflare returns it
      type: dict
      contains:
        anthropic_agent:
          description:
            - Action to apply to one supported personal AI agent.
          returned: when Cloudflare returns it
          type: str
        google_agent:
          description:
            - Action to apply to one supported personal AI agent.
          returned: when Cloudflare returns it
          type: str
        instinct:
          description:
            - Action to apply to one supported personal AI agent.
          returned: when Cloudflare returns it
          type: str
        muse:
          description:
            - Action to apply to one supported personal AI agent.
          returned: when Cloudflare returns it
          type: str
        openai_agent:
          description:
            - Action to apply to one supported personal AI agent.
          returned: when Cloudflare returns it
          type: str
    ai_bots_migration_opt_out:
      description:
        - Temporary migration flag tracking zones opted out of AI bots managed-rule updates.
      returned: when Cloudflare returns it
      type: bool
    ai_bots_protection:
      description:
        - Enable rule to block AI Scrapers and Crawlers.
      returned: when Cloudflare returns it
      type: str
    ai_training:
      description:
        - Configure robots.txt policy for AI model training bots.
      returned: when Cloudflare returns it
      type: str
    ai_user:
      description:
        - Configure robots.txt policy for AI assistant and agent bots.
      returned: when Cloudflare returns it
      type: str
    aisearch:
      description:
        - Configure robots.txt policy for AI search bots.
      returned: when Cloudflare returns it
      type: str
    auto_update_model:
      description:
        - Automatically update to the newest bot detection models created by Cloudflare as they are released.
          L(Learn more.,
          https://developers.cloudflare.com/bots/reference/machine-learning-models#model-versions-and-release-notes).
      returned: when Cloudflare returns it
      type: bool
    bm_cookie_enabled:
      description:
        - Indicates that the bot management cookie can be placed on end user devices accessing the site.
          Defaults to true.
      returned: when Cloudflare returns it
      type: bool
    bot_preference_sync_enabled:
      description:
        - Enable Bot Preference Sync for this zone. When enabled, Cloudflare can serve robots.txt content
          derived from the zone's AI Search, AI User, and AI Training preferences.
      returned: when Cloudflare returns it
      type: bool
    cf_robots_variant:
      description:
        - Specifies the Robots Access Control License variant to use.
      returned: when Cloudflare returns it
      type: str
    content_bots_protection:
      description:
        - Enable rule to block content bots. When enabled, blocks automated traffic with low bot scores,
          excluding safe verified bot categories. Exceptions should be managed via skip rules.
      returned: when Cloudflare returns it
      type: str
    crawler_protection:
      description:
        - Enable rule to punish AI Scrapers and Crawlers via a link maze.
      returned: when Cloudflare returns it
      type: str
    enable_js:
      description:
        - Use lightweight, invisible JavaScript detections to improve Bot Management. L(Learn more about
          JavaScript Detections, https://developers.cloudflare.com/bots/reference/javascript-detections/).
      returned: when Cloudflare returns it
      type: bool
    fight_mode:
      description:
        - Whether to enable Bot Fight Mode.
      returned: when Cloudflare returns it
      type: bool
    is_robots_txt_managed:
      description:
        - Enable cloudflare managed robots.txt. If an existing robots.txt is detected, then managed robots.txt
          will be prepended to the existing robots.txt.
      returned: when Cloudflare returns it
      type: bool
    jsd_api_results_enabled:
      description:
        - Whether to use JavaScript Detection results submitted through the API for this zone.
      returned: when Cloudflare returns it
      type: bool
    optimize_wordpress:
      description:
        - Whether to optimize Super Bot Fight Mode protections for Wordpress.
      returned: when Cloudflare returns it
      type: bool
    sbfm_definitely_automated:
      description:
        - Super Bot Fight Mode (SBFM) action to take on definitely automated requests.
      returned: when Cloudflare returns it
      type: str
    sbfm_likely_automated:
      description:
        - Super Bot Fight Mode (SBFM) action to take on likely automated requests.
      returned: when Cloudflare returns it
      type: str
    sbfm_static_resource_protection:
      description:
        - 'Super Bot Fight Mode (SBFM) to enable static resource protection. Enable if static resources on
          your application need bot protection. Note: Static resource protection can also result in legitimate
          traffic being blocked.'
      returned: when Cloudflare returns it
      type: bool
    sbfm_verified_bots:
      description:
        - Super Bot Fight Mode (SBFM) action to take on verified bots requests.
      returned: when Cloudflare returns it
      type: str
    stale_zone_configuration:
      description:
        - A read-only field that shows which unauthorized settings are currently active on the zone. These
          settings typically result from upgrades or downgrades.
      returned: when Cloudflare returns it
      type: dict
      contains:
        fight_mode:
          description:
            - Indicates that the zone's Bot Fight Mode is turned on.
          returned: when Cloudflare returns it
          type: bool
        optimize_wordpress:
          description:
            - Indicates that the zone's wordpress optimization for SBFM is turned on.
          returned: when Cloudflare returns it
          type: bool
        sbfm_definitely_automated:
          description:
            - Indicates that the zone's definitely automated requests are being blocked or challenged.
          returned: when Cloudflare returns it
          type: str
        sbfm_likely_automated:
          description:
            - Indicates that the zone's likely automated requests are being blocked or challenged.
          returned: when Cloudflare returns it
          type: str
        sbfm_static_resource_protection:
          description:
            - Indicates that the zone's static resource protection is turned on.
          returned: when Cloudflare returns it
          type: str
        sbfm_verified_bots:
          description:
            - Indicates that the zone's verified bot requests are being blocked.
          returned: when Cloudflare returns it
          type: str
        suppress_session_score:
          description:
            - Indicates that the zone's session score tracking is disabled.
          returned: when Cloudflare returns it
          type: bool
    suppress_session_score:
      description:
        - Whether to disable tracking the highest bot score for a session in the Bot Management cookie.
      returned: when Cloudflare returns it
      type: bool
    using_latest_model:
      description:
        - A read-only field that indicates whether the zone currently is running the latest ML model.
      returned: when Cloudflare returns it
      type: bool
    zone_id:
      description:
        - Identifier.
      returned: when Cloudflare returns it
      type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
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

ARGUMENT_SPEC = {
    **scope_argument_spec("zone_id"),
    "ai_agents": dict(
        type="dict",
        options={
            "anthropic_agent": dict(type="str", choices=["disabled", "block", "only_on_ad_pages"]),
            "google_agent": dict(type="str", choices=["disabled", "block", "only_on_ad_pages"]),
            "instinct": dict(type="str", choices=["disabled", "block", "only_on_ad_pages"]),
            "muse": dict(type="str", choices=["disabled", "block", "only_on_ad_pages"]),
            "openai_agent": dict(type="str", choices=["disabled", "block", "only_on_ad_pages"]),
        },
    ),
    "ai_bots_migration_opt_out": dict(type="bool"),
    "ai_bots_protection": dict(type="str", choices=["block", "disabled", "only_on_ad_pages"]),
    "ai_training": dict(type="str", choices=["disabled", "disallow", "block", "only_on_ad_pages"]),
    "ai_user": dict(type="str", choices=["disabled", "block", "only_on_ad_pages"]),
    "aisearch": dict(type="str", choices=["disabled", "block", "only_on_ad_pages"]),
    "auto_update_model": dict(type="bool"),
    "bm_cookie_enabled": dict(type="bool"),
    "bot_preference_sync_enabled": dict(type="bool"),
    "cf_robots_variant": dict(type="str", choices=["off", "policy_only"]),
    "content_bots_protection": dict(type="str", choices=["block", "disabled"]),
    "crawler_protection": dict(type="str", choices=["enabled", "disabled"]),
    "enable_js": dict(type="bool"),
    "fight_mode": dict(type="bool"),
    "is_robots_txt_managed": dict(type="bool"),
    "jsd_api_results_enabled": dict(type="bool"),
    "optimize_wordpress": dict(type="bool"),
    "sbfm_definitely_automated": dict(type="str", choices=["allow", "block", "managed_challenge"]),
    "sbfm_likely_automated": dict(type="str", choices=["allow", "block", "managed_challenge"]),
    "sbfm_static_resource_protection": dict(type="bool"),
    "sbfm_verified_bots": dict(type="str", choices=["allow", "block"]),
    "suppress_session_score": dict(type="bool"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
