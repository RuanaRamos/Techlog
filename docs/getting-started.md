# Getting Started

This guide explains how to set up and run the Techlog backend locally.

## Prerequisites

Before starting, make sure you have installed:

- Python 3.12 or later
- PostgreSQL
- Git

## 1. Clone the Repository

Clone the Techlog repository:

```bash
git clone https://github.com/RuanaRamos/Techlog.git
```

Navigate to the project directory:

```bash
cd Techlog
```

## 2. Create a Virtual Environment

Create a Python virtual environment:

```bash
python3 -m venv .venv
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

## 3. Install Dependencies

Install the backend dependencies:

```bash
pip install -r backend/requirements.txt
```

## 4. Configure Environment Variables

Create a .env file in the project root directory (the same directory as .gitignore).

Configure the following environment variables:

```env
DB_NAME=your_database_name
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_HOST=localhost
DB_PORT=5432
```

Replace the example values with your PostgreSQL configuration.

**Never commit your `.env` file to GitHub.**

## 5. Run the Backend

Navigate to the backend directory:

```bash
cd backend
```

Start the development server:

```bash
uvicorn app.main:app --reload
```

The backend will be available at:

http://127.0.0.1:8000

## 6. Access the API Documentation

FastAPI automatically generates interactive API documentation.

Open Swagger UI in your browser:

http://127.0.0.1:8000/docs

You can use Swagger UI to explore the endpoints and test API requests.

## 7. Run Tests

From the project root, run:

```bash
pytest backend/tests
```

To run the tests and generate a coverage report:

```bash
pytest --cov=app --cov-report=term-missing
```