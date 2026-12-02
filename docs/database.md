# Database

## Overview

Techlog uses PostgreSQL as its relational database management system.

The backend connects to PostgreSQL using the Psycopg library.

## Database Table: clientes

The current database includes a `clientes` table to store client information.

### Table Structure

| Column | Data Type | Nullable | Description |
|---|---|---|---|
| id | INTEGER | No | Primary key, automatically generated |
| nome | VARCHAR(100) | No | Client name |
| email | VARCHAR(150) | No | Client email address |
| telefone | VARCHAR(20) | Yes | Client phone number |
| endereco | VARCHAR(200) | Yes | Client address |

### Constraints and Indexes

The `clientes` table includes the following constraints:

- `clientes_pkey`: primary key constraint on `id`.
- `cliente_email_unique`: prevents duplicate email addresses.
- `cliente_telefone_unique`: prevents duplicate phone numbers.

## Database Connection

The backend uses Psycopg to establish connections to PostgreSQL.

The connection logic is implemented in:

`backend/app/database/database.py`

The `conectar()` function creates a database connection using configuration values loaded from environment variables.

## Environment Variables

Database configuration is stored in a `.env` file located in the project root.

The application uses `python-dotenv` to load these variables and Python's `os.getenv()` to retrieve their values.

The following variables are used:

| Variable | Description |
|---|---|
| DB_NAME | PostgreSQL database name |
| DB_USER | Database username |
| DB_PASSWORD | Database password |
| DB_HOST | Database host |
| DB_PORT | Database port |

Sensitive credentials are kept outside the application source code.

The `.env` file must not be committed to the Git repository.

## Data Validation

The API uses Pydantic schemas to validate client data before database operations.

PostgreSQL also enforces database-level constraints, such as primary keys and unique email and phone numbers.

This provides an additional layer of data integrity.

## Privacy Considerations

The `ClienteResposta` schema intentionally excludes the client's address from API responses.

This helps prevent unnecessary exposure of personal information.