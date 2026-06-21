# Todo API

A simple CRUD REST API for managing todos. No authentication.

## Tech Stack

- **Language/Framework:** Python (FastAPI)
- **Database:** PostgreSQL  
- **ORM / Migrations:** SQLAlchemy + Alembic
- **Containerization:** Docker & Docker Compose

## Features

- Create, read, update, and delete todos
- Database migrations managed via Alembic
- Fully containerized — runs with a single command

## Prerequisites

- [Docker](https://docs.docker.com/get-docker/)
- [Docker Compose](https://docs.docker.com/compose/) (included with Docker Desktop)

## Getting Started

### 1. Configure environment variables

Copy the example file and fill in your values:

```bash
cp .env.example .env
```

Then edit `.env` as needed.

### 2. Build and start the containers

```bash
docker compose up --build
```

### 3. Generate and apply database migrations

In a separate terminal (with the containers running), generate the initial schema and apply it:

```bash
docker compose exec <service_name> alembic revision --autogenerate -m "init todo schema"
docker compose exec <service_name> alembic upgrade head
```

> Replace `<service_name>` with the name of your app service in `docker-compose.yml` (e.g. `api` or `web`).

The API is now running at **http://0.0.0.0:8000**.

## API Endpoints

| Method   | Endpoint        | Description          |
| -------- | --------------- | -------------------- |
| `GET`    | `/todos`        | List all todos       |
| `GET`    | `/todos/{id}`   | Get a single todo    |
| `POST`   | `/todos`        | Create a new todo    |
| `PUT`    | `/todos/{id}`   | Update a todo        |
| `DELETE` | `/todos/{id}`   | Delete a todo        |

## Useful Commands

```bash
# Stop the containers
docker compose down

# View logs
docker compose logs -f

# Create a new migration after changing models
docker compose exec <service_name> alembic revision --autogenerate -m "your message"

# Apply migrations
docker compose exec <service_name> alembic upgrade head
```