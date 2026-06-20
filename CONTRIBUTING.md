# Contributing

## Setup
```bash
make install            # uv sync (+ llm extra)
pre-commit install
make up && make migrate # local Qdrant + Neo4j
```

## Workflow
- TDD: write the failing test first, then the minimal implementation.
- `make lint` (ruff + mypy) and `make test` must pass before commit.
- Integration tests (`@pytest.mark.integration`) need live services/models: `make test-integration`.
- Keep the dependency rule: foundational subpackages (`openresearch.schemas`, `openresearch.ids`) import nothing else internal; later, `api` depends on `ingestion` + `agents`, and those never import each other or `api`.
- Model id strings live only in provider config, addressed by role alias.
