# Tasks for people who change the collection. Run `make help` for the list.
SHELL := bash
.DEFAULT_GOAL := help

C := collections/ansible_collections/talorh/cloudflare
CACHE := $(CURDIR)/.cache
# The versions the modules are generated from. Change them here, then run `make inputs facts generate`.
PROVIDER_VERSION := v5.30.0
SDK_VERSION := v7.16.0
SCHEMA_COMMIT := 194ec6f335455631b89ae8d33a1ceb991831076b
PROVIDER_DIR ?= $(CACHE)/provider
SDK_DIR ?= $(CACHE)/sdk
SCHEMA_DIR ?= $(CACHE)/schema
FACTS ?= $(CACHE)/facts.json
PLATFORMS := $(shell sed -n 's/^  - name: \([a-z]*-.*\)/\1/p' $(C)/roles/cloudflared/molecule/default/molecule.yml)
ROLES := $(filter-out cloudflared,$(notdir $(wildcard $(C)/roles/*)))

export ANSIBLE_COLLECTIONS_PATH := $(CURDIR)/collections:$(CACHE)/collections
export PYTHONDONTWRITEBYTECODE := 1

.PHONY: help deps inputs facts generate lint units sanity roles connector project build test

help: ## List the targets
	@grep -hE '^[a-z]+:.*## ' $(MAKEFILE_LIST) | awk -F ':.*## ' '{printf "%-10s %s\n", $$1, $$2}'

deps: ## Install the collections that this one uses, outside the repository's own files
	ansible-galaxy collection install -r collections/requirements.yml -p $(CACHE)/collections

inputs: ## Download Cloudflare's resource definitions, Go SDK and API schema
	mkdir -p $(CACHE)
	test -d $(PROVIDER_DIR) || git clone --depth 1 --branch $(PROVIDER_VERSION) https://github.com/cloudflare/terraform-provider-cloudflare.git $(PROVIDER_DIR)
	test -d $(SDK_DIR) || git clone --depth 1 --branch $(SDK_VERSION) https://github.com/cloudflare/cloudflare-go.git $(SDK_DIR)
	test -d $(SCHEMA_DIR) || git clone https://github.com/cloudflare/api-schemas.git $(SCHEMA_DIR)
	git -C $(SCHEMA_DIR) checkout --quiet $(SCHEMA_COMMIT)

facts: ## Read the provider and SDK sources into facts.json. Needs Go
	cd tools/generator/extract && go run . -provider $(PROVIDER_DIR) -sdk $(SDK_DIR) > $(FACTS)

generate: ## Write the modules, roles, examples and coverage page
	cd tools/generator && python -m cfgen --facts $(FACTS) --openapi $(SCHEMA_DIR)/openapi.json \
		--out $(CURDIR)/$(C) --examples $(CURDIR)/examples --coverage $(CURDIR)/docs/coverage.md

lint: ## Run yamllint and ansible-lint. Run `make deps` once first
	yamllint --strict .
	ansible-lint --offline
	cd $(C) && ansible-lint --offline

units: ## Run the unit tests
	cd $(C) && PYTHONPATH=$(CURDIR)/collections python -m pytest -q tests/unit

sanity: ## Run ansible-test sanity in a container
	cd $(C) && ansible-test sanity --docker default --python 3.13

roles: $(addprefix role-,$(ROLES)) ## Run each role's Molecule scenario against the stand-in API

role-%:
	cd $(C)/roles/$* && molecule test

connector: ## Run the cloudflared role on one distribution at a time. For one: make connector-debian-13
	set -e; for name in $(PLATFORMS); do $(MAKE) --no-print-directory "connector-$$name"; done
	cd $(C)/roles/cloudflared && molecule test -s binary

connector-%:
	cd $(C)/roles/cloudflared && molecule test --platform-name $*

project: ## Run site.yml and export.yml end to end against the stand-in API
	python -m pytest -q -n auto --maxprocesses 6 --dist loadgroup tests/project

build: ## Build the collection archive
	mkdir -p $(CACHE)
	cd $(C) && ansible-galaxy collection build --force --output-path $(CACHE)

test: lint units roles project ## Run everything that needs no container
