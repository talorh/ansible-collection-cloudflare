#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: ai_search_instance
short_description: Manage Cloudflare AI Search instances
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates searchable indexes of your own content, from an R2 bucket, a website or a D1 database.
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
  namespace:
    description:
      - The name of the namespace. Every account has one called V(default).
    type: str
    required: true
  ai_gateway_id:
    description:
      - The AI gateway ID.
    type: str
  aisearch_model:
    description:
      - A Workers AI model ID or an AI Gateway model ID compatible with the OpenAI Chat Completions API. An
        empty string uses the configured or default model.
    type: str
  cache:
    description:
      - The cache.
      - Cloudflare uses V(true) if you never set it.
    type: bool
  cache_threshold:
    description:
      - The cache threshold.
      - Cloudflare uses V(close_enough) if you never set it.
    type: str
    choices:
      - super_strict_match
      - close_enough
      - flexible_friend
      - anything_goes
  cache_ttl:
    description:
      - 'Cache entry TTL in seconds. Allowed values: 600 (10min), 1800 (30min), 3600 (1h), 7200 (2h), 21600
        (6h), 43200 (12h), 86400 (24h), 172800 (48h), 259200 (72h), 518400 (6d).'
    type: float
    choices:
      - 600
      - 1800
      - 3600
      - 7200
      - 21600
      - 43200
      - 86400
      - 172800
      - 259200
      - 518400
  chunk:
    description:
      - The chunk.
      - Cloudflare uses V(true) if you never set it.
    type: bool
  chunk_overlap:
    description:
      - The chunk overlap.
      - Between 0 and 30.
      - Cloudflare uses V(10) if you never set it.
    type: int
  chunk_size:
    description:
      - The chunk size.
    type: int
  custom_metadata:
    description:
      - The custom metadata.
    type: list
    elements: dict
    suboptions:
      data_type:
        description:
          - The data type.
        type: str
        choices:
          - text
          - number
          - boolean
          - datetime
        required: true
      field_name:
        description:
          - The field name.
        type: str
        required: true
  embedding_model:
    description:
      - The embedding model.
    type: str
  fusion_method:
    description:
      - The fusion method.
      - Cloudflare uses V(rrf) if you never set it.
    type: str
    choices:
      - max
      - rrf
  hybrid_search_enabled:
    description:
      - Deprecated — use index_method instead. Defaults to true for new instances; set false to create a
        vector-only instance.
      - Deprecated by Cloudflare. This attribute is deprecated.
      - Can't be changed on an existing object. See O(recreate).
    type: bool
  id:
    description:
      - The name of the instance.
    type: str
    required: true
  index_method:
    description:
      - Controls which storage backends indexing uses. Defaults to vector and keyword indexing for new
        instances. When set, both vector and keyword are required.
    type: dict
    suboptions:
      keyword:
        description:
          - Enable keyword (BM25) storage backend.
        type: bool
      vector:
        description:
          - Enable vector (embedding) storage backend.
        type: bool
  indexing_options:
    description:
      - The indexing options.
    type: dict
    suboptions:
      file_summary:
        description:
          - 'Generates a per-file summary, topics, and keywords during indexing for text files and media
            transcripts of at least three chunks. The summary and keywords are stored as the item''s context
            metadata (a context you set is kept), and the topics are added to chunk context headers where they
            fit. Best effort: a file whose summary fails is indexed without one. The model calls are billed to
            your account through the instance''s AI Gateway. Changing this triggers a full re-index. Defaults
            to false.'
        type: bool
      keyword_tokenizer:
        description:
          - Tokenizer used for keyword search indexing. porter provides word-level tokenization with Porter
            stemming (good for natural language queries). trigram enables character-level substring matching
            (good for partial matches, code, identifiers). Changing this rebuilds the keyword index and
            triggers a full re-index. Defaults to porter on create; on update, omitting it keeps the current
            tokenizer.
        type: str
        choices:
          - porter
          - trigram
      use_ocr:
        description:
          - Enables OCR ingestion for PDFs and images. Changing this triggers a full re-index. Defaults to
            false.
        type: bool
  max_num_results:
    description:
      - The max num results.
      - Between 1 and 50.
      - Cloudflare uses V(10) if you never set it.
    type: int
  metadata:
    description:
      - The metadata.
    type: dict
    suboptions:
      created_from_aisearch_wizard:
        description:
          - The created from aisearch wizard.
        type: bool
      created_from_emdash_plugin:
        description:
          - The created from emdash plugin.
        type: dict
        suboptions:
          type:
            description:
              - The type.
            type: str
            choices:
              - native
              - rest
            required: true
          version:
            description:
              - The version.
            type: str
            required: true
      worker_domain:
        description:
          - The worker domain.
        type: str
  paused:
    description:
      - The paused.
    type: bool
  public_endpoint_params:
    description:
      - The public endpoint params.
    type: dict
    suboptions:
      authorized_hosts:
        description:
          - The authorized hosts.
        type: list
        elements: str
      chat_completions_endpoint:
        description:
          - The chat completions endpoint.
        type: dict
        suboptions:
          disabled:
            description:
              - Disable chat completions endpoint for this public endpoint.
              - Cloudflare uses V(false) if you never set it.
            type: bool
      custom_domains:
        description:
          - Custom domain hostnames that alias this public endpoint. GET and create responses return the
            current set; on update (PUT) this field is only echoed back when supplied in the request body,
            otherwise it is null (omit it to leave domains unchanged).
        type: list
        elements: str
      default_domain_enabled:
        description:
          - When false, the instance is reachable only via a registered custom domain and the default
            .search.ai.cloudflare.com host returns 404. Requires at least one custom domain. Defaults to true.
            public_endpoint_params is replaced wholesale on update, so resend default_domain_enabled on every
            update to keep the default host off — omitting it resets to true.
        type: bool
      enabled:
        description:
          - The enabled.
          - Cloudflare uses V(false) if you never set it.
        type: bool
      mcp:
        description:
          - The mcp.
        type: dict
        suboptions:
          description:
            description:
              - The description.
              - Cloudflare uses V(Finds exactly what you're looking for) if you never set it.
            type: str
          disabled:
            description:
              - Disable MCP endpoint for this public endpoint.
              - Cloudflare uses V(false) if you never set it.
            type: bool
      rate_limit:
        description:
          - The rate limit.
        type: dict
        suboptions:
          period_ms:
            description:
              - The period ms.
              - Between 60000 and 3600000.
            type: int
          requests:
            description:
              - The requests.
            type: int
          technique:
            description:
              - The technique.
            type: str
            choices:
              - fixed
              - sliding
      search_endpoint:
        description:
          - The search endpoint.
        type: dict
        suboptions:
          disabled:
            description:
              - Disable search endpoint for this public endpoint.
              - Cloudflare uses V(false) if you never set it.
            type: bool
  reranking:
    description:
      - The reranking.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  reranking_model:
    description:
      - The reranking model.
    type: str
  retrieval_options:
    description:
      - The retrieval options.
    type: dict
    suboptions:
      boost_by:
        description:
          - Metadata fields to boost search results by. Each entry specifies a metadata field and an optional
            direction. Direction defaults to 'asc' for numeric/datetime fields and 'exists' for text/boolean
            fields. Fields must match 'timestamp' or a defined custom_metadata field.
        type: list
        elements: dict
        suboptions:
          direction:
            description:
              - Boost direction. 'desc' = higher values rank higher (e.g. newer timestamps). 'asc' = lower
                values rank higher. 'exists' = boost chunks that have the field. 'not_exists' = boost chunks
                that lack the field. Optional — defaults to 'asc' for numeric/datetime fields, 'exists' for
                text/boolean fields.
            type: str
            choices:
              - asc
              - desc
              - exists
              - not_exists
          field:
            description:
              - Metadata field name to boost by. Use 'timestamp' for document freshness, or any
                custom_metadata field. Numeric and datetime fields support all four directions (asc, desc,
                exists, not_exists); text/boolean fields only support exists/not_exists.
            type: str
            required: true
      keyword_match_mode:
        description:
          - Controls which documents become candidates for BM25 scoring. 'and' restricts candidates to
            documents containing all query terms; 'or' includes any document containing at least one term and
            ranks results according to BM25 relevance. When omitted on an update, the existing stored value
            stays unchanged; when never set, search falls back to 'and'.
        type: str
        choices:
          - and
          - or
  rewrite_model:
    description:
      - A Workers AI model ID or an AI Gateway model ID compatible with the OpenAI Chat Completions API. An
        empty string uses the configured or default model.
    type: str
  rewrite_query:
    description:
      - The rewrite query.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  score_threshold:
    description:
      - Minimum similarity score a chunk must reach to be returned. Defaults to 0.4.
      - Between 0 and 1.
    type: float
  source:
    description:
      - The R2 bucket name for r2, the website URL for web-crawler, or the D1 database ID (UUID) for d1. A d1
        instance also requires token_id, and the token needs D1 Read permission. The d1 database cannot be
        changed after creation.
    type: str
  source_params:
    description:
      - The source params.
    type: dict
    suboptions:
      d1:
        description:
          - D1 source configuration. Required when creating a d1 instance and ignored for other types. For d1,
            include_items and exclude_items match each row's item key, V(.md); a submitted source_params
            replaces both lists (an omitted list is cleared), so omit source_params to keep them.
        type: dict
        suboptions:
          query:
            description:
              - Read-only SELECT query run against the D1 database. It must return an O(id) column that
                uniquely identifies each row. Columns named V(title) and V(content) set the document title and
                body, and up to 5 V(meta_*) columns become filterable custom metadata; any other column is
                indexed as a labelled field. Every sync reads the full result, up to 100,000 rows, with the
                instance's token, and those reads count against your D1 usage. Leading and trailing whitespace
                is trimmed before the query is stored.
            type: str
            required: true
          template:
            description:
              - 'How each row is rendered into the indexed document: labelled renders the title, the labelled
                fields, then the content; content_only renders the title and content (labelled fields only
                when there is no content); key_value renders every column as name: value; json renders every
                column as a JSON object.'
            type: str
            choices:
              - labelled
              - content_only
              - key_value
              - json
      exclude_items:
        description:
          - 'List of path patterns to exclude. Uses micromatch glob syntax: * matches within a path segment,  matches
            across path segments (e.g., /admin/ matches /admin/users and /admin/settings/advanced). Most accounts
            have a limit of 10 rules; contact support to raise it.'
        type: list
        elements: str
      include_items:
        description:
          - 'List of path patterns to include. Uses micromatch glob syntax: * matches within a path segment,  matches
            across path segments (e.g., /blog/ matches /blog/post and /blog/2024/post). Most accounts have a limit
            of 10 rules; contact support to raise it.'
        type: list
        elements: str
      prefix:
        description:
          - The prefix.
        type: str
      r2_jurisdiction:
        description:
          - The R2 jurisdiction.
          - Cloudflare uses V(default) if you never set it.
        type: str
      web_crawler:
        description:
          - The web crawler.
        type: dict
        suboptions:
          discover_options:
            description:
              - Options for parse_type 'discover', where Browser Run discovers URLs through link following and
                sitemaps. Ignored for 'sitemap'.
            type: dict
            suboptions:
              depth:
                description:
                  - Maximum link-follow depth from the seed URL.
                  - Between 1 and 100000.
                  - Cloudflare uses V(5) if you never set it.
                type: float
              include_external_links:
                description:
                  - Follow links that point outside the source domain. Must stay V(false) because discover
                    crawls only cover the zone you own.
                type: bool
              include_subdomains:
                description:
                  - Follow links to subdomains of the source host.
                  - Cloudflare uses V(false) if you never set it.
                type: bool
              limit:
                description:
                  - Maximum number of pages to crawl (1-100000).
                type: float
              max_age:
                description:
                  - Maximum content age in seconds to accept (0–604800).
                  - Cloudflare uses V(86400) if you never set it.
                type: float
              source:
                description:
                  - 'Where the crawler looks for URLs: ''sitemaps'' reads sitemap XML only, ''links'' follows
                    page links only, ''all'' does both.'
                type: str
                choices:
                  - all
                  - sitemaps
                  - links
          parse_options:
            description:
              - The parse options.
            type: dict
            suboptions:
              browser_rendering_wait_until:
                description:
                  - Page load event Browser Rendering waits for before capturing content. Defaults to
                    V(networkidle2) when omitted. Use V(load) or V(domcontentloaded) for pages that keep
                    network connections open and never reach network idle. Ignored when
                    O(source_params.web_crawler.parse_options.use_browser_rendering) is false.
                type: str
                choices:
                  - load
                  - domcontentloaded
                  - networkidle0
                  - networkidle2
              content_selector:
                description:
                  - List of path-to-selector mappings for extracting specific content from crawled pages. Each
                    entry pairs a URL glob pattern with a CSS selector. The first matching path wins. The
                    crawler stores and indexes only the matched HTML fragment. Omit the field to disable
                    content selection; the API rejects empty arrays.
                type: list
                elements: dict
                suboptions:
                  path:
                    description:
                      - 'Glob pattern to match against the page URL path. Uses standard glob syntax: * matches
                        within a segment, ** crosses directories.'
                    type: str
                    required: true
                  selector:
                    description:
                      - 'CSS selector to extract content from pages matching the path pattern. Disallowed
                        characters: ;, `, $, {, }, \. Must target a single element; if multiple elements
                        match, the crawler ignores the selector and uses the full page.'
                    type: str
                    required: true
              include_headers:
                description:
                  - Up to 5 custom HTTP headers sent with each crawl request. Names must use RFC-7230 token
                    characters, excluding spaces, colons, and control characters. Values must use HTAB and
                    printable ASCII only, excluding CR and LF.
                type: dict
              include_images:
                description:
                  - The include images.
                  - Cloudflare uses V(false) if you never set it.
                type: bool
              specific_sitemaps:
                description:
                  - List of specific sitemap URLs to use for crawling. Only valid when parse_type is
                    'sitemap'.
                type: list
                elements: str
              use_browser_rendering:
                description:
                  - The use browser rendering.
                  - Cloudflare uses V(true) if you never set it.
                type: bool
          parse_type:
            description:
              - How the crawler finds URLs. 'sitemap' reads XML sitemaps; 'discover' follows links recursively
                and requires the source to belong to a Verified zone on this account.
            type: str
            choices:
              - sitemap
              - discover
  summarization:
    description:
      - Deprecated and ignored during indexing and search; changing it still re-indexes existing files on the
        next sync. Use indexing_options.file_summary instead.
      - Deprecated by Cloudflare. This attribute is deprecated.
      - Cloudflare uses V(false) if you never set it.
    type: bool
  summarization_model:
    description:
      - Deprecated and ignored during indexing and search; changing it still re-indexes existing files on the
        next sync. Use indexing_options.file_summary instead.
      - Deprecated by Cloudflare. This attribute is deprecated.
    type: str
  sync_interval:
    description:
      - 'Interval between automatic syncs, in seconds. Allowed values: 900 (15min), 1800 (30min), 3600 (1h),
        7200 (2h), 14400 (4h), 21600 (6h), 43200 (12h), 86400 (24h). Defaults to 86400 (24h).'
    type: float
    choices:
      - 900
      - 1800
      - 3600
      - 7200
      - 14400
      - 21600
      - 43200
      - 86400
  system_prompt_aisearch:
    description:
      - The system prompt aisearch.
    type: str
  system_prompt_index_summarization:
    description:
      - Deprecated and has no effect. Use indexing_options.file_summary instead.
      - Deprecated by Cloudflare. This attribute is deprecated.
    type: str
  system_prompt_rewrite_query:
    description:
      - The system prompt rewrite query.
    type: str
  token_id:
    description:
      - The token ID.
      - You can use a name in place of an ID.
    type: str
  type:
    description:
      - Source type. When omitted or null with a non-blank source, HTTP(S) URLs infer web-crawler and existing
        R2 bucket names infer r2. A missing or blank source without a type uses managed upload-only storage.
        d1 is never inferred; it indexes the rows returned by source_params.d1.query.
      - Can't be changed on an existing object. See O(recreate).
    type: str
    choices:
      - r2
      - web-crawler
      - d1
  recreate:
    description:
      - Whether to delete the object and create it again when an option that can't be changed is different.
      - The new object has a new ID, and anything that uses the old one is affected.
    type: bool
    default: false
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
      - Whether the AI Search instance should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - Cloudflare can undo a change made while a new instance starts its first index. If that happens, the next
    run makes the change again.
  - The API token needs the C(AI Search Write) permission.
seealso:
  - name: Cloudflare documentation for AI Search instances
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/ai-search/configuration/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Index the support articles in an R2 bucket
  talorh.cloudflare.ai_search_instance:
    account_id: Example Bank
    namespace: support
    id: support-articles
    type: r2
    source: support-articles
    sync_interval: 21600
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
        - The account ID.
      returned: when Cloudflare returns it
      type: str
    ai_gateway_id:
      description:
        - The AI gateway ID.
      returned: when Cloudflare returns it
      type: str
    aisearch_model:
      description:
        - A Workers AI model ID or an AI Gateway model ID compatible with the OpenAI Chat Completions API. An
          empty string uses the configured or default model.
      returned: when Cloudflare returns it
      type: str
    cache:
      description:
        - The cache.
      returned: when Cloudflare returns it
      type: bool
    cache_threshold:
      description:
        - The cache threshold.
      returned: when Cloudflare returns it
      type: str
    cache_ttl:
      description:
        - 'Cache entry TTL in seconds. Allowed values: 600 (10min), 1800 (30min), 3600 (1h), 7200 (2h), 21600
          (6h), 43200 (12h), 86400 (24h), 172800 (48h), 259200 (72h), 518400 (6d).'
      returned: when Cloudflare returns it
      type: float
    chunk:
      description:
        - The chunk.
      returned: when Cloudflare returns it
      type: bool
    chunk_overlap:
      description:
        - The chunk overlap.
      returned: when Cloudflare returns it
      type: int
    chunk_size:
      description:
        - The chunk size.
      returned: when Cloudflare returns it
      type: int
    created_at:
      description:
        - The created at.
      returned: when Cloudflare returns it
      type: str
    created_by:
      description:
        - The created by.
      returned: when Cloudflare returns it
      type: str
    custom_metadata:
      description:
        - The custom metadata.
      returned: when Cloudflare returns it
      type: list
      elements: dict
      contains:
        data_type:
          description:
            - The data type.
          returned: when Cloudflare returns it
          type: str
        field_name:
          description:
            - The field name.
          returned: when Cloudflare returns it
          type: str
    embedding_model:
      description:
        - The embedding model.
      returned: when Cloudflare returns it
      type: str
    enable:
      description:
        - The enable.
      returned: when Cloudflare returns it
      type: bool
    engine_version:
      description:
        - The engine version.
      returned: when Cloudflare returns it
      type: float
    fusion_method:
      description:
        - The fusion method.
      returned: when Cloudflare returns it
      type: str
    hybrid_search_enabled:
      description:
        - Deprecated — use index_method instead. Defaults to true for new instances; set false to create a
          vector-only instance.
      returned: when Cloudflare returns it
      type: bool
    id:
      description:
        - The name of the instance.
      returned: when Cloudflare returns it
      type: str
      sample: my-ai-search
    index_method:
      description:
        - Controls which storage backends indexing uses. Defaults to vector and keyword indexing for new
          instances. When set, both vector and keyword are required.
      returned: when Cloudflare returns it
      type: dict
      contains:
        keyword:
          description:
            - Enable keyword (BM25) storage backend.
          returned: when Cloudflare returns it
          type: bool
        vector:
          description:
            - Enable vector (embedding) storage backend.
          returned: when Cloudflare returns it
          type: bool
    indexing_options:
      description:
        - The indexing options.
      returned: when Cloudflare returns it
      type: dict
      contains:
        file_summary:
          description:
            - 'Generates a per-file summary, topics, and keywords during indexing for text files and media
              transcripts of at least three chunks. The summary and keywords are stored as the item''s context
              metadata (a context you set is kept), and the topics are added to chunk context headers where
              they fit. Best effort: a file whose summary fails is indexed without one. The model calls are
              billed to your account through the instance''s AI Gateway. Changing this triggers a full
              re-index. Defaults to false.'
          returned: when Cloudflare returns it
          type: bool
        keyword_tokenizer:
          description:
            - Tokenizer used for keyword search indexing. porter provides word-level tokenization with Porter
              stemming (good for natural language queries). trigram enables character-level substring matching
              (good for partial matches, code, identifiers). Changing this rebuilds the keyword index and
              triggers a full re-index. Defaults to porter on create; on update, omitting it keeps the current
              tokenizer.
          returned: when Cloudflare returns it
          type: str
        use_ocr:
          description:
            - Enables OCR ingestion for PDFs and images. Changing this triggers a full re-index. Defaults to
              false.
          returned: when Cloudflare returns it
          type: bool
    last_activity:
      description:
        - The last activity.
      returned: when Cloudflare returns it
      type: str
    max_num_results:
      description:
        - The max num results.
      returned: when Cloudflare returns it
      type: int
    metadata:
      description:
        - The metadata.
      returned: when Cloudflare returns it
      type: dict
      contains:
        created_from_aisearch_wizard:
          description:
            - The created from aisearch wizard.
          returned: when Cloudflare returns it
          type: bool
        created_from_emdash_plugin:
          description:
            - The created from emdash plugin.
          returned: when Cloudflare returns it
          type: dict
          contains:
            type:
              description:
                - The type.
              returned: when Cloudflare returns it
              type: str
            version:
              description:
                - The version.
              returned: when Cloudflare returns it
              type: str
        worker_domain:
          description:
            - The worker domain.
          returned: when Cloudflare returns it
          type: str
    modified_at:
      description:
        - The modified at.
      returned: when Cloudflare returns it
      type: str
    modified_by:
      description:
        - The modified by.
      returned: when Cloudflare returns it
      type: str
    paused:
      description:
        - The paused.
      returned: when Cloudflare returns it
      type: bool
    public_endpoint_id:
      description:
        - The public endpoint ID.
      returned: when Cloudflare returns it
      type: str
    public_endpoint_params:
      description:
        - The public endpoint params.
      returned: when Cloudflare returns it
      type: dict
      contains:
        authorized_hosts:
          description:
            - The authorized hosts.
          returned: when Cloudflare returns it
          type: list
          elements: str
        chat_completions_endpoint:
          description:
            - The chat completions endpoint.
          returned: when Cloudflare returns it
          type: dict
          contains:
            disabled:
              description:
                - Disable chat completions endpoint for this public endpoint.
              returned: when Cloudflare returns it
              type: bool
        custom_domains:
          description:
            - Custom domain hostnames that alias this public endpoint. GET and create responses return the
              current set; on update (PUT) this field is only echoed back when supplied in the request body,
              otherwise it is null (omit it to leave domains unchanged).
          returned: when Cloudflare returns it
          type: list
          elements: str
        default_domain_enabled:
          description:
            - When false, the instance is reachable only via a registered custom domain and the default
              .search.ai.cloudflare.com host returns 404. Requires at least one custom domain. Defaults to
              true. public_endpoint_params is replaced wholesale on update, so resend default_domain_enabled
              on every update to keep the default host off — omitting it resets to true.
          returned: when Cloudflare returns it
          type: bool
        enabled:
          description:
            - The enabled.
          returned: when Cloudflare returns it
          type: bool
        mcp:
          description:
            - The mcp.
          returned: when Cloudflare returns it
          type: dict
          contains:
            description:
              description:
                - The description.
              returned: when Cloudflare returns it
              type: str
            disabled:
              description:
                - Disable MCP endpoint for this public endpoint.
              returned: when Cloudflare returns it
              type: bool
        rate_limit:
          description:
            - The rate limit.
          returned: when Cloudflare returns it
          type: dict
          contains:
            period_ms:
              description:
                - The period ms.
              returned: when Cloudflare returns it
              type: int
            requests:
              description:
                - The requests.
              returned: when Cloudflare returns it
              type: int
            technique:
              description:
                - The technique.
              returned: when Cloudflare returns it
              type: str
        search_endpoint:
          description:
            - The search endpoint.
          returned: when Cloudflare returns it
          type: dict
          contains:
            disabled:
              description:
                - Disable search endpoint for this public endpoint.
              returned: when Cloudflare returns it
              type: bool
    reranking:
      description:
        - The reranking.
      returned: when Cloudflare returns it
      type: bool
    reranking_model:
      description:
        - The reranking model.
      returned: when Cloudflare returns it
      type: str
    retrieval_options:
      description:
        - The retrieval options.
      returned: when Cloudflare returns it
      type: dict
      contains:
        boost_by:
          description:
            - Metadata fields to boost search results by. Each entry specifies a metadata field and an
              optional direction. Direction defaults to 'asc' for numeric/datetime fields and 'exists' for
              text/boolean fields. Fields must match 'timestamp' or a defined custom_metadata field.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            direction:
              description:
                - Boost direction. 'desc' = higher values rank higher (e.g. newer timestamps). 'asc' = lower
                  values rank higher. 'exists' = boost chunks that have the field. 'not_exists' = boost chunks
                  that lack the field. Optional — defaults to 'asc' for numeric/datetime fields, 'exists' for
                  text/boolean fields.
              returned: when Cloudflare returns it
              type: str
            field:
              description:
                - Metadata field name to boost by. Use 'timestamp' for document freshness, or any
                  custom_metadata field. Numeric and datetime fields support all four directions (asc, desc,
                  exists, not_exists); text/boolean fields only support exists/not_exists.
              returned: when Cloudflare returns it
              type: str
        keyword_match_mode:
          description:
            - Controls which documents become candidates for BM25 scoring. 'and' restricts candidates to
              documents containing all query terms; 'or' includes any document containing at least one term
              and ranks results according to BM25 relevance. When omitted on an update, the existing stored
              value stays unchanged; when never set, search falls back to 'and'.
          returned: when Cloudflare returns it
          type: str
    rewrite_model:
      description:
        - A Workers AI model ID or an AI Gateway model ID compatible with the OpenAI Chat Completions API. An
          empty string uses the configured or default model.
      returned: when Cloudflare returns it
      type: str
    rewrite_query:
      description:
        - The rewrite query.
      returned: when Cloudflare returns it
      type: bool
    score_threshold:
      description:
        - Minimum similarity score a chunk must reach to be returned. Defaults to 0.4.
      returned: when Cloudflare returns it
      type: float
    source:
      description:
        - The R2 bucket name for r2, the website URL for web-crawler, or the D1 database ID (UUID) for d1. A
          d1 instance also requires token_id, and the token needs D1 Read permission. The d1 database cannot
          be changed after creation.
      returned: when Cloudflare returns it
      type: str
    source_params:
      description:
        - The source params.
      returned: when Cloudflare returns it
      type: dict
      contains:
        d1:
          description:
            - D1 source configuration. Required when creating a d1 instance and ignored for other types. For
              d1, include_items and exclude_items match each row's item key, V(.md); a submitted source_params
              replaces both lists (an omitted list is cleared), so omit source_params to keep them.
          returned: when Cloudflare returns it
          type: dict
          contains:
            query:
              description:
                - Read-only SELECT query run against the D1 database. It must return an V(id) column that
                  uniquely identifies each row. Columns named V(title) and V(content) set the document title
                  and body, and up to 5 V(meta_*) columns become filterable custom metadata; any other column
                  is indexed as a labelled field. Every sync reads the full result, up to 100,000 rows, with
                  the instance's token, and those reads count against your D1 usage. Leading and trailing
                  whitespace is trimmed before the query is stored.
              returned: when Cloudflare returns it
              type: str
            template:
              description:
                - 'How each row is rendered into the indexed document: labelled renders the title, the
                  labelled fields, then the content; content_only renders the title and content (labelled
                  fields only when there is no content); key_value renders every column as name: value; json
                  renders every column as a JSON object.'
              returned: when Cloudflare returns it
              type: str
        exclude_items:
          description:
            - 'List of path patterns to exclude. Uses micromatch glob syntax: * matches within a path segment,  matches
              across path segments (e.g., /admin/ matches /admin/users and /admin/settings/advanced). Most accounts
              have a limit of 10 rules; contact support to raise it.'
          returned: when Cloudflare returns it
          type: list
          elements: str
        include_items:
          description:
            - 'List of path patterns to include. Uses micromatch glob syntax: * matches within a path segment,  matches
              across path segments (e.g., /blog/ matches /blog/post and /blog/2024/post). Most accounts have a limit
              of 10 rules; contact support to raise it.'
          returned: when Cloudflare returns it
          type: list
          elements: str
        prefix:
          description:
            - The prefix.
          returned: when Cloudflare returns it
          type: str
        r2_jurisdiction:
          description:
            - The R2 jurisdiction.
          returned: when Cloudflare returns it
          type: str
        web_crawler:
          description:
            - The web crawler.
          returned: when Cloudflare returns it
          type: dict
          contains:
            discover_options:
              description:
                - Options for parse_type 'discover', where Browser Run discovers URLs through link following
                  and sitemaps. Ignored for 'sitemap'.
              returned: when Cloudflare returns it
              type: dict
              contains:
                depth:
                  description:
                    - Maximum link-follow depth from the seed URL.
                  returned: when Cloudflare returns it
                  type: float
                include_external_links:
                  description:
                    - Follow links that point outside the source domain. Must stay V(false) because discover
                      crawls only cover the zone you own.
                  returned: when Cloudflare returns it
                  type: bool
                include_subdomains:
                  description:
                    - Follow links to subdomains of the source host.
                  returned: when Cloudflare returns it
                  type: bool
                limit:
                  description:
                    - Maximum number of pages to crawl (1-100000).
                  returned: when Cloudflare returns it
                  type: float
                max_age:
                  description:
                    - Maximum content age in seconds to accept (0–604800).
                  returned: when Cloudflare returns it
                  type: float
                source:
                  description:
                    - 'Where the crawler looks for URLs: ''sitemaps'' reads sitemap XML only, ''links''
                      follows page links only, ''all'' does both.'
                  returned: when Cloudflare returns it
                  type: str
            parse_options:
              description:
                - The parse options.
              returned: when Cloudflare returns it
              type: dict
              contains:
                browser_rendering_wait_until:
                  description:
                    - Page load event Browser Rendering waits for before capturing content. Defaults to
                      V(networkidle2) when omitted. Use V(load) or V(domcontentloaded) for pages that keep
                      network connections open and never reach network idle. Ignored when
                      V(use_browser_rendering) is false.
                  returned: when Cloudflare returns it
                  type: str
                content_selector:
                  description:
                    - List of path-to-selector mappings for extracting specific content from crawled pages.
                      Each entry pairs a URL glob pattern with a CSS selector. The first matching path wins.
                      The crawler stores and indexes only the matched HTML fragment. Omit the field to disable
                      content selection; the API rejects empty arrays.
                  returned: when Cloudflare returns it
                  type: list
                  elements: dict
                  contains:
                    path:
                      description:
                        - 'Glob pattern to match against the page URL path. Uses standard glob syntax: *
                          matches within a segment, ** crosses directories.'
                      returned: when Cloudflare returns it
                      type: str
                    selector:
                      description:
                        - 'CSS selector to extract content from pages matching the path pattern. Disallowed
                          characters: ;, `, $, {, }, \. Must target a single element; if multiple elements
                          match, the crawler ignores the selector and uses the full page.'
                      returned: when Cloudflare returns it
                      type: str
                include_headers:
                  description:
                    - Up to 5 custom HTTP headers sent with each crawl request. Names must use RFC-7230 token
                      characters, excluding spaces, colons, and control characters. Values must use HTAB and
                      printable ASCII only, excluding CR and LF.
                  returned: when Cloudflare returns it
                  type: dict
                include_images:
                  description:
                    - The include images.
                  returned: when Cloudflare returns it
                  type: bool
                specific_sitemaps:
                  description:
                    - List of specific sitemap URLs to use for crawling. Only valid when parse_type is
                      'sitemap'.
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
                use_browser_rendering:
                  description:
                    - The use browser rendering.
                  returned: when Cloudflare returns it
                  type: bool
            parse_type:
              description:
                - How the crawler finds URLs. 'sitemap' reads XML sitemaps; 'discover' follows links
                  recursively and requires the source to belong to a Verified zone on this account.
              returned: when Cloudflare returns it
              type: str
    status:
      description:
        - The status.
      returned: when Cloudflare returns it
      type: str
    summarization:
      description:
        - Deprecated and ignored during indexing and search; changing it still re-indexes existing files on
          the next sync. Use indexing_options.file_summary instead.
      returned: when Cloudflare returns it
      type: bool
    summarization_model:
      description:
        - Deprecated and ignored during indexing and search; changing it still re-indexes existing files on
          the next sync. Use indexing_options.file_summary instead.
      returned: when Cloudflare returns it
      type: str
    sync_interval:
      description:
        - 'Interval between automatic syncs, in seconds. Allowed values: 900 (15min), 1800 (30min), 3600 (1h),
          7200 (2h), 14400 (4h), 21600 (6h), 43200 (12h), 86400 (24h). Defaults to 86400 (24h).'
      returned: when Cloudflare returns it
      type: float
    system_prompt_aisearch:
      description:
        - The system prompt aisearch.
      returned: when Cloudflare returns it
      type: str
    system_prompt_index_summarization:
      description:
        - Deprecated and has no effect. Use indexing_options.file_summary instead.
      returned: when Cloudflare returns it
      type: str
    system_prompt_rewrite_query:
      description:
        - The system prompt rewrite query.
      returned: when Cloudflare returns it
      type: str
    token_id:
      description:
        - The token ID.
      returned: when Cloudflare returns it
      type: str
    type:
      description:
        - Source type. When omitted or null with a non-blank source, HTTP(S) URLs infer web-crawler and
          existing R2 bucket names infer r2. A missing or blank source without a type uses managed upload-only
          storage. d1 is never inferred; it indexes the rows returned by source_params.d1.query.
      returned: when Cloudflare returns it
      type: str
id:
  description: The object's ID.
  returned: when the object exists or was deleted
  type: str
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import run_module, scope_argument_spec

DEFINITION = {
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
        "indexing_options": {"fields": {"file_summary": {}, "keyword_tokenizer": {"nocase": True}, "use_ocr": {}}},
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
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "namespace": dict(type="str", required=True),
    "ai_gateway_id": dict(type="str"),
    "aisearch_model": dict(type="str"),
    "cache": dict(type="bool"),
    "cache_threshold": dict(
        type="str", choices=["super_strict_match", "close_enough", "flexible_friend", "anything_goes"]
    ),
    "cache_ttl": dict(type="float", choices=[600, 1800, 3600, 7200, 21600, 43200, 86400, 172800, 259200, 518400]),
    "chunk": dict(type="bool"),
    "chunk_overlap": dict(type="int"),
    "chunk_size": dict(type="int"),
    "custom_metadata": dict(
        type="list",
        elements="dict",
        options={
            "data_type": dict(type="str", choices=["text", "number", "boolean", "datetime"], required=True),
            "field_name": dict(type="str", required=True),
        },
    ),
    "embedding_model": dict(type="str"),
    "fusion_method": dict(type="str", choices=["max", "rrf"]),
    "hybrid_search_enabled": dict(type="bool"),
    "id": dict(type="str", required=True),
    "index_method": dict(
        type="dict",
        options={
            "keyword": dict(type="bool"),
            "vector": dict(type="bool"),
        },
    ),
    "indexing_options": dict(
        type="dict",
        options={
            "file_summary": dict(type="bool"),
            "keyword_tokenizer": dict(type="str", choices=["porter", "trigram"]),
            "use_ocr": dict(type="bool"),
        },
    ),
    "max_num_results": dict(type="int"),
    "metadata": dict(
        type="dict",
        options={
            "created_from_aisearch_wizard": dict(type="bool"),
            "created_from_emdash_plugin": dict(
                type="dict",
                options={
                    "type": dict(type="str", choices=["native", "rest"], required=True),
                    "version": dict(type="str", required=True),
                },
            ),
            "worker_domain": dict(type="str"),
        },
    ),
    "paused": dict(type="bool"),
    "public_endpoint_params": dict(
        type="dict",
        options={
            "authorized_hosts": dict(type="list", elements="str"),
            "chat_completions_endpoint": dict(
                type="dict",
                options={
                    "disabled": dict(type="bool"),
                },
            ),
            "custom_domains": dict(type="list", elements="str"),
            "default_domain_enabled": dict(type="bool"),
            "enabled": dict(type="bool"),
            "mcp": dict(
                type="dict",
                options={
                    "description": dict(type="str"),
                    "disabled": dict(type="bool"),
                },
            ),
            "rate_limit": dict(
                type="dict",
                options={
                    "period_ms": dict(type="int"),
                    "requests": dict(type="int"),
                    "technique": dict(type="str", choices=["fixed", "sliding"]),
                },
            ),
            "search_endpoint": dict(
                type="dict",
                options={
                    "disabled": dict(type="bool"),
                },
            ),
        },
    ),
    "reranking": dict(type="bool"),
    "reranking_model": dict(type="str"),
    "retrieval_options": dict(
        type="dict",
        options={
            "boost_by": dict(
                type="list",
                elements="dict",
                options={
                    "direction": dict(type="str", choices=["asc", "desc", "exists", "not_exists"]),
                    "field": dict(type="str", required=True),
                },
            ),
            "keyword_match_mode": dict(type="str", choices=["and", "or"]),
        },
    ),
    "rewrite_model": dict(type="str"),
    "rewrite_query": dict(type="bool"),
    "score_threshold": dict(type="float"),
    "source": dict(type="str"),
    "source_params": dict(
        type="dict",
        options={
            "d1": dict(
                type="dict",
                options={
                    "query": dict(type="str", required=True),
                    "template": dict(type="str", choices=["labelled", "content_only", "key_value", "json"]),
                },
            ),
            "exclude_items": dict(type="list", elements="str"),
            "include_items": dict(type="list", elements="str"),
            "prefix": dict(type="str"),
            "r2_jurisdiction": dict(type="str"),
            "web_crawler": dict(
                type="dict",
                options={
                    "discover_options": dict(
                        type="dict",
                        options={
                            "depth": dict(type="float"),
                            "include_external_links": dict(type="bool"),
                            "include_subdomains": dict(type="bool"),
                            "limit": dict(type="float"),
                            "max_age": dict(type="float"),
                            "source": dict(type="str", choices=["all", "sitemaps", "links"]),
                        },
                    ),
                    "parse_options": dict(
                        type="dict",
                        options={
                            "browser_rendering_wait_until": dict(
                                type="str", choices=["load", "domcontentloaded", "networkidle0", "networkidle2"]
                            ),
                            "content_selector": dict(
                                type="list",
                                elements="dict",
                                options={
                                    "path": dict(type="str", required=True),
                                    "selector": dict(type="str", required=True),
                                },
                            ),
                            "include_headers": dict(type="dict"),
                            "include_images": dict(type="bool"),
                            "specific_sitemaps": dict(type="list", elements="str"),
                            "use_browser_rendering": dict(type="bool"),
                        },
                    ),
                    "parse_type": dict(type="str", choices=["sitemap", "discover"]),
                },
            ),
        },
    ),
    "summarization": dict(type="bool"),
    "summarization_model": dict(type="str"),
    "sync_interval": dict(type="float", choices=[900, 1800, 3600, 7200, 14400, 21600, 43200, 86400]),
    "system_prompt_aisearch": dict(type="str"),
    "system_prompt_index_summarization": dict(type="str"),
    "system_prompt_rewrite_query": dict(type="str"),
    "token_id": dict(type="str", no_log=False),
    "type": dict(type="str", choices=["r2", "web-crawler", "d1"]),
    "recreate": dict(type="bool", default=False),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC)


if __name__ == "__main__":
    main()
