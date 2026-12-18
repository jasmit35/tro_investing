#######################################################################################################################
#  Varables needed by the Makefile (me)
include Makefile_env

.DEFAULT_GOAL := help
.PHONY: *

#========================================================================================================================

help:
	@uv run --no-sync python -c "import re; \
	[[print(f'\033[36m{m[0]:<20}\033[0m {m[1]}') for m in re.findall(r'^([a-zA-Z_-]+):.*?## (.*)$$', open(makefile).read(), re.M)] for makefile in ('$(MAKEFILE_LIST)').strip().split()]"

#========================================================================================================================
#  This section is for handling the Python coding

code-setup: ## Set up the coding environment
	@echo "🚀 Creating virtual environment using uv"
	uv run pre-commit install
	uv sync

#-------------------------------------------------------------------------------

code-format: ## Run ruff to format the code
	uv run ruff format

code-fix: ## Run ruff to fix code, deptry to find obsolete dependencies
	@echo "🚀 Using ruff to fixup any errors"
	uv run ruff check --fix
	@echo "🚀 Checking for obsolete dependencies using deptry"
	@uv run deptry .

code-lint: ## Run ruff to lint the code
	@echo "🚀 Linting code: Running pre-commit"
	uv run ruff check src tests
	uv run ruff format --check src tests
	@echo "🚀 Static type checking: Running mypy"
	uv run mypy src/
	@echo "🚀 Running pre-commit"
	@uv run pre-commit run -a

 : ## -------------------------------------------------------------------------------

test-unit: ## Run the unit test
	@echo "🚀 Testing code..."
	uv run pytest --cov=my_package \
	--cov-report=term-missing tests/unit

test-integration: ## Run the integration test
	uv run pytest \
	tests/unit tests/integration

test-coverage: ## Run the cpverage test
	@uv run python -m pytest --cov --cov-config=pyproject.toml --cov-report=xml

#========: ## =================================================================
#  This section is for Docker

build-image: ## Build the Docker image
	@echo "🚀  Building our docker image..."
	@export DOCKER_BUILDKIT=1
	@export ENVIRONMENT=${srver_env}
	#  docker image build --no-cache -t jasmit/${app_name}:${app_version} .
	docker image build -t jasmit/${app_name}:${app_version} .
	#  @echo "🚀  Running docker scout quickview..."
	#  @docker scout quickview
	#  @echo "🚀  Running docker scout cves..."
	#  @docker scout cves local://jasmit/${app_name}:${app_version}


clean: ## Clean up from the last app run before the next
	- rm /mnt/nfs_storage/${ENVIRONMENT}/tro_investing/logs/*.log
	- rm /mnt/nfs_storage/${ENVIRONMENT}/tro_investing/reports/*.rpt
	#  @rm src/${app_name}/reports/*.rpt
	#  @mv src/${app_name}/stage/*.xlsx.bkp src/${app_name}/stage/*.xlsx


start-service: ## Start a service on the swarm cluster using our image
	@echo "🚀  Using Ansible to start service..."
	ansible-playbook ansible/playbooks/start_service.yaml \
	-e START_SERVER=${start_server} \
	-e SERVER_ENV=${server_env} \
	-e APP_VERSION=${app_version} \


################################################################################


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


publish: # Publish a release to PyPI.
	@echo "🚀 Publishing: Dry run."
	@uvx --from build pyproject-build --installer uv
	@echo "🚀 Publishing."
	@uvx twine upload --repository-url https://upload.pypi.org/legacy/ dist/*


docs: ## Build and serve the documentation
	@echo "🚀 Generating local PDF documentation"
	pandoc --toc=true docs/bugs_and_enhancements.md -o '/Volumes/SharedSpace/project_documentation/other_computer_projects/tro_investing/bugs_and_enhancements.pdf'
	pandoc --toc=true docs/system_guide.md -o /Volumes/SharedSpace/project_documentation/other_computer_projects/tro_investing/system_guide.pdf
	pandoc --toc=true docs/users_guide.md -o /Volumes/SharedSpace/project_documentation/other_computer_projects/tro_investing/users_guide.pdf

.PHONY: dr-get-ip
dr-get-ip:
	@echo "🚀  Cionnecting to running docker container..."
	@docker inspect --format '{{ .NetworkSettings.IPAddress }}' jasmit/troloadtrans:latest

.PHONY: dr-status
dr-status:
	@echo "🚀  Checking the status of all docker containers..."
	@docker ps --all

.PHONY: dr-push-image
dr-push-image:
	docker push jasmit/troloadtrans:${app_version}

################################################################################

.PHONY: deploy-to-test
deploy-to-test:  ## deploy to test
	@echo "🚀  Deploying tro_investing to test environment..."
	ansible-playbook ansible/playbooks/deploy_me.yaml -e HOSTS=${hosts} \
	-e ENV=test -e APP_VERSION=${app_version}


#   ---   EOD   ---
