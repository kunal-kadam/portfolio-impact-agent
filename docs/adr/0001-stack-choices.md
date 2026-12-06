# ADR-0001: Initial stack and repository layout

Status: Accepted (Phase 1)
Date: 2026-12-06

## Context

The product spec asks for a provider-independent, offline-capable portfolio intelligence system with
deterministic core logic and replaceable external integrations. It names Python 3.12+, FastAPI, Pydantic,
SQLAlchemy, Alembic, PostgreSQL with pgvector, Streamlit, APScheduler, pytest, Ruff, mypy and Docker Compose.

## Decisions

1. **Python 3.12**, dependencies pinned in `requirements.txt` and `requirements-dev.txt`.
2. **Src layout** (`src/portfolio_impact`). Tests import the installed package, not the working tree.
3. **FastAPI under `/api/v1`**, OpenAPI at `/api/openapi.json`.
4. **pydantic-settings** for configuration. All variables use the `PIA_` prefix. Secrets are `SecretStr`.
5. **PostgreSQL 16 with pgvector** in Docker Compose is the standard dev database.
6. **Offline by default.** All providers are mocks. Tests block outbound sockets (`tests/conftest.py`).
7. **Ruff and mypy --strict** are enforced on `src/`.
8. **Phase 1 has no news, LLM, scoring or alert logic.** The domain packages exist as empty placeholders
   so that imports and boundaries are fixed early.

## Consequences

- Pins must be upgraded deliberately, with the full suite run before each change.
- Phase 1 has no database tables yet. Alembic is added with the first migration in the next Phase 1 step.
