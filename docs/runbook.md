# Runbook

Everyday commands and fixes. Commands are for PowerShell on Windows unless noted.

## Daily git flow

```
git switch dev
git pull
git switch -c feature/<short-name>      # start a change
# ... edit, then run the checks ...
git add .
git commit -m "Describe the change"
git push -u origin feature/<short-name> # then open a pull request into dev
```

After the pull request is merged: `git switch dev`, `git pull`, and delete the old branch with `git branch -d feature/<short-name>`.

Check `git status` before committing. `.env` must never appear in the list.

## Promoting a release

1. Open a pull request with base `test` and compare `dev`. Wait for green checks and merge with **Create a merge commit**.
2. Review the result in UAT.
3. Open a pull request with base `main` and compare `test`. Merge with **Create a merge commit**.

Do not use squash or rebase merges for promotion pull requests; they make the branches drift apart.

For a command-line promotion after review and checks are complete, merge `dev` into `test`, then test into `main` after UAT:

```
git switch dev
git pull --ff-only origin dev
git switch test
git pull --ff-only origin test
git merge --no-ff dev -m "Merge dev into test"
git push origin test

# After reviewing the release in UAT:
git switch main
git pull --ff-only origin main
git merge --no-ff test -m "Merge test into main"
git push origin main
```

## Docker commands

| Task | Command |
|---|---|
| Start everything (rebuild images) | `docker compose up -d --build` |
| Start only the database | `docker compose up -d db` |
| Show running containers | `docker compose ps` |
| Follow the app logs | `docker compose logs -f web` |
| Follow the database logs | `docker compose logs -f db` |
| Stop (data kept) | `docker compose down` |
| Stop and delete all database data | `docker compose down -v` |
| Open a shell inside the app container | `docker compose exec web sh` |

## Django commands inside the container

```
docker compose exec web python manage.py migrate
docker compose exec web python manage.py createsuperuser
docker compose exec web python manage.py check
```

Outside Docker, run the same commands without the `docker compose exec web` prefix, with the virtual environment active and the database container running.

## Running the checks

```
ruff format .
ruff check .
pytest
```

CI runs the same commands. If they pass locally but fail in CI, compare the environment: operating system (Windows vs Linux), environment variables, and the database.

## Environment variables

| Variable | Meaning | Local example |
|---|---|---|
| `SECRET_KEY` | Django signing key. Never share or commit. | long random string |
| `DEBUG` | `True` only for local development | `True` |
| `ALLOWED_HOSTS` | Comma-separated host names the app answers to | `localhost,127.0.0.1` |
| `POSTGRES_DB` | Database name | `coffee` |
| `POSTGRES_USER` | Database user | `coffee` |
| `POSTGRES_PASSWORD` | Database password | local only |
| `POSTGRES_HOST` | `localhost` outside Docker; Compose overrides to `db` | `localhost` |
| `POSTGRES_PORT` | Database port | `5432` |

Generate a secret key: `python -c "import secrets; print(secrets.token_urlsafe(50))"`

## Troubleshooting

| Symptom | Likely cause and fix |
|---|---|
| `docker compose` cannot connect to the Docker engine | Docker Desktop is not running. Start it and wait for the whale icon to settle. |
| `KeyError: 'SECRET_KEY'` (or another variable) | The variable is missing. Locally: check `.env`. In CI: check the `env:` block in `ci.yml`. |
| `password authentication failed` or `role does not exist` | Credentials differ between the app and the database. Compare `.env` values. If you changed the password after the database was first created, the stored password did not change; recreate it with `docker compose down -v` (this deletes data). |
| Port 5432 or 8000 already in use | Another program (for example a local Postgres) holds the port. Stop it or change the left side of the port mapping in `docker-compose.yml`. |
| Web container starts, but the page does not load | Check `docker compose logs web`. A `WORKER TIMEOUT` after idle time is harmless. |
| Admin pages look unstyled | Expected for now: static files are not served in the container yet. |
| CI fails on `EXE001 Shebang is present but file is not executable` | Run `git update-index --chmod=+x manage.py`, commit and push. |
| Ruff format check fails in CI | Run `ruff format .` locally and commit the result. |
| Database tests fail in CI but pass locally | Check that the `postgres:` service and the job `env:` use matching names and values. |

## Safety rules

- Never commit `.env` or paste real secrets into chat, code or issues.
- `docker compose down -v` deletes the database. Use it deliberately.
- If a secret is ever exposed, treat it as compromised and replace it.
