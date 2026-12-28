# 0003. Three long-lived branches with forward-only promotion

Status: Accepted (2026-12-26)

## Context

The shop will have a development environment, a UAT environment where the owner can try changes, and production. The team is one developer, but the process is meant to practise habits that scale. The free GitHub plan cannot enforce branch protection rules on private repositories, so some rules are followed by habit.

## Decision

- `dev` is the integration branch. All work happens on `feature/<name>` branches and enters `dev` through a pull request with passing CI checks.
- `test` represents UAT. It receives changes only from `dev`, by pull request.
- `main` represents production. It receives changes only from `test`, by pull request.
- Promotion pull requests use **merge commits**. Squash and rebase merges are avoided for promotion because they rewrite history and make the branches drift apart.
- Nobody commits directly to `test` or `main`. If a bug is found in UAT, fix it on a branch from `dev` and promote it again.
- The same Docker image will later be built once and deployed to each environment, so that what was tested in UAT is exactly what reaches production.

## Consequences

- UAT and production always contain the same commits, which makes "tested in UAT" meaningful.
- Every change passes the CI checks at least three times (feature, `test`, `main`).
- Urgent fixes follow the same path, which is slower but safer. A hotfix procedure can be added later if needed.
- Rules are not technically enforced on the free plan, so they depend on discipline. Enforcement can be added by upgrading the plan or changing repository visibility.
