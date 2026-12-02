# Testing

## Overview

Techlog uses pytest as its automated testing framework.

The tests are located in the `backend/tests/` directory and currently focus on validating API behavior, data validation, CRUD operations, and error handling.

## Test Structure

```text
backend/
└── tests/
    └── test_main.py
```

The `test_main.py` file contains the automated tests for the FastAPI application.

## Testing Tools

The project uses the following tools:

| Tool | Purpose |
|---|---|
| pytest | Executes automated tests |
| FastAPI TestClient | Sends HTTP requests to the application during tests |
| unittest.mock | Creates mock objects and replaces database connections |
| pytest-cov | Measures test coverage |

## Mocking Database Connections

The tests use `Mock` and `patch` from Python's `unittest.mock` module.

Database connections and cursors are simulated during testing.

This approach allows API endpoints to be tested without requiring real database operations for every test.

## Test Coverage

The current test suite contains 17 automatically discovered tests.

The tests cover:

- Main application endpoint
- Client registration
- Invalid client data
- Email validation
- Phone number validation
- Duplicate email handling
- Client retrieval
- Client listing
- Client updates
- Client deletion
- Error handling and database rollback

## Running Tests

From the project root, activate the virtual environment and run:

```bash
pytest backend/tests
```

## Measuring Test Coverage

To generate a test coverage report, navigate to the backend directory and run:

```bash
cd backend
pytest --cov=app --cov-report=term-missing
```

The coverage report identifies which lines of application code were executed during the tests.

The latest recorded coverage result was:

- Total coverage: 98%
- Route coverage: 96%
- Schema coverage: 100%
- Database module coverage: 100%

## Testing Strategy

The project uses automated tests to verify expected API behavior and help detect regressions when application code changes.

Mocking database connections keeps endpoint tests isolated from the PostgreSQL database.