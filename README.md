# Dummy JSON API Test Framework

A Python API test framework targeting the [DummyJSON](https://dummyjson.com) public REST API, built with `pytest` and `pydantic`.

---

## Overview

The API endpoints and response shapes were first explored and validated in **Postman** before being codified into this framework. Postman was used to inspect raw responses, confirm status codes, and understand nested object structures — that groundwork directly informed the Pydantic models and service layer built here.

---

## Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.13 | Language |
| pytest | Test runner |
| pydantic | Response model validation |
| requests | HTTP client |
| python-dotenv | Environment configuration |
| Postman | API exploration and response inspection |
| GitHub Actions | CI pipeline |

---

## Project Structure

```
.
├── client/
│   └── http_client.py      # Low-level HTTP wrapper (GET, POST)
├── config/
│   └── settings.py         # Loads .env and exposes constants
├── models/
│   ├── user.py             # Pydantic models for /users responses
│   └── product.py          # Pydantic models for /products responses
├── services/
│   ├── user_service.py     # Business logic for /users endpoints
│   └── product_service.py  # Business logic for /products endpoints
├── tests/
│   ├── conftest.py         # Shared pytest fixtures
│   ├── test_users.py       # Tests for /users endpoints
│   └── test_products.py    # Tests for /products endpoints
└── .github/
    └── workflows/
        └── ci.yml          # GitHub Actions CI workflow
```

Data flow: `tests → services → client → DummyJSON API`

---

## Setup

**1. Clone the repo**

```bash
git clone https://github.com/jacksonboss/Dummy-Json-Framework.git
cd Dummy-Json-Framework
```

**2. Create and activate a virtual environment**

```bash
python -m venv venv
source venv/bin/activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure environment**

Create a `.env` file in the project root:

```
BASE_URL=https://dummyjson.com
DEFAULT_USERNAME=emilys
DEFAULT_PASSWORD=emilyspass
```

---

## Running Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run a single file
pytest tests/test_users.py

# Run a single test
pytest tests/test_users.py::TestGetUser::test_status_is_200 -v
```

---

## Endpoints Covered

| Method | Endpoint | Test Class |
|---|---|---|
| GET | `/users/{id}` | `TestGetUser` |
| GET | `/users` | `TestGetAllUsers` |
| POST | `/auth/login` | `TestLoginUser` |
| POST | `/products/add` | `TestAddProduct` |

---

## Docker

You can run the full test suite inside a container without setting up a local Python environment.

**Build the image**

```bash
docker build -t dummy-json-framework .
```

**Run the tests**

```bash
docker run --rm dummy-json-framework
```

To pass credentials at runtime instead of baking them into the image:

```bash
docker run --rm \
  -e DEFAULT_USERNAME=emilys \
  -e DEFAULT_PASSWORD=emilyspass \
  dummy-json-framework
```

The `.dockerignore` excludes `.env`, `__pycache__`, `.pytest_cache`, `*.pyc`, and `.git` from the build context, so secrets are never copied into the image.

---

## CI

Tests run automatically on every push and pull request to `main` via GitHub Actions. The workflow installs dependencies and runs the full suite against the live DummyJSON API.

Credentials are stored as repository secrets (`DEFAULT_USERNAME`, `DEFAULT_PASSWORD`) and injected at runtime.
