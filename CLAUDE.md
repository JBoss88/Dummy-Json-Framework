## Overview

A Python API test framework targeting the [DummyJSON](https://dummyjson.com) public REST API. The project uses `pytest` for test execution and `python-dotenv` for environment configuration.

## Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run all tests
pytest

# Run a single test file
pytest tests/test_users.py

# Run a single test by name
pytest tests/test_users.py::TestGetUser::test_status_is_200 -v
```

## Architecture

The framework follows a layered design:

```
config/settings.py    — loads .env and exposes BASE_URL, DEFAULT_USERNAME, DEFAULT_PASSWORD
client/http_client.py — low-level HTTP wrapper (sends requests, returns responses)
models/               — dataclasses/Pydantic models for API response shapes
services/             — business-logic layer that calls the HTTP client and returns typed models
tests/                — pytest test files; conftest.py holds shared fixtures
```

Data flow: `tests → services → client → DummyJSON API`

## Conventions
- Type hints required on all functions
- Services take an HttpClient in __init__, never instantiate their own
- Tests never call HttpClient directly — always go through a service
- One test class per endpoint (TestGetUser, TestGetAllUsers, TestLoginUser)

## Configuration

.env is gitignored and values are documented in the table below. `config/settings.py` is the single source of truth for env-backed constants — import from there, not directly from `os.getenv`.

| Variable | Default |
|---|---|
| `BASE_URL` | `https://dummyjson.com` |
| `DEFAULT_USERNAME` | `emilys` |
| `DEFAULT_PASSWORD` | `emilyspass` |

## Important
- Never commit .env — it contains credentials