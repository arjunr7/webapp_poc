# Architecture

Last updated: 2026-12-26. This document describes what exists today. Planned work is listed at the end.

## Overview

The application is a Django web app that stores its data in PostgreSQL. Both run as Docker containers, started together by Docker Compose. Code lives on GitHub, where an automated pipeline checks every change.

## Components

| Component | What it is | Job |
|---|---|---|
| `web` container | Django app served by gunicorn, built from the `Dockerfile` | Handles web requests and talks to the database |
| `db` container | Official `postgres:17` image | Stores all application data |
| `postgres_data` volume | Docker-managed storage | Keeps database files when containers are restarted or rebuilt |
| `.env` file | Local settings file, never committed | Supplies secrets and settings |
| GitHub repository | Private repo with branches `dev`, `test`, `main` | Stores code and history |
| GitHub Actions | Workflow in `.github/workflows/ci.yml` | Runs automated checks on every change |

## How the pieces connect

```mermaid
flowchart LR
  B[Browser] -->|localhost:8000| W[web container: gunicorn and Django]
  W -->|host: db, port 5432| D[(db container: Postgres 17)]
  D --- V[(postgres_data volume)]
  E[.env file] -.->|environment variables| W
  E -.->|environment variables| D
```

### The path of a request

1. The browser sends a request to `localhost:8000`.
2. Docker forwards that port to the `web` container.
3. gunicorn passes the request to Django.
4. Django queries Postgres at the hostname `db`, port 5432, using the credentials it was given.
5. Django builds a response and sends it back along the same path.

### Networking

Docker Compose creates a private network for the stack. Each service is reachable by its service name, so the app connects to the database at the host `db`. Inside a container, `localhost` means that container itself, not the laptop. When Django runs directly on the laptop, the database host is `localhost`, because Compose publishes port 5432 to the laptop.

Published ports (`ports:` in `docker-compose.yml`) are for local convenience. In production the database must not be reachable from outside; only a proxy or load balancer should be.

## Configuration flow

```
.env  ->  Docker Compose  ->  container environment  ->  os.environ  ->  settings.py
```

- The same code and the same image run in every environment. Only the values differ.
- Compose overrides `POSTGRES_HOST` to `db` for the `web` container, because the value in `.env` (`localhost`) is for running Django on the laptop.
- Variables in use: `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`, `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_HOST`, `POSTGRES_PORT`.

## Continuous integration

```mermaid
flowchart LR
  P[Pull request or push to dev, test, main] --> R[GitHub Actions runner]
  R --> S[Temporary Postgres service]
  R --> C1[ruff check]
  R --> C2[ruff format check]
  R --> C3[pytest]
```

On each pull request, and each push to `dev`, `test` or `main`, GitHub starts a fresh Linux machine, installs the dependencies from `requirements-dev.txt`, starts a throwaway Postgres container, and runs the code checks and tests. The CI environment variables mirror the ones in `.env`. The CI credentials are for a temporary database that disappears after the run.

## Environments and branches

| Branch | Environment | Notes |
|---|---|---|
| `dev` | Developer laptop | Features are merged here first |
| `test` | UAT | Same code as `dev` after promotion; the owner reviews here |
| `main` | Production | Identical to `test` after promotion |

Changes are promoted forward by pull request using merge commits, so each environment holds exactly the same commits.

## Security measures in place

- Secrets are read from the environment. `.env` is git-ignored and listed in `.dockerignore`, so it is never committed or baked into an image.
- `DEBUG` defaults to off. `SECRET_KEY` has no default, so a missing key stops the app instead of running insecurely.
- The container runs the app as an unprivileged user (`appuser`), not root.
- The CI workflow has read-only repository permissions.
- Dependency versions are pinned for repeatable builds.

## Planned next

- Data model and core shop features (Phase 1)
- Nginx in front of gunicorn, with static file serving and load-balancing practice
- Payments, security baseline and first deployment on a free-tier VM (Phase 2)
- Terraform-managed AWS environment (Phase 3)
- Hardening, backups, monitoring (Phase 4)
- Production launch and the owner analytics dashboard (Phases 5 and 6)

See the roadmap document for dates and details.
