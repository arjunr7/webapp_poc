# Coffee Shop Web App (working title)

An e-commerce website for a friend's coffee business. It is also a hands-on learning project covering backend development, DevOps and security.

**Status:** early development. The foundations are in place (containers, database, automated checks). Shop features are not built yet.

## Tech stack

- Python 3.12 and Django
- PostgreSQL 17
- Docker and Docker Compose
- gunicorn (application server)
- GitHub Actions (automated checks)
- pytest, pytest-django and Ruff (testing and code quality)

## Prerequisites

- Git
- Docker Desktop, running
- Python 3.12 (only needed to run the checks or the app outside Docker)

## Quick start (everything in Docker)

1. Clone the repository and open the folder in a terminal.
2. Create your environment file from the template:
   - PowerShell: `Copy-Item .env.example .env`
   - Mac or Linux: `cp .env.example .env`
3. Open `.env` and set real values:
   - `SECRET_KEY`: generate one with
     `python -c "import secrets; print(secrets.token_urlsafe(50))"`
   - `POSTGRES_PASSWORD`: any local password
   - `DEBUG=True` for local work
4. Start the stack: `docker compose up -d --build`
5. Create the database tables: `docker compose exec web python manage.py migrate`
6. Open http://localhost:8000. You should see the Django welcome page.

Stop everything with `docker compose down`. Your data is kept. Use `docker compose down -v` only when you want to delete the database data.

## Running the app outside Docker (optional)

Useful for fast development and debugging.

1. Create and activate a virtual environment, then install the dependencies:
   ```
   python -m venv .venv
   .venv\Scripts\Activate.ps1        # PowerShell on Windows
   pip install -r requirements-dev.txt
   ```
2. Start only the database: `docker compose up -d db`
3. In `.env`, keep `POSTGRES_HOST=localhost`.
4. Run `python manage.py migrate`, then `python manage.py runserver`.

## Running the checks

These are the same checks the CI pipeline runs. Run them before every push.

```
ruff format .
ruff check .
pytest
```

## Branches and workflow

| Branch | Purpose |
|---|---|
| `dev` | Day-to-day integration branch |
| `test` | UAT: where the owner tries changes before release |
| `main` | Production |

1. Create a branch from `dev`: `feature/<short-name>`.
2. Push it and open a pull request into `dev`.
3. Wait for the CI checks to pass, then merge.
4. To release, open a pull request from `dev` into `test`, then from `test` into `main`. Use **Create a merge commit** (not squash or rebase) so the branches stay identical.

Changes only move forward: `dev` to `test` to `main`. Never commit directly to `test` or `main`.

## Project layout

```
config/                  Django project: settings, URLs, WSGI entry point
manage.py                Django command-line tool
tests/                   Automated tests
docs/                    Architecture notes, runbook, decision records
Dockerfile               Recipe for the application image
docker-compose.yml       Runs the app and database together
requirements.txt         Packages needed to run the app
requirements-dev.txt     Adds the testing and code-quality tools
.env.example             Template of required settings (copy to .env)
.github/workflows/       CI pipeline definition
```

## Configuration

All settings come from environment variables, never from the code. See `.env.example` for the full list. The real `.env` file is never committed and is never copied into the Docker image.

## Documentation

- [Architecture](docs/architecture.md): how the pieces fit together
- [Runbook](docs/runbook.md): everyday commands and troubleshooting
- [Decision records](docs/adr/): why key choices were made

## Known limitations

- Static files (CSS for the Django admin) are not served inside the container yet. The admin looks unstyled until a web server such as Nginx is added.
- No shop features have been built yet.
