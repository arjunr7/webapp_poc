# 0004. Configuration and secrets come from environment variables

Status: Accepted (2026-12-26)

## Context

The same code must run on a laptop, in CI, in UAT and in production, with different database credentials, secret keys and debug settings. Secrets written into code or into Docker images are easy to leak and hard to remove, because Git history and published images are permanent.

## Decision

- `settings.py` reads `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS` and the `POSTGRES_*` values from environment variables.
- `SECRET_KEY` and the database name, user and password have no defaults, so a missing value stops the app immediately.
- `DEBUG` defaults to off.
- Locally, values live in a git-ignored `.env` file. `.env.example` documents the variable names with fake values and is committed.
- `.env` is listed in `.dockerignore`, so it is never copied into an image. Docker Compose passes the values to containers at run time.
- CI supplies throwaway values in the workflow file. Real secrets in later environments will come from a secrets store (GitHub environment secrets, then a cloud secrets manager).

## Consequences

- One image can be promoted through all environments unchanged.
- No secrets in the repository or in images.
- Every new setting must be added in several places: `.env.example`, the CI workflow, and the runbook table.
- Environment variables are plain text to anyone who can inspect the running container, so access to servers and to the container runtime must be restricted. Moving secrets to a managed secrets store is planned for the cloud phase.
