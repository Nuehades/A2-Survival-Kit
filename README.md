# A2 Survival Kit

A2 Survival Kit is a small FastAPI application for managing survival items through both a REST API and a simple browser-based UI.

## What the app does

- Provides CRUD endpoints for survival items
- Stores items in PostgreSQL when a database is available
- Falls back to an in-memory repository when PostgreSQL is unavailable
- Exposes a simple HTML interface at the root URL for creating and viewing items
- Includes Docker support for running the app and database together

## Features

- Create, list, retrieve, update, and delete items
- Browser UI for quick interaction
- Startup fallback to in-memory storage for local development
- Docker Compose configuration for app and database services

## Project structure

- `survival_kit.py` — main FastAPI app entry point
- `src/routes.py` — API routes for item operations
- `src/service.py` — business logic for the item service
- `src/repository/` — repository implementations for PostgreSQL and in-memory storage
- `templates/` — HTML template for the browser UI

## Running locally

1. Create and activate a virtual environment
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the app:
   ```bash
   uvicorn survival_kit:app --reload
   ```
4. Open the app in your browser at:
   ```text
   http://127.0.0.1:8000/
   ```

## Running with Docker

You can also start the app and PostgreSQL using Docker Compose:

```bash
docker compose up --build
```

## Notes

- The app will use PostgreSQL if the configured database is reachable.
- If PostgreSQL is not available, the app will continue running in in-memory mode for local testing.
