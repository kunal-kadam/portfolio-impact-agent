# Portfolio Impact Intelligence Agent

An AI-assisted early-warning system that asks: *has anything happened that could materially affect my
portfolio, directly or indirectly?* It is not a news summarizer. See `docs/adr/` for architecture decisions.

**Status: Phase 1, Foundation.** Health endpoint, configuration, test harness, Docker setup.
Portfolio ingestion, persistence and valuation follow in the next steps.

## Requirements

- Python 3.12+
- Docker Desktop (for PostgreSQL and the API container)
- VS Code with the recommended extensions (prompted on first open)

No API keys, brokerage accounts or internet access to market data are needed.

## Setup (local, Windows or macOS)

```bash
python -m venv .venv
# Windows:   .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate

pip install -r requirements-dev.txt
pip install -e .
cp .env.example .env
```

## Run the tests

```bash
pytest
pytest -m unit          # fast, no I/O
pytest -m api           # in-process HTTP tests
pytest --cov            # coverage report
```

## Quality checks

```bash
ruff check .
ruff format --check .
mypy
```

## Run the API

Option A, locally:

```bash
uvicorn portfolio_impact.api.main:app --reload --port 8000
```

Option B, with Docker:

```bash
docker compose up --build
```

Then open:
- Health: http://localhost:8000/api/v1/health
- API docs: http://localhost:8000/api/docs

## Project layout

```
src/portfolio_impact/   application package (config, api, domain packages)
tests/                  unit, api, integration, contract, security tests
docs/adr/               architecture decision records
scripts/                developer utilities
```

## Working rules

- Never commit `.env` or any real credential. `.env.example` holds names only.
- Money uses `Decimal`. Timestamps are UTC.
- LLM output never decides alerts. See the implementation plan in the project for the full rule set.
- All sample data is synthetic and must say so in its header.
