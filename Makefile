# BupSerena Makefile
# Phase-based development workflow

.PHONY: help install test lint type-check coverage clean docs build release
.DEFAULT_GOAL := help

# Variables
PYTHON := python3.9
PIP := pip
PACKAGE_NAME := bupserena
SRC_DIR := src
TEST_DIR := tests
VENV := .venv

help: ## Show this help message
	@echo "BupSerena Development Makefile"
	@echo "================================"
	@echo "Available targets:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'

# Environment setup
venv: ## Create virtual environment
	$(PYTHON) -m venv $(VENV)
	$(VENV)/bin/pip install --upgrade pip setuptools wheel

install: ## Install dependencies
	$(PIP) install -r requirements.txt
	$(PIP) install -r requirements-dev.txt
	$(PIP) install -e .

install-prod: ## Install production dependencies only
	$(PIP) install -r requirements.txt
	$(PIP) install -e .

# Testing
test: ## Run all tests
	pytest $(TEST_DIR)

test-unit: ## Run unit tests only
	pytest $(TEST_DIR) -m "unit"

test-integration: ## Run integration tests only
	pytest $(TEST_DIR) -m "integration"

test-slow: ## Run slow tests
	pytest $(TEST_DIR) -m "slow"

test-mcp: ## Run MCP integration tests (requires MCP servers)
	pytest $(TEST_DIR) -m "mcp"

test-phase-0: ## Run Phase 0 tests
	pytest $(TEST_DIR)/phase_0/

test-phase-1: ## Run Phase 1 tests
	pytest $(TEST_DIR)/phase_1/

# Code quality
lint: ## Run linter
	ruff check $(SRC_DIR) $(TEST_DIR)
	ruff format --check $(SRC_DIR) $(TEST_DIR)

lint-fix: ## Fix linting issues
	ruff check --fix $(SRC_DIR) $(TEST_DIR)
	ruff format $(SRC_DIR) $(TEST_DIR)

type-check: ## Run type checker
	mypy $(SRC_DIR)/$(PACKAGE_NAME)

coverage: ## Run tests with coverage
	pytest $(TEST_DIR) --cov=$(SRC_DIR)/$(PACKAGE_NAME) --cov-report=html --cov-report=term

coverage-xml: ## Generate XML coverage report
	pytest $(TEST_DIR) --cov=$(SRC_DIR)/$(PACKAGE_NAME) --cov-report=xml

# Quality gates
quality-gate-phase-0: ## Phase 0 quality gate
	@echo "Running Phase 0 quality gate..."
	make test-phase-0
	make lint
	make type-check
	make coverage
	@echo "✅ Phase 0 quality gate passed"

quality-gate-phase-1: ## Phase 1 quality gate
	@echo "Running Phase 1 quality gate..."
	make test-phase-1
	make test-unit
	make lint
	make type-check
	make coverage
	python scripts/symbol_extraction_accuracy_test.py
	@echo "✅ Phase 1 quality gate passed"

# Performance testing
perf-test: ## Run performance tests
	python scripts/performance_test.py

perf-baseline: ## Establish performance baseline
	python scripts/performance_baseline.py

perf-regression: ## Check for performance regression
	python scripts/performance_regression_test.py

# Documentation
docs: ## Generate documentation
	mkdocs build

docs-serve: ## Serve documentation locally
	mkdocs serve

# Build and release
clean: ## Clean build artifacts
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	rm -rf htmlcov/
	rm -rf .coverage
	rm -rf .pytest_cache/
	rm -rf .mypy_cache/
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

build: clean ## Build package
	python -m build

release-test: build ## Release to test PyPI
	twine upload --repository testpypi dist/*

release: build ## Release to PyPI
	twine upload dist/*

# Development utilities
dev-setup: venv install ## Complete development setup
	pre-commit install
	@echo "✅ Development environment ready"

check-all: ## Run all quality checks
	make lint
	make type-check
	make test
	make coverage

pre-commit: ## Run pre-commit hooks
	pre-commit run --all-files

# Phase management
phase-status: ## Show current phase status
	@echo "Current Phase: $$(python -c 'import bupserena; print(bupserena.CURRENT_PHASE)')"
	@echo "Available features:"
	@python -c 'import bupserena; [print(f"  ✅ {f}") for f in bupserena.get_available_features()]'

phase-advance: ## Advance to next phase (with validation)
	python scripts/phase_advance.py

# Emergency procedures
emergency-rollback: ## Emergency rollback to previous phase
	@echo "🚨 EMERGENCY ROLLBACK INITIATED"
	python scripts/emergency_rollback.py

health-check: ## System health check
	python scripts/health_check.py

# CI/CD targets
ci-test: ## CI test suite
	pytest $(TEST_DIR) --cov=$(SRC_DIR)/$(PACKAGE_NAME) --cov-report=xml --junit-xml=junit.xml

ci-quality: ## CI quality checks
	ruff check $(SRC_DIR) $(TEST_DIR) --output-format=github
	mypy $(SRC_DIR)/$(PACKAGE_NAME)

# Installation verification
verify-install: ## Verify installation
	python -c "import bupserena; print(f'BupSerena {bupserena.__version__} installed successfully')"
	python -c "import bupserena; print(f'Phase {bupserena.CURRENT_PHASE} features: {bupserena.get_available_features()}')"

# Development commands
dev-test: ## Quick development test
	pytest $(TEST_DIR) -x -v

dev-lint: ## Quick development lint
	ruff check $(SRC_DIR) --fix

dev-format: ## Format code
	ruff format $(SRC_DIR) $(TEST_DIR)

# Monitoring and debugging
profile: ## Profile application performance
	python -m cProfile -o profile.stats scripts/profile_analysis.py
	python scripts/profile_viewer.py

memory-check: ## Check for memory leaks
	python scripts/memory_leak_detector.py

benchmark: ## Run benchmarks
	python scripts/benchmark_suite.py