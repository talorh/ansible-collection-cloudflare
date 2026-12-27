#!/usr/bin/python
# -*- coding: utf-8 -*-
# Copyright: (c) 2026, Talor Holloway (@talorh)
# GNU General Public License v3.0+ (see LICENSE or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later
# Written by tools/generator in the source repository. Change the generator, not this file.

from __future__ import annotations

DOCUMENTATION = r"""
module: pages_project
short_description: Manage Cloudflare Pages projects
version_added: 1.0.0
author: Talor Holloway (@talorh)
description:
  - Creates Pages projects, connects them to a Git repository and sets their build settings, variables and
    bindings.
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
  name:
    description:
      - The name of the project.
    type: str
    required: true
  build_config:
    description:
      - Configs for the project build process.
    type: dict
    suboptions:
      build_caching:
        description:
          - Enable build caching for the project.
        type: bool
      build_command:
        description:
          - Command used to build project.
        type: str
      destination_dir:
        description:
          - Output directory of the build.
        type: str
      root_dir:
        description:
          - Directory to run the command.
        type: str
      web_analytics_tag:
        description:
          - The classifying tag for analytics.
        type: str
      web_analytics_token:
        description:
          - The auth token for analytics.
        type: str
  deployment_configs:
    description:
      - Configs for deployments in a project.
    type: dict
    suboptions:
      preview:
        description:
          - Configs for preview deploys.
        type: dict
        suboptions:
          ai_bindings:
            description:
              - Constellation bindings used for Pages Functions.
              - Each key is a name you choose. Each value is a dictionary with these keys.
              - C(project_id) - The project ID.
            type: dict
          always_use_latest_compatibility_date:
            description:
              - Whether to always use the latest compatibility date for Pages Functions.
              - Cloudflare uses V(false) if you never set it.
            type: bool
          analytics_engine_datasets:
            description:
              - Analytics Engine bindings used for Pages Functions.
              - Each key is a name you choose. Each value is a dictionary with these keys.
              - C(dataset) - Name of the dataset.
            type: dict
          browsers:
            description:
              - Browser bindings used for Pages Functions.
            type: dict
          build_image_major_version:
            description:
              - The major version of the build image to use for Pages Functions. Version 1 is retired and its
                projects are moved to version 3. Once a project's builds have been moved, a request that sets
                version 1 is rejected.
            type: int
          compatibility_date:
            description:
              - Compatibility date used for Pages Functions.
            type: str
          compatibility_flags:
            description:
              - Compatibility flags used for Pages Functions.
            type: list
            elements: str
          d1_databases:
            description:
              - D1 databases used for Pages Functions.
              - Each key is a name you choose. Each value is a dictionary with these keys.
              - C(id) - UUID of the D1 database.
            type: dict
          durable_object_namespaces:
            description:
              - Durable Object namespaces used for Pages Functions.
              - Each key is a name you choose. Each value is a dictionary with these keys.
              - C(namespace_id) - ID of the Durable Object namespace.
            type: dict
          env_vars:
            description:
              - Environment variables used for builds and Pages Functions.
              - Each key is a name you choose. Each value is a dictionary with these keys.
              - C(type) - The type.
              - C(value) - The value of a variable, when the type is V(plain_text). Use V(secret) for a
                secret.
              - C(secret) - The value, when the type is V(secret_text). Cloudflare never returns it. Leave it
                out to keep the value the secret has now.
            type: dict
          fail_open:
            description:
              - Whether to fail open when the deployment config cannot be applied.
              - Cloudflare uses V(true) if you never set it.
            type: bool
          hyperdrive_bindings:
            description:
              - Hyperdrive bindings used for Pages Functions.
              - Each key is a name you choose. Each value is a dictionary with these keys.
              - C(id) - The ID.
            type: dict
          kv_namespaces:
            description:
              - KV namespaces used for Pages Functions.
              - Each key is a name you choose. Each value is a dictionary with these keys.
              - C(namespace_id) - ID of the KV namespace.
            type: dict
          limits:
            description:
              - Limits for Pages Functions.
            type: dict
            suboptions:
              cpu_ms:
                description:
                  - CPU time limit in milliseconds.
                type: int
                required: true
          mtls_certificates:
            description:
              - MTLS bindings used for Pages Functions.
              - Each key is a name you choose. Each value is a dictionary with these keys.
              - C(certificate_id) - The certificate ID.
            type: dict
          placement:
            description:
              - Placement setting used for Pages Functions.
            type: dict
            suboptions:
              mode:
                description:
                  - Placement mode.
                type: str
          queue_producers:
            description:
              - Queue Producer bindings used for Pages Functions.
              - Each key is a name you choose. Each value is a dictionary with these keys.
              - C(name) - Name of the Queue.
            type: dict
          r2_buckets:
            description:
              - R2 buckets used for Pages Functions.
              - Each key is a name you choose. Each value is a dictionary with these keys.
              - C(jurisdiction) - Jurisdiction of the R2 bucket.
              - C(name) - Name of the R2 bucket.
            type: dict
          services:
            description:
              - Services used for Pages Functions.
              - Each key is a name you choose. Each value is a dictionary with these keys.
              - C(entrypoint) - The entrypoint to bind to.
              - C(environment) - The Service environment.
              - C(service) - The Service name.
            type: dict
          usage_model:
            description:
              - The usage model for Pages Functions.
              - Deprecated by Cloudflare. All new projects now use the Standard usage model.
            type: str
            choices:
              - standard
              - bundled
              - unbound
          vectorize_bindings:
            description:
              - Vectorize bindings used for Pages Functions.
              - Each key is a name you choose. Each value is a dictionary with these keys.
              - C(index_name) - The index name.
            type: dict
          wrangler_config_hash:
            description:
              - Hash of the Wrangler configuration used for the deployment.
            type: str
      production:
        description:
          - Configs for production deploys.
        type: dict
        suboptions:
          ai_bindings:
            description:
              - Constellation bindings used for Pages Functions.
              - Each key is a name you choose. Each value is a dictionary with these keys.
              - C(project_id) - The project ID.
            type: dict
          always_use_latest_compatibility_date:
            description:
              - Whether to always use the latest compatibility date for Pages Functions.
              - Cloudflare uses V(false) if you never set it.
            type: bool
          analytics_engine_datasets:
            description:
              - Analytics Engine bindings used for Pages Functions.
              - Each key is a name you choose. Each value is a dictionary with these keys.
              - C(dataset) - Name of the dataset.
            type: dict
          browsers:
            description:
              - Browser bindings used for Pages Functions.
            type: dict
          build_image_major_version:
            description:
              - The major version of the build image to use for Pages Functions. Version 1 is retired and its
                projects are moved to version 3. Once a project's builds have been moved, a request that sets
                version 1 is rejected.
            type: int
          compatibility_date:
            description:
              - Compatibility date used for Pages Functions.
            type: str
          compatibility_flags:
            description:
              - Compatibility flags used for Pages Functions.
            type: list
            elements: str
          d1_databases:
            description:
              - D1 databases used for Pages Functions.
              - Each key is a name you choose. Each value is a dictionary with these keys.
              - C(id) - UUID of the D1 database.
            type: dict
          durable_object_namespaces:
            description:
              - Durable Object namespaces used for Pages Functions.
              - Each key is a name you choose. Each value is a dictionary with these keys.
              - C(namespace_id) - ID of the Durable Object namespace.
            type: dict
          env_vars:
            description:
              - Environment variables used for builds and Pages Functions.
              - Each key is a name you choose. Each value is a dictionary with these keys.
              - C(type) - The type.
              - C(value) - The value of a variable, when the type is V(plain_text). Use V(secret) for a
                secret.
              - C(secret) - The value, when the type is V(secret_text). Cloudflare never returns it. Leave it
                out to keep the value the secret has now.
            type: dict
          fail_open:
            description:
              - Whether to fail open when the deployment config cannot be applied.
              - Cloudflare uses V(true) if you never set it.
            type: bool
          hyperdrive_bindings:
            description:
              - Hyperdrive bindings used for Pages Functions.
              - Each key is a name you choose. Each value is a dictionary with these keys.
              - C(id) - The ID.
            type: dict
          kv_namespaces:
            description:
              - KV namespaces used for Pages Functions.
              - Each key is a name you choose. Each value is a dictionary with these keys.
              - C(namespace_id) - ID of the KV namespace.
            type: dict
          limits:
            description:
              - Limits for Pages Functions.
            type: dict
            suboptions:
              cpu_ms:
                description:
                  - CPU time limit in milliseconds.
                type: int
                required: true
          mtls_certificates:
            description:
              - MTLS bindings used for Pages Functions.
              - Each key is a name you choose. Each value is a dictionary with these keys.
              - C(certificate_id) - The certificate ID.
            type: dict
          placement:
            description:
              - Placement setting used for Pages Functions.
            type: dict
            suboptions:
              mode:
                description:
                  - Placement mode.
                type: str
          queue_producers:
            description:
              - Queue Producer bindings used for Pages Functions.
              - Each key is a name you choose. Each value is a dictionary with these keys.
              - C(name) - Name of the Queue.
            type: dict
          r2_buckets:
            description:
              - R2 buckets used for Pages Functions.
              - Each key is a name you choose. Each value is a dictionary with these keys.
              - C(jurisdiction) - Jurisdiction of the R2 bucket.
              - C(name) - Name of the R2 bucket.
            type: dict
          services:
            description:
              - Services used for Pages Functions.
              - Each key is a name you choose. Each value is a dictionary with these keys.
              - C(entrypoint) - The entrypoint to bind to.
              - C(environment) - The Service environment.
              - C(service) - The Service name.
            type: dict
          usage_model:
            description:
              - The usage model for Pages Functions.
              - Deprecated by Cloudflare. All new projects now use the Standard usage model.
            type: str
            choices:
              - standard
              - bundled
              - unbound
          vectorize_bindings:
            description:
              - Vectorize bindings used for Pages Functions.
              - Each key is a name you choose. Each value is a dictionary with these keys.
              - C(index_name) - The index name.
            type: dict
          wrangler_config_hash:
            description:
              - Hash of the Wrangler configuration used for the deployment.
            type: str
  production_branch:
    description:
      - The branch that is deployed to production.
      - Required when the object doesn't exist yet.
    type: str
  source:
    description:
      - Configs for the project source control.
    type: dict
    suboptions:
      config:
        description:
          - The config.
        type: dict
        required: true
        suboptions:
          deployments_enabled:
            description:
              - Whether to enable automatic deployments when pushing to the source repository. When disabled,
                no deployments (production or preview) will be triggered automatically.
              - Deprecated by Cloudflare. Use O(source.config.production_deployments_enabled) and
                O(source.config.preview_deployment_setting) for more granular control.
            type: bool
          owner:
            description:
              - The owner of the repository.
            type: str
          owner_id:
            description:
              - The owner ID of the repository.
            type: str
          path_excludes:
            description:
              - A list of paths that should be excluded from triggering a preview deployment. Wildcard syntax
                (V(*)) is supported.
            type: list
            elements: str
          path_includes:
            description:
              - A list of paths that should be watched to trigger a preview deployment. Wildcard syntax (V(*))
                is supported.
            type: list
            elements: str
          pr_comments_enabled:
            description:
              - Whether to enable PR comments.
            type: bool
          preview_branch_excludes:
            description:
              - A list of branches that should not trigger a preview deployment. Wildcard syntax (V(*)) is
                supported. Must be used with O(source.config.preview_deployment_setting) set to V(custom).
            type: list
            elements: str
          preview_branch_includes:
            description:
              - A list of branches that should trigger a preview deployment. Wildcard syntax (V(*)) is
                supported. Must be used with O(source.config.preview_deployment_setting) set to V(custom).
            type: list
            elements: str
          preview_deployment_setting:
            description:
              - Controls whether commits to preview branches trigger a preview deployment.
            type: str
            choices:
              - all
              - none
              - custom
          production_branch:
            description:
              - The production branch of the repository.
            type: str
          production_deployments_enabled:
            description:
              - Whether to trigger a production deployment on commits to the production branch.
            type: bool
          repo_id:
            description:
              - The ID of the repository.
            type: str
          repo_name:
            description:
              - The name of the repository.
            type: str
      type:
        description:
          - The source control management provider.
        type: str
        choices:
          - github
          - gitlab
        required: true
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
      - Whether the Pages project should exist.
      - V(present) creates it, or updates the options you set and leaves the rest alone.
      - V(absent) deletes it.
    type: str
    choices:
      - present
      - absent
    default: present
notes:
  - The API token needs the C(Pages Write) permission.
seealso:
  - name: Cloudflare documentation for Pages projects
    description: Product guide, limits and plan details.
    link: https://developers.cloudflare.com/pages/
  - module: talorh.cloudflare.resource_info
"""

