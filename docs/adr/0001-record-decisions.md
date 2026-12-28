# 0001. Record decisions as short documents

Status: Accepted (2026-12-26)

## Context

This project is built over many months, in short sessions, by one person who is learning as they go. Without notes, the reasons behind choices are forgotten, and the same questions get re-opened.

## Decision

Keep an Architecture Decision Record (ADR) for each significant decision, as a short file in `docs/adr/`, numbered in order. Each record has: Status, Context, Decision, Consequences. A decision that is later reversed is not deleted; its status changes to "Superseded" and it points to the new record.

## Consequences

- Reasons and trade-offs are easy to find later.
- A few minutes of writing per decision.
- Records must be kept short, or they will not be written.
