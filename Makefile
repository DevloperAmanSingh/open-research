.PHONY: install lint fmt test test-integration

install:
	uv sync --extra llm

lint:
	uv run ruff check .
	uv run mypy src/openresearch

fmt:
	uv run ruff format .
	uv run ruff check . --fix

test:
	uv run pytest

test-integration:
	uv run pytest -m integration

.PHONY: up up-full down logs migrate

up:
	docker compose -f infra/docker-compose.yml up -d qdrant neo4j

up-full:
	docker compose -f infra/docker-compose.yml --profile parsers --profile observability up -d

down:
	docker compose -f infra/docker-compose.yml --profile parsers --profile observability down

logs:
	docker compose -f infra/docker-compose.yml logs -f

migrate:
	uv run python infra/neo4j/migrate.py

.PHONY: api ingest ask

api:
	uv run uvicorn openresearch.api.app:app --reload

ingest:
	uv run python -m openresearch.cli ingest $(path)

ask:
	uv run python -m openresearch.cli ask "$(q)"
