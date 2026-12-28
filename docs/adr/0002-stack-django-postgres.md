# 0002. Build with Django and PostgreSQL

Status: Accepted (2026-12-26)

## Context

The goal is a small e-commerce site for a friend's coffee business, and the main learning goals are backend development, DevOps and security. Hosted platforms such as Shopify or WooCommerce would deliver a shop faster, with security and updates handled for the owner. They would also teach little about the learning goals. The friend knows this is partly a learning project and has no launch deadline yet.

## Decision

Build a custom application with:

- Django (Python), using server-rendered templates and a ready-made CSS framework. No separate JavaScript front end for version 1.
- PostgreSQL as the database.

Reasons: Django includes an admin area, user authentication, an ORM, and security protections (CSRF, output escaping) out of the box. It builds on existing Python skills. PostgreSQL is the industry-standard open-source database and is available as a managed service on every major cloud.

## Alternatives considered

- **Shopify or WooCommerce:** faster and lower risk for a real launch, but little learning value. If a launch date appears that this project cannot meet, the friend can launch on a hosted platform while this project continues.
- **FastAPI:** a good fit for APIs and later machine-learning work, but it has no built-in admin and requires more assembly for a shop.
- **React front end with an API:** more flexible, but doubles the tooling and the security surface for little benefit at this size.
- **SQLite:** simple, but not representative of production, and weak for concurrent writes.

## Consequences

- The project takes longer than configuring a hosted shop.
- The owner of the project is responsible for security, updates, backups and uptime.
- The shop owner can manage products and orders through the Django admin.
- Skills transfer directly to the planned follow-up project (data and ML work).