EXAMPLES = r"""
- name: Create a project that builds from GitHub
  talorh.cloudflare.pages_project:
    account_id: Example Bank
    name: example-docs
    production_branch: main
    source:
      type: github
      config:
        owner: example-bank
        repo_name: docs
        production_branch: main
        pr_comments_enabled: true
    build_config:
      build_command: npm run build
      destination_dir: dist
    deployment_configs:
      production:
        compatibility_date: '2026-12-01'
        env_vars:
          API_KEY:
            type: secret_text
            secret: '{{ vault_docs_api_key }}'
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
    build_config:
      description:
        - Configs for the project build process.
      returned: when Cloudflare returns it
      type: dict
      contains:
        build_caching:
          description:
            - Enable build caching for the project.
          returned: when Cloudflare returns it
          type: bool
        build_command:
          description:
            - Command used to build project.
          returned: when Cloudflare returns it
          type: str
        destination_dir:
          description:
            - Output directory of the build.
          returned: when Cloudflare returns it
          type: str
        root_dir:
          description:
            - Directory to run the command.
          returned: when Cloudflare returns it
          type: str
        web_analytics_tag:
          description:
            - The classifying tag for analytics.
          returned: when Cloudflare returns it
          type: str
        web_analytics_token:
          description:
            - The auth token for analytics.
          returned: when Cloudflare returns it
          type: str
    build_image_auto_upgrade:
      description:
        - Present when the project is set to a retired build image major version and its builds have been
          moved to a newer one. V(build_image_major_version) in V(deployment_configs) then reports the version
          the builds run on.
      returned: when Cloudflare returns it
      type: dict
      contains:
        from_version:
          description:
            - The retired build image major version the project is set to.
          returned: when Cloudflare returns it
          type: int
        to_version:
          description:
            - The build image major version the project's builds run on.
          returned: when Cloudflare returns it
          type: int
    canonical_deployment:
      description:
        - Most recent production deployment of the project.
      returned: when Cloudflare returns it
      type: dict
      contains:
        aliases:
          description:
            - A list of alias URLs pointing to this deployment.
          returned: when Cloudflare returns it
          type: list
          elements: str
        build_config:
          description:
            - Configs for the project build process.
          returned: when Cloudflare returns it
          type: dict
          contains:
            build_caching:
              description:
                - Enable build caching for the project.
              returned: when Cloudflare returns it
              type: bool
            build_command:
              description:
                - Command used to build project.
              returned: when Cloudflare returns it
              type: str
            destination_dir:
              description:
                - Assets output directory of the build.
              returned: when Cloudflare returns it
              type: str
            root_dir:
              description:
                - Directory to run the command.
              returned: when Cloudflare returns it
              type: str
            web_analytics_tag:
              description:
                - The classifying tag for analytics.
              returned: when Cloudflare returns it
              type: str
            web_analytics_token:
              description:
                - The auth token for analytics.
              returned: when Cloudflare returns it
              type: str
        created_on:
          description:
            - When the deployment was created.
          returned: when Cloudflare returns it
          type: str
        deployment_trigger:
          description:
            - Info about what caused the deployment.
          returned: when Cloudflare returns it
          type: dict
          contains:
            metadata:
              description:
                - Additional info about the trigger.
              returned: when Cloudflare returns it
              type: dict
              contains:
                branch:
                  description:
                    - Where the trigger happened.
                  returned: when Cloudflare returns it
                  type: str
                commit_dirty:
                  description:
                    - Whether the deployment trigger commit was dirty.
                  returned: when Cloudflare returns it
                  type: bool
                commit_hash:
                  description:
                    - Hash of the deployment trigger commit.
                  returned: when Cloudflare returns it
                  type: str
                commit_message:
                  description:
                    - Message of the deployment trigger commit.
                  returned: when Cloudflare returns it
                  type: str
            type:
              description:
                - What caused the deployment.
              returned: when Cloudflare returns it
              type: str
        env_vars:
          description:
            - Environment variables used for builds and Pages Functions.
          returned: when Cloudflare returns it
          type: dict
        environment:
          description:
            - Type of deploy.
          returned: when Cloudflare returns it
          type: str
        id:
          description:
            - Id of the deployment.
          returned: when Cloudflare returns it
          type: str
        is_skipped:
          description:
            - Whether the deployment was skipped.
          returned: when Cloudflare returns it
          type: bool
        latest_stage:
          description:
            - The status of the deployment.
          returned: when Cloudflare returns it
          type: dict
          contains:
            ended_on:
              description:
                - When the stage ended.
              returned: when Cloudflare returns it
              type: str
            name:
              description:
                - The current build stage.
              returned: when Cloudflare returns it
              type: str
            started_on:
              description:
                - When the stage started.
              returned: when Cloudflare returns it
              type: str
            status:
              description:
                - State of the current stage.
              returned: when Cloudflare returns it
              type: str
        modified_on:
          description:
            - When the deployment was last modified.
          returned: when Cloudflare returns it
          type: str
        project_id:
          description:
            - Id of the project.
          returned: when Cloudflare returns it
          type: str
        project_name:
          description:
            - Name of the Pages project. Must begin with a lowercase letter or digit and contain only
              lowercase letters, digits, and hyphens.
          returned: when Cloudflare returns it
          type: str
        short_id:
          description:
            - Short Id (8 character) of the deployment.
          returned: when Cloudflare returns it
          type: str
        source:
          description:
            - Configs for the project source control.
          returned: when Cloudflare returns it
          type: dict
          contains:
            config:
              description:
                - The config.
              returned: when Cloudflare returns it
              type: dict
              contains:
                deployments_enabled:
                  description:
                    - Whether to enable automatic deployments when pushing to the source repository. When
                      disabled, no deployments (production or preview) will be triggered automatically.
                  returned: when Cloudflare returns it
                  type: bool
                owner:
                  description:
                    - The owner of the repository.
                  returned: when Cloudflare returns it
                  type: str
                owner_id:
                  description:
                    - The owner ID of the repository.
                  returned: when Cloudflare returns it
                  type: str
                path_excludes:
                  description:
                    - A list of paths that should be excluded from triggering a preview deployment. Wildcard
                      syntax (V(*)) is supported.
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
                path_includes:
                  description:
                    - A list of paths that should be watched to trigger a preview deployment. Wildcard syntax
                      (V(*)) is supported.
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
                pr_comments_enabled:
                  description:
                    - Whether to enable PR comments.
                  returned: when Cloudflare returns it
                  type: bool
                preview_branch_excludes:
                  description:
                    - A list of branches that should not trigger a preview deployment. Wildcard syntax (V(*))
                      is supported. Must be used with V(preview_deployment_setting) set to V(custom).
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
                preview_branch_includes:
                  description:
                    - A list of branches that should trigger a preview deployment. Wildcard syntax (V(*)) is
                      supported. Must be used with V(preview_deployment_setting) set to V(custom).
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
                preview_deployment_setting:
                  description:
                    - Controls whether commits to preview branches trigger a preview deployment.
                  returned: when Cloudflare returns it
                  type: str
                production_branch:
                  description:
                    - The production branch of the repository.
                  returned: when Cloudflare returns it
                  type: str
                production_deployments_enabled:
                  description:
                    - Whether to trigger a production deployment on commits to the production branch.
                  returned: when Cloudflare returns it
                  type: bool
                repo_id:
                  description:
                    - The ID of the repository.
                  returned: when Cloudflare returns it
                  type: str
                repo_name:
                  description:
                    - The name of the repository.
                  returned: when Cloudflare returns it
                  type: str
            type:
              description:
                - The source control management provider.
              returned: when Cloudflare returns it
              type: str
        stages:
          description:
            - List of past stages.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            ended_on:
              description:
                - When the stage ended.
              returned: when Cloudflare returns it
              type: str
            name:
              description:
                - The current build stage.
              returned: when Cloudflare returns it
              type: str
            started_on:
              description:
                - When the stage started.
              returned: when Cloudflare returns it
              type: str
            status:
              description:
                - State of the current stage.
              returned: when Cloudflare returns it
              type: str
        url:
          description:
            - The live URL to view this deployment.
          returned: when Cloudflare returns it
          type: str
        uses_functions:
          description:
            - Whether the deployment uses functions.
          returned: when Cloudflare returns it
          type: bool
    created_on:
      description:
        - When the project was created.
      returned: when Cloudflare returns it
      type: str
      sample: '2017-01-01T00:00:00Z'
    deployment_configs:
      description:
        - Configs for deployments in a project.
      returned: when Cloudflare returns it
      type: dict
      contains:
        preview:
          description:
            - Configs for preview deploys.
          returned: when Cloudflare returns it
          type: dict
          contains:
            ai_bindings:
              description:
                - Constellation bindings used for Pages Functions.
              returned: when Cloudflare returns it
              type: dict
            always_use_latest_compatibility_date:
              description:
                - Whether to always use the latest compatibility date for Pages Functions.
              returned: when Cloudflare returns it
              type: bool
            analytics_engine_datasets:
              description:
                - Analytics Engine bindings used for Pages Functions.
              returned: when Cloudflare returns it
              type: dict
            browsers:
              description:
                - Browser bindings used for Pages Functions.
              returned: when Cloudflare returns it
              type: dict
            build_image_major_version:
              description:
                - The major version of the build image to use for Pages Functions. Version 1 is retired and
                  its projects are moved to version 3. Once a project's builds have been moved, a request that
                  sets version 1 is rejected.
              returned: when Cloudflare returns it
              type: int
            compatibility_date:
              description:
                - Compatibility date used for Pages Functions.
              returned: when Cloudflare returns it
              type: str
            compatibility_flags:
              description:
                - Compatibility flags used for Pages Functions.
              returned: when Cloudflare returns it
              type: list
              elements: str
            d1_databases:
              description:
                - D1 databases used for Pages Functions.
              returned: when Cloudflare returns it
              type: dict
            durable_object_namespaces:
              description:
                - Durable Object namespaces used for Pages Functions.
              returned: when Cloudflare returns it
              type: dict
            env_vars:
              description:
                - Environment variables used for builds and Pages Functions.
              returned: when Cloudflare returns it
              type: dict
            fail_open:
              description:
                - Whether to fail open when the deployment config cannot be applied.
              returned: when Cloudflare returns it
              type: bool
            hyperdrive_bindings:
              description:
                - Hyperdrive bindings used for Pages Functions.
              returned: when Cloudflare returns it
              type: dict
            kv_namespaces:
              description:
                - KV namespaces used for Pages Functions.
              returned: when Cloudflare returns it
              type: dict
            limits:
              description:
                - Limits for Pages Functions.
              returned: when Cloudflare returns it
              type: dict
              contains:
                cpu_ms:
                  description:
                    - CPU time limit in milliseconds.
                  returned: when Cloudflare returns it
                  type: int
            mtls_certificates:
              description:
                - MTLS bindings used for Pages Functions.
              returned: when Cloudflare returns it
              type: dict
            placement:
              description:
                - Placement setting used for Pages Functions.
              returned: when Cloudflare returns it
              type: dict
              contains:
                mode:
                  description:
                    - Placement mode.
                  returned: when Cloudflare returns it
                  type: str
            queue_producers:
              description:
                - Queue Producer bindings used for Pages Functions.
              returned: when Cloudflare returns it
              type: dict
            r2_buckets:
              description:
                - R2 buckets used for Pages Functions.
              returned: when Cloudflare returns it
              type: dict
            services:
              description:
                - Services used for Pages Functions.
              returned: when Cloudflare returns it
              type: dict
            usage_model:
              description:
                - The usage model for Pages Functions.
              returned: when Cloudflare returns it
              type: str
            vectorize_bindings:
              description:
                - Vectorize bindings used for Pages Functions.
              returned: when Cloudflare returns it
              type: dict
            wrangler_config_hash:
              description:
                - Hash of the Wrangler configuration used for the deployment.
              returned: when Cloudflare returns it
              type: str
        production:
          description:
            - Configs for production deploys.
          returned: when Cloudflare returns it
          type: dict
          contains:
            ai_bindings:
              description:
                - Constellation bindings used for Pages Functions.
              returned: when Cloudflare returns it
              type: dict
            always_use_latest_compatibility_date:
              description:
                - Whether to always use the latest compatibility date for Pages Functions.
              returned: when Cloudflare returns it
              type: bool
            analytics_engine_datasets:
              description:
                - Analytics Engine bindings used for Pages Functions.
              returned: when Cloudflare returns it
              type: dict
            browsers:
              description:
                - Browser bindings used for Pages Functions.
              returned: when Cloudflare returns it
              type: dict
            build_image_major_version:
              description:
                - The major version of the build image to use for Pages Functions. Version 1 is retired and
                  its projects are moved to version 3. Once a project's builds have been moved, a request that
                  sets version 1 is rejected.
              returned: when Cloudflare returns it
              type: int
            compatibility_date:
              description:
                - Compatibility date used for Pages Functions.
              returned: when Cloudflare returns it
              type: str
            compatibility_flags:
              description:
                - Compatibility flags used for Pages Functions.
              returned: when Cloudflare returns it
              type: list
              elements: str
            d1_databases:
              description:
                - D1 databases used for Pages Functions.
              returned: when Cloudflare returns it
              type: dict
            durable_object_namespaces:
              description:
                - Durable Object namespaces used for Pages Functions.
              returned: when Cloudflare returns it
              type: dict
            env_vars:
              description:
                - Environment variables used for builds and Pages Functions.
              returned: when Cloudflare returns it
              type: dict
            fail_open:
              description:
                - Whether to fail open when the deployment config cannot be applied.
              returned: when Cloudflare returns it
              type: bool
            hyperdrive_bindings:
              description:
                - Hyperdrive bindings used for Pages Functions.
              returned: when Cloudflare returns it
              type: dict
            kv_namespaces:
              description:
                - KV namespaces used for Pages Functions.
              returned: when Cloudflare returns it
              type: dict
            limits:
              description:
                - Limits for Pages Functions.
              returned: when Cloudflare returns it
              type: dict
              contains:
                cpu_ms:
                  description:
                    - CPU time limit in milliseconds.
                  returned: when Cloudflare returns it
                  type: int
            mtls_certificates:
              description:
                - MTLS bindings used for Pages Functions.
              returned: when Cloudflare returns it
              type: dict
            placement:
              description:
                - Placement setting used for Pages Functions.
              returned: when Cloudflare returns it
              type: dict
              contains:
                mode:
                  description:
                    - Placement mode.
                  returned: when Cloudflare returns it
                  type: str
            queue_producers:
              description:
                - Queue Producer bindings used for Pages Functions.
              returned: when Cloudflare returns it
              type: dict
            r2_buckets:
              description:
                - R2 buckets used for Pages Functions.
              returned: when Cloudflare returns it
              type: dict
            services:
              description:
                - Services used for Pages Functions.
              returned: when Cloudflare returns it
              type: dict
            usage_model:
              description:
                - The usage model for Pages Functions.
              returned: when Cloudflare returns it
              type: str
            vectorize_bindings:
              description:
                - Vectorize bindings used for Pages Functions.
              returned: when Cloudflare returns it
              type: dict
            wrangler_config_hash:
              description:
                - Hash of the Wrangler configuration used for the deployment.
              returned: when Cloudflare returns it
              type: str
    domains:
      description:
        - A list of associated custom domains for the project.
      returned: when Cloudflare returns it
      type: list
      elements: str
    framework:
      description:
        - Framework the project is using.
      returned: when Cloudflare returns it
      type: str
    framework_version:
      description:
        - Version of the framework the project is using.
      returned: when Cloudflare returns it
      type: str
    latest_deployment:
      description:
        - Most recent deployment of the project.
      returned: when Cloudflare returns it
      type: dict
      contains:
        aliases:
          description:
            - A list of alias URLs pointing to this deployment.
          returned: when Cloudflare returns it
          type: list
          elements: str
        build_config:
          description:
            - Configs for the project build process.
          returned: when Cloudflare returns it
          type: dict
          contains:
            build_caching:
              description:
                - Enable build caching for the project.
              returned: when Cloudflare returns it
              type: bool
            build_command:
              description:
                - Command used to build project.
              returned: when Cloudflare returns it
              type: str
            destination_dir:
              description:
                - Assets output directory of the build.
              returned: when Cloudflare returns it
              type: str
            root_dir:
              description:
                - Directory to run the command.
              returned: when Cloudflare returns it
              type: str
            web_analytics_tag:
              description:
                - The classifying tag for analytics.
              returned: when Cloudflare returns it
              type: str
            web_analytics_token:
              description:
                - The auth token for analytics.
              returned: when Cloudflare returns it
              type: str
        created_on:
          description:
            - When the deployment was created.
          returned: when Cloudflare returns it
          type: str
        deployment_trigger:
          description:
            - Info about what caused the deployment.
          returned: when Cloudflare returns it
          type: dict
          contains:
            metadata:
              description:
                - Additional info about the trigger.
              returned: when Cloudflare returns it
              type: dict
              contains:
                branch:
                  description:
                    - Where the trigger happened.
                  returned: when Cloudflare returns it
                  type: str
                commit_dirty:
                  description:
                    - Whether the deployment trigger commit was dirty.
                  returned: when Cloudflare returns it
                  type: bool
                commit_hash:
                  description:
                    - Hash of the deployment trigger commit.
                  returned: when Cloudflare returns it
                  type: str
                commit_message:
                  description:
                    - Message of the deployment trigger commit.
                  returned: when Cloudflare returns it
                  type: str
            type:
              description:
                - What caused the deployment.
              returned: when Cloudflare returns it
              type: str
        env_vars:
          description:
            - Environment variables used for builds and Pages Functions.
          returned: when Cloudflare returns it
          type: dict
        environment:
          description:
            - Type of deploy.
          returned: when Cloudflare returns it
          type: str
        id:
          description:
            - Id of the deployment.
          returned: when Cloudflare returns it
          type: str
        is_skipped:
          description:
            - Whether the deployment was skipped.
          returned: when Cloudflare returns it
          type: bool
        latest_stage:
          description:
            - The status of the deployment.
          returned: when Cloudflare returns it
          type: dict
          contains:
            ended_on:
              description:
                - When the stage ended.
              returned: when Cloudflare returns it
              type: str
            name:
              description:
                - The current build stage.
              returned: when Cloudflare returns it
              type: str
            started_on:
              description:
                - When the stage started.
              returned: when Cloudflare returns it
              type: str
            status:
              description:
                - State of the current stage.
              returned: when Cloudflare returns it
              type: str
        modified_on:
          description:
            - When the deployment was last modified.
          returned: when Cloudflare returns it
          type: str
        project_id:
          description:
            - Id of the project.
          returned: when Cloudflare returns it
          type: str
        project_name:
          description:
            - Name of the Pages project. Must begin with a lowercase letter or digit and contain only
              lowercase letters, digits, and hyphens.
          returned: when Cloudflare returns it
          type: str
        short_id:
          description:
            - Short Id (8 character) of the deployment.
          returned: when Cloudflare returns it
          type: str
        source:
          description:
            - Configs for the project source control.
          returned: when Cloudflare returns it
          type: dict
          contains:
            config:
              description:
                - The config.
              returned: when Cloudflare returns it
              type: dict
              contains:
                deployments_enabled:
                  description:
                    - Whether to enable automatic deployments when pushing to the source repository. When
                      disabled, no deployments (production or preview) will be triggered automatically.
                  returned: when Cloudflare returns it
                  type: bool
                owner:
                  description:
                    - The owner of the repository.
                  returned: when Cloudflare returns it
                  type: str
                owner_id:
                  description:
                    - The owner ID of the repository.
                  returned: when Cloudflare returns it
                  type: str
                path_excludes:
                  description:
                    - A list of paths that should be excluded from triggering a preview deployment. Wildcard
                      syntax (V(*)) is supported.
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
                path_includes:
                  description:
                    - A list of paths that should be watched to trigger a preview deployment. Wildcard syntax
                      (V(*)) is supported.
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
                pr_comments_enabled:
                  description:
                    - Whether to enable PR comments.
                  returned: when Cloudflare returns it
                  type: bool
                preview_branch_excludes:
                  description:
                    - A list of branches that should not trigger a preview deployment. Wildcard syntax (V(*))
                      is supported. Must be used with V(preview_deployment_setting) set to V(custom).
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
                preview_branch_includes:
                  description:
                    - A list of branches that should trigger a preview deployment. Wildcard syntax (V(*)) is
                      supported. Must be used with V(preview_deployment_setting) set to V(custom).
                  returned: when Cloudflare returns it
                  type: list
                  elements: str
                preview_deployment_setting:
                  description:
                    - Controls whether commits to preview branches trigger a preview deployment.
                  returned: when Cloudflare returns it
                  type: str
                production_branch:
                  description:
                    - The production branch of the repository.
                  returned: when Cloudflare returns it
                  type: str
                production_deployments_enabled:
                  description:
                    - Whether to trigger a production deployment on commits to the production branch.
                  returned: when Cloudflare returns it
                  type: bool
                repo_id:
                  description:
                    - The ID of the repository.
                  returned: when Cloudflare returns it
                  type: str
                repo_name:
                  description:
                    - The name of the repository.
                  returned: when Cloudflare returns it
                  type: str
            type:
              description:
                - The source control management provider.
              returned: when Cloudflare returns it
              type: str
        stages:
          description:
            - List of past stages.
          returned: when Cloudflare returns it
          type: list
          elements: dict
          contains:
            ended_on:
              description:
                - When the stage ended.
              returned: when Cloudflare returns it
              type: str
            name:
              description:
                - The current build stage.
              returned: when Cloudflare returns it
              type: str
            started_on:
              description:
                - When the stage started.
              returned: when Cloudflare returns it
              type: str
            status:
              description:
                - State of the current stage.
              returned: when Cloudflare returns it
              type: str
        url:
          description:
            - The live URL to view this deployment.
          returned: when Cloudflare returns it
          type: str
        uses_functions:
          description:
            - Whether the deployment uses functions.
          returned: when Cloudflare returns it
          type: bool
    name:
      description:
        - The name of the project.
      returned: when Cloudflare returns it
      type: str
      sample: this-is-my-project-01
    preview_script_name:
      description:
        - Name of the preview script.
      returned: when Cloudflare returns it
      type: str
      sample: pages-worker--1234567-preview
    production_branch:
      description:
        - The branch that is deployed to production.
      returned: when Cloudflare returns it
      type: str
      sample: main
    production_script_name:
      description:
        - Name of the production script.
      returned: when Cloudflare returns it
      type: str
      sample: pages-worker--1234567-production
    source:
      description:
        - Configs for the project source control.
      returned: when Cloudflare returns it
      type: dict
      contains:
        config:
          description:
            - The config.
          returned: when Cloudflare returns it
          type: dict
          contains:
            deployments_enabled:
              description:
                - Whether to enable automatic deployments when pushing to the source repository. When
                  disabled, no deployments (production or preview) will be triggered automatically.
              returned: when Cloudflare returns it
              type: bool
            owner:
              description:
                - The owner of the repository.
              returned: when Cloudflare returns it
              type: str
            owner_id:
              description:
                - The owner ID of the repository.
              returned: when Cloudflare returns it
              type: str
            path_excludes:
              description:
                - A list of paths that should be excluded from triggering a preview deployment. Wildcard
                  syntax (V(*)) is supported.
              returned: when Cloudflare returns it
              type: list
              elements: str
            path_includes:
              description:
                - A list of paths that should be watched to trigger a preview deployment. Wildcard syntax
                  (V(*)) is supported.
              returned: when Cloudflare returns it
              type: list
              elements: str
            pr_comments_enabled:
              description:
                - Whether to enable PR comments.
              returned: when Cloudflare returns it
              type: bool
            preview_branch_excludes:
              description:
                - A list of branches that should not trigger a preview deployment. Wildcard syntax (V(*)) is
                  supported. Must be used with V(preview_deployment_setting) set to V(custom).
              returned: when Cloudflare returns it
              type: list
              elements: str
            preview_branch_includes:
              description:
                - A list of branches that should trigger a preview deployment. Wildcard syntax (V(*)) is
                  supported. Must be used with V(preview_deployment_setting) set to V(custom).
              returned: when Cloudflare returns it
              type: list
              elements: str
            preview_deployment_setting:
              description:
                - Controls whether commits to preview branches trigger a preview deployment.
              returned: when Cloudflare returns it
              type: str
            production_branch:
              description:
                - The production branch of the repository.
              returned: when Cloudflare returns it
              type: str
            production_deployments_enabled:
              description:
                - Whether to trigger a production deployment on commits to the production branch.
              returned: when Cloudflare returns it
              type: bool
            repo_id:
              description:
                - The ID of the repository.
              returned: when Cloudflare returns it
              type: str
            repo_name:
              description:
                - The name of the repository.
              returned: when Cloudflare returns it
              type: str
        type:
          description:
            - The source control management provider.
          returned: when Cloudflare returns it
          type: str
    subdomain:
      description:
        - The Cloudflare subdomain associated with the project.
      returned: when Cloudflare returns it
      type: str
      sample: helloworld.pages.dev
    uses_functions:
      description:
        - Whether the project uses functions.
      returned: when Cloudflare returns it
      type: bool
"""

