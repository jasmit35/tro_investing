################################################################################
#  Setup
include Makefile_env

.PHONY: *

#-------------------------------------------------------------------------------

lint: ## Run ruff to lint the code
	uv run ruff check src tests
	uv run ruff format --check src tests
	uv run mypy src/

#--------------------: ## ----------------------------------

.PHONY: clean
clean: ## Clean up from the last app run before the next
	- rm /mnt/nfs_storage/${ENVIRONMENT}/tro_investing/logs/*.log
#
	- rm /mnt/nfs_storage/${ENVIRONMENT}/tro_investing/reports/*.rpt
#  @rm src/${app_name}/logs/*.log
#  @rm src/${app_name}/reports/*.rpt
#  @mv src/${app_name)/stage/*.xlsx.bkp src/${app_name)/stage/*.xlsx

#--------------------: ## ----------------------------------

.PHONY: start-service
start-service: ## Start a service on the swarm cluster using the image
	@echo "🚀  Starting the service ..."
	ansible-playbook playbooks/start_service.yaml \
	-e START_SERVER=${start_server} \
	-e SERVER_ENV=${server_env} \
	-e IMAGE_VERSION=${image_version} \
	-e RUN_INTERVAL=${run_interval} \
	-e RUN_DURATION=${run_duration}

--------------------: ## ----------------------------------

setup: ## Set up the pre-commit environment
	uv sync
	uv run pre-commit install

--------------------: ## ----------------------------------

################################################################################

.PHONY: install
install: ## Install the virtual environment and install the pre-commit hooks
	@echo "🚀 Creating virtual environment using uv"
	@uv sync
	@uv run pre-commit install

.PHONY: check
check: ## Run code quality tools.
	@echo "🚀 Checking lock file consistency with 'pyproject.toml'"
	@uv sync --locked
	@echo "🚀 Linting code: Running pre-commit"
	@uv run pre-commit run -a
	@echo "🚀 Static type checking: Running mypy"
	@uv run mypy
	@echo "🚀 Checking for obsolete dependencies: Running deptry"
	@uv run deptry .

.PHONY: test
test: ## Test the code with pytest
	@echo "🚀 Testing code: Running pytest"
	@uv run python -m pytest --cov --cov-config=pyproject.toml --cov-report=xml

.PHONY: publish
publish: # Publish a release to PyPI.
	@echo "🚀 Publishing: Dry run."
	@uvx --from build pyproject-build --installer uv
	@echo "🚀 Publishing."
	@uvx twine upload --repository-url https://upload.pypi.org/legacy/ dist/*

#  .PHONY: build-and-publish
#  build-and-publish: build publish ## Build and publish.

.PHONY: docs
docs: ## Build and serve the documentation
	@echo "🚀 Generating local PDF documentation"
	@pandoc --toc=true -o '/Volumes/SharedSpace/Users/jeff/Project Documentation/Active/TROLoad System Guide.pdf' 'docs/TROLoad System Guide.md'
	@pandoc --toc=true -o "/Volumes/SharedSpace/Users/jeff/Project Documentation/Active/TROLoad User's Guide.pdf" "docs/TROLoad User's Guide.md"
	@uv run mkdocs serve

.PHONY: dr-push-image
dr-push-image:
	docker push jasmit/troloadtrans:${app_version}

################################################################################

.PHONY: help
help:
	@uv run --no-sync python -c "import re; \
	[[print(f'\033[36m{m[0]:<20}\033[0m {m[1]}') for m in re.findall(r'^([a-zA-Z_-]+):.*?## (.*)$$', open(makefile).read(), re.M)] for makefile in ('$(MAKEFILE_LIST)').strip().split()]"

.DEFAULT_GOAL := help
