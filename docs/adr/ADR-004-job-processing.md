# ADR-004: Persist jobs and checkpoints

- Status: Accepted
- Date: 2026-12-03

## Context

AI inference and rendering are long-running and can be interrupted. HTTP request lifecycle is not a durable job system, and completed stages should survive provider failure or restart.

## Decision

Store job state, stage, attempt, lease, checkpoint, dependencies and ordered events in the database. Local uses a database-backed scheduler with one bounded worker by default. SaaS publishes a transactional outbox to an optional Redis-compatible broker and separate worker pools. Every stage is idempotent and publishes artifacts only after verification.

## Alternatives

- FastAPI BackgroundTasks: rejected for durable long jobs and restart recovery.
- Redis as a required Local service: rejected because it complicates offline setup.
- In-memory queue only: rejected because restart loses work.

## Consequences and migration

SQLite write concurrency is serialized; expensive compute stays outside transactions. Queue choice can change without changing job state schema. Lease, idempotency and outbox logic require integration and crash-recovery tests. Queue retry alone never proves an artifact is complete.
