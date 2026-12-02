# Architecture

## Overview

Techlog uses a modular backend architecture built with Python and FastAPI.

The backend is organized into separate modules to keep database access, API routes, and data validation responsibilities independent.

## Project Structure

```text
backend/
└── app/
    ├── database/
    │   ├── __init__.py
    │   └── database.py
    ├── routes/
    │   ├── __init__.py
    │   └── cliente.py
    ├── schemas/
    │   ├── __init__.py
    │   └── cliente.py
    ├── __init__.py
    └── main.py
```

## Main Components

### 1. Main Application (`main.py`)

The main entry point of the FastAPI application.

It initializes the application and registers the API routes.

### 2. Database (`database/`)

Responsible for database connectivity.

- `database.py`: manages the connection to the PostgreSQL database.

### 3. Routes (`routes/`)

Contains the API endpoints and request handling logic.

- `cliente.py`: implements the client endpoints, including create, read, update, and delete operations.

### 4. Schemas (`schemas/`)

Defines data structures and validation rules using Pydantic.

- `cliente.py`: defines the client data schemas and validates incoming data.

## Request Flow

A typical API request follows this flow:

1. The client sends an HTTP request to a FastAPI endpoint.
2. FastAPI routes the request to the corresponding function in `routes/`.
3. Pydantic schemas validate the incoming data.
4. The route interacts with the database module when database access is required.
5. The application returns an HTTP response to the client.

## Database

Techlog uses PostgreSQL to store application data.

The backend accesses the database through the database module, keeping connection logic separate from route handling.

## Current Architecture Status

The current backend includes:

- Modular application structure
- PostgreSQL database integration
- REST API endpoints for client management
- Pydantic data validation
- Automated tests with pytest

## Testing (tests/)

The backend tests are organized in a dedicated directory.

test_main.py: contains automated tests for the API endpoints.

The project uses pytest and mocks database connections during testing to avoid depending on a real database for each test.