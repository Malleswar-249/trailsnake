import os
from fastapi import
# Trail API Backend

This is a FastAPI backend for the Trail project, providing a robust and scalable API.

## Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Setup Guide](#setup-guide)
- [Prerequisites](#prerequisites)
- [Local Development](#local-development)
- [Docker Compose (Recommended)](#docker-compose-recommended)
- [Running the Application](#running-the-application)
- [API Documentation](#api-documentation)
- [API Client](#api-client)

## Features
:
- **FastAPI**: High-performance, easy-to-use web framework.
- **SQLAlchemy**: Powerful ORM for database interactions.:
- **Pydantic**: Data validation and settings management.
- **PostgreSQL**: Robust relational database.
- **CORS**: Configured for secure cross-origin requests.:
- **Health Check**: Endpoint to monitor API and database status.

## Project Structure

```
.env                 # Environment variables (local secrets)
.env.example         # Template for environment variables
README.md            # Project README
requirements.txt     # Python dependencies
api/
└── client.js        # JavaScript/TypeScript API client
app/
├── __init__.py      # Makes 'app' a Python package
├── config.py        # Application settings and configuration
├── database.py      # SQLAlchemy engine, session, and base setup
├── main.py          # Main FastAPI application entry point
├── models.py        # SQLAlchemy ORM models
├── schemas.py       # Pydantic data validation schemas
└── routers/
    └── endpoints.py # API endpoint definitions
```

## Setup Guide

### Prerequisites
:
Before you begin, ensure you have the following installed:

-   Python 3.9+
-   pip (Python package installer)
-   Docker and Docker Compose (recommended for easy setup)

### Local Development (without Docker Compose)
:
1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd trail-api
    ```

2.  **Create a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: `venv\Scripts\activate`
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure environment variables:**
    Create a `.env` file in the project root by copying `.env.example`:
    ```bash
    cp .env.example .env
    ```
    Edit the `.env` file and update `DATABASE_URL` with your PostgreSQL connection string. If you don't have a local PostgreSQL instance, you'll need to set one up.

    Example `.env` for local PostgreSQL:
    ```
    DATABASE_URL="postgresql+psycopg2://user:password@localhost:5432/mydatabase"
    ```

### Docker Compose (Recommended)

Using Docker Compose simplifies setting up the database and running the application.

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd trail-api
    ```

2.  **Create a `.env` file:**
    Copy `.env.example` to `.env`:
    ```bash
    cp .env.example .env
    ```
    The `DATABASE_URL` in `.env.example` is pre-configured for Docker Compose (`db` is the service name). You can adjust `user`, `password`, and `dbname` if needed, but ensure they match your `docker-compose.yml` (if you were to create one, which is not provided here, but implied by the `db` host).
:
    **Note**: A `docker-compose.yml` file is not provided in this response. If you intend to use Docker Compose, you would typically have a `docker-compose.yml` file that defines services for your FastAPI app and a PostgreSQL database.
:
    Example `docker-compose.yml` (for reference, not part of the generated files):
    ```yaml
    version: '3.8'

    services:
    db:
        image: postgres:16-alpine
        environment:
        POSTGRES_DB: dbname
        POSTGRES_USER: user
        POSTGRES_PASSWORD: password
        ports:
        - "5432:5432"
        volumes:
        - pg_data:/var/lib/postgresql/data

    app:
        build: .
        ports:
        - "8000:8000"
        volumes:
        - .:/app
        environment:
        DATABASE_URL: postgresql+psycopg2://user:password@db:5432/dbname
        CORS_ORIGINS: "['http://localhost:3000', 'http://localhost:8000']"
        depends_on:
        - db

    volumes:
    pg_data:
    ```

3.  **Build and run with Docker Compose:**
    ```bash
    docker-compose up --build
    ```

## Running the Application

After setting up your environment (either locally or with Docker Compose):

1.  **Activate your virtual environment (if not using Docker Compose):**
    ```bash
    source venv/bin/activate
    ```

2.  **Run the FastAPI application:**
    ```bash
    uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
    ```
    The `--reload` flag is useful for development as it restarts the server on code changes.
:
    The API will be accessible at `http://localhost:8000`.

## API Documentation

Once the server is running, you can access the interactive API documentation:

-   **Swagger UI**: `http://localhost:8000/docs`
-   **ReDoc**: `http://localhost:8000/redoc`

## API Client

The `api/client.js` file provides a basic JavaScript/TypeScript client for interacting with the API.
:
### Example Usage (in a browser or Node.js environment):

```javascript
import { getHealthStatus } from './api/client';

async function checkApiHealth() {
    try {
        const health = await getHealthStatus();
        console.log('API Health:', health);
    } catch (error) {
        console.error('Error checking API health:', error);
    }
}

checkApiHealth();
```
