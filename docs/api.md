# API Documentation

## Overview

The Techlog backend provides a REST API built with FastAPI.

The current API supports client management operations, including creating, retrieving, listing, updating, and deleting clients.

**Base URL (local development):**

```text
http://127.0.0.1:8000
```

All client endpoints use the `/clientes` prefix.

## Client Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/clientes/` | Register a new client |
| GET | `/clientes/` | List all clients |
| GET | `/clientes/{cliente_id}` | Retrieve a client by ID |
| PUT | `/clientes/{cliente_id}` | Update a client |
| DELETE | `/clientes/{cliente_id}` | Delete a client |

## 1. Register a Client

**POST** `/clientes/`

Creates a new client.

### Request Body

```json
{
  "nome": "Maria Silva",
  "email": "maria@example.com",
  "telefone": "+493012345678",
  "endereco": "Alexanderplatz 1, Berlin"
}
```

### Field Validation

| Field | Validation |
|---|---|
| nome | 3–100 characters; letters and spaces only |
| email | Must be a valid email address |
| telefone | Must be a valid German phone number |
| endereco | 5–200 characters; letters, numbers, spaces, commas, periods, and hyphens |

### Successful Response

**200 OK**

```json
{
  "message": "Cliente cadastrado com sucesso."
}
```

### Possible Errors

- `409 Conflict`: Email or phone number already registered.
- `422 Unprocessable Entity`: Request data failed validation.

## 2. List Clients

**GET** `/clientes/`

Returns a list of registered clients.

### Query Parameters

| Parameter | Default | Restrictions |
|---|---:|---|
| skip | 0 | Minimum: 0 |
| limit | 10 | Minimum: 1; maximum: 100 |

### Example Request

```text
GET /clientes/?skip=0&limit=10
```

### Successful Response

**200 OK**

```json
[
  {
    "id": 1,
    "nome": "Maria Silva",
    "email": "maria@example.com",
    "telefone": "+493012345678"
  }
]
```

The response does not include the client's address.

## 3. Retrieve a Client

**GET** `/clientes/{cliente_id}`

Retrieves a specific client using its ID.

### Example Request

```text
GET /clientes/1
```

### Successful Response

**200 OK**

```json
{
  "id": 1,
  "nome": "Maria Silva",
  "email": "maria@example.com",
  "telefone": "+493012345678"
}
```

### Possible Errors

- `404 Not Found`: Client does not exist.
- `422 Unprocessable Entity`: Invalid path parameter.

## 4. Update a Client

**PUT** `/clientes/{cliente_id}`

Updates the information of an existing client.

The request requires all fields defined by the `CadastrarCliente` schema.

### Example Request

```text
PUT /clientes/1
```

### Request Body

```json
{
  "nome": "Maria Santos",
  "email": "maria.santos@example.com",
  "telefone": "+493012345678",
  "endereco": "Alexanderplatz 2, Berlin"
}
```

### Successful Response

**200 OK**

```json
{
  "message": "Cliente atualizado com sucesso."
}
```

### Possible Errors

- `404 Not Found`: Client does not exist.
- `409 Conflict`: Email or phone number already registered.
- `422 Unprocessable Entity`: Request data failed validation.

## 5. Delete a Client

**DELETE** `/clientes/{cliente_id}`

Deletes a client using its ID.

### Example Request

```text
DELETE /clientes/1
```

### Successful Response

**200 OK**

```json
{
  "message": "Cliente deletado com sucesso."
}
```

### Possible Errors

- `404 Not Found`: Client does not exist.
- `500 Internal Server Error`: An unexpected error occurred while deleting the client.

## Data Validation and Response Models

The API uses Pydantic schemas to validate incoming data and structure responses.

### CadastrarCliente

Defines the data required to register or update a client:

- `nome`
- `email`
- `telefone`
- `endereco`

### ClienteResposta

Defines the public client response:

- `id`
- `nome`
- `email`
- `telefone`

The address is intentionally excluded from the response model.

## Interactive API Documentation

FastAPI automatically generates interactive API documentation.

During local development, access:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`