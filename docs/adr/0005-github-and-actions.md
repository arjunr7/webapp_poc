# 0005. Use GitHub and GitHub Actions for source control and CI

Status: Accepted (2026-12-26)

## Context

The project needs a Git host with an automated pipeline for tests and code checks, at no cost. Bitbucket was the main alternative considered.

## Decision

Use GitHub with GitHub Actions. At the time of writing, the free plan includes far more CI minutes for private repositories than Bitbucket's free plan (about 2,000 against 50 per month). Actions also has a large library of ready-made steps, and most tutorials for Docker, Terraform and cloud deployment use it. A public GitHub profile also serves as a portfolio.

## Consequences

- CI runs on every pull request and every push to `dev`, `test` and `main`.
- Private-repository branch protection is not available on the free plan (see ADR 0003).
- Moving to another host later is feasible: Git is portable, and only the workflow file would need rewriting.
- Third-party actions are a supply-chain risk. They are pinned by version tag for now, and should be pinned to commit hashes during the security hardening phase.