from ansible_collections.talorh.cloudflare.plugins.module_utils.workers import PagesProject
from ansible_collections.talorh.cloudflare.plugins.module_utils.resource import (
    run_module,
    scope_argument_spec,
)

DEFINITION = {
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
                        "env_vars": {"map": True, "fields": {"type": {"nocase": True}, "value": {"hidden": True}}},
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
                        "env_vars": {"map": True, "fields": {"type": {"nocase": True}, "value": {"hidden": True}}},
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
}

ARGUMENT_SPEC = {
    **scope_argument_spec("account_id"),
    "name": dict(type="str", required=True),
    "build_config": dict(
        type="dict",
        options={
            "build_caching": dict(type="bool"),
            "build_command": dict(type="str"),
            "destination_dir": dict(type="str"),
            "root_dir": dict(type="str"),
            "web_analytics_tag": dict(type="str"),
            "web_analytics_token": dict(type="str", no_log=True),
        },
    ),
    "deployment_configs": dict(
        type="dict",
        options={
            "preview": dict(
                type="dict",
                options={
                    "ai_bindings": dict(type="dict"),
                    "always_use_latest_compatibility_date": dict(type="bool"),
                    "analytics_engine_datasets": dict(type="dict"),
                    "browsers": dict(type="dict"),
                    "build_image_major_version": dict(type="int"),
                    "compatibility_date": dict(type="str"),
                    "compatibility_flags": dict(type="list", elements="str"),
                    "d1_databases": dict(type="dict"),
                    "durable_object_namespaces": dict(type="dict"),
                    "env_vars": dict(type="dict"),
                    "fail_open": dict(type="bool"),
                    "hyperdrive_bindings": dict(type="dict"),
                    "kv_namespaces": dict(type="dict"),
                    "limits": dict(
                        type="dict",
                        options={
                            "cpu_ms": dict(type="int", required=True),
                        },
                    ),
                    "mtls_certificates": dict(type="dict"),
                    "placement": dict(
                        type="dict",
                        options={
                            "mode": dict(type="str"),
                        },
                    ),
                    "queue_producers": dict(type="dict"),
                    "r2_buckets": dict(type="dict"),
                    "services": dict(type="dict"),
                    "usage_model": dict(type="str", choices=["standard", "bundled", "unbound"]),
                    "vectorize_bindings": dict(type="dict"),
                    "wrangler_config_hash": dict(type="str"),
                },
            ),
            "production": dict(
                type="dict",
                options={
                    "ai_bindings": dict(type="dict"),
                    "always_use_latest_compatibility_date": dict(type="bool"),
                    "analytics_engine_datasets": dict(type="dict"),
                    "browsers": dict(type="dict"),
                    "build_image_major_version": dict(type="int"),
                    "compatibility_date": dict(type="str"),
                    "compatibility_flags": dict(type="list", elements="str"),
                    "d1_databases": dict(type="dict"),
                    "durable_object_namespaces": dict(type="dict"),
                    "env_vars": dict(type="dict"),
                    "fail_open": dict(type="bool"),
                    "hyperdrive_bindings": dict(type="dict"),
                    "kv_namespaces": dict(type="dict"),
                    "limits": dict(
                        type="dict",
                        options={
                            "cpu_ms": dict(type="int", required=True),
                        },
                    ),
                    "mtls_certificates": dict(type="dict"),
                    "placement": dict(
                        type="dict",
                        options={
                            "mode": dict(type="str"),
                        },
                    ),
                    "queue_producers": dict(type="dict"),
                    "r2_buckets": dict(type="dict"),
                    "services": dict(type="dict"),
                    "usage_model": dict(type="str", choices=["standard", "bundled", "unbound"]),
                    "vectorize_bindings": dict(type="dict"),
                    "wrangler_config_hash": dict(type="str"),
                },
            ),
        },
    ),
    "production_branch": dict(type="str"),
    "source": dict(
        type="dict",
        options={
            "config": dict(
                type="dict",
                required=True,
                options={
                    "deployments_enabled": dict(type="bool"),
                    "owner": dict(type="str"),
                    "owner_id": dict(type="str"),
                    "path_excludes": dict(type="list", elements="str"),
                    "path_includes": dict(type="list", elements="str"),
                    "pr_comments_enabled": dict(type="bool"),
                    "preview_branch_excludes": dict(type="list", elements="str"),
                    "preview_branch_includes": dict(type="list", elements="str"),
                    "preview_deployment_setting": dict(type="str", choices=["all", "none", "custom"]),
                    "production_branch": dict(type="str"),
                    "production_deployments_enabled": dict(type="bool"),
                    "repo_id": dict(type="str"),
                    "repo_name": dict(type="str"),
                },
            ),
            "type": dict(type="str", choices=["github", "gitlab"], required=True),
        },
    ),
    "update_secrets": dict(type="str", choices=["on_create", "always"], default="on_create"),
    "state": dict(type="str", choices=["present", "absent"], default="present"),
}


def main():
    run_module(DEFINITION, ARGUMENT_SPEC, resource_class=PagesProject)


if __name__ == "__main__":
    main()
