.PHONY: help run test smoke install clean dev format lint check health
.DEFAULT_GOAL := help

help:        ## Show this help message
	@echo "Document Processing API - Available Commands:"
	@echo
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-15s\033[0m %s\n", $$1, $$2}'

install:     ## Install dependencies using uv
	uv venv --python /opt/homebrew/bin/python3.11
	source .venv/bin/activate && uv pip install -r requirements.txt

dev:         ## Set up development environment
	@if [ ! -f .env ]; then cp .env.example .env; echo "Created .env from .env.example"; fi
	@echo "Development environment ready!"
	@echo "Don't forget to activate the virtual environment: source .venv/bin/activate"

run:         ## Run API server
	uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

run-prod:    ## Run API server in production mode
	uvicorn app.main:app --host 0.0.0.0 --port 8000

test:        ## Run tests
	pytest -q

test-v:      ## Run tests with verbose output
	pytest -v

test-cov:    ## Run tests with coverage report
	pytest --cov=app --cov-report=term-missing

smoke:       ## Test health endpoint
	@echo "Testing health endpoint..."
	@curl -sS $${API_BASE:-http://localhost:8000}/health | jq '.'

smoke-spec:  ## Test plan spec endpoint
	@echo "Testing plan spec endpoint..."
	@curl -sS $${API_BASE:-http://localhost:8000}/plans/calpers/2-at-62/spec | jq '.' || echo "Note: This endpoint requires the JSON file to exist"

health:      ## Quick health check
	@curl -sS $${API_BASE:-http://localhost:8000}/health > /dev/null && echo "✅ API is healthy" || echo "❌ API is not responding"

format:      ## Format code with black
	black app/ tests/

lint:        ## Lint code with flake8
	flake8 app/ tests/

check:       ## Run all checks (lint + test)
	@make lint
	@make test

clean:       ## Clean up temporary files
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	find . -type f -name ".coverage" -delete

docs:        ## Open API documentation in browser
	@echo "Opening API docs at http://localhost:8000/docs"
	@open http://localhost:8000/docs 2>/dev/null || echo "Please open http://localhost:8000/docs in your browser"

logs:        ## Show recent application logs (if using Docker)
	@echo "For local development, check the terminal where 'make run' is running"

status:      ## Show project status
	@echo "📋 Document Processing API Status"
	@echo "================================"
	@echo "Python version: $$(python --version 2>/dev/null || echo 'Not in virtual environment')"
	@echo "FastAPI app: app.main:app"
	@echo "Default port: 8000"
	@echo "Health check: make health"
	@echo "API docs: http://localhost:8000/docs"
	@echo
	@echo "Available endpoints:"
	@echo "  GET  /              - Welcome page"
	@echo "  GET  /health        - Health check"
	@echo "  GET  /docs          - API documentation"
	@echo "  GET  /plans/calpers/2-at-62/spec - Plan specification"