# Database migrations and integrity

Alembic owns schema evolution. No application startup path runs destructive schema creation or implicit downgrade. Local startup checks schema version and offers a clear migration action; Cloud deploys apply forward migrations before API/worker rollout.

## Compatibility policy

1. Every schema change has an Alembic revision, reviewed upgrade path and tested downgrade only where data loss is impossible.
2. Expand/contract for SaaS: add nullable columns/tables, deploy compatible code, backfill in resumable batches, then constrain/remove only in a later release.
3. SQLite migrations that require table rebuilds use an explicit migration script with foreign-key and index checks; test against a copied fixture.
4. Preserve UUID identity and stable artifact IDs across SQLite→PostgreSQL export/import. Normalize timestamps to UTC and avoid dialect-specific JSON/query behavior in domain services.
5. Maintain schema version in backups and include a project manifest version for externalized assets.

## Backup, restore and recovery

A Local backup is a consistent database snapshot plus the project asset manifest and referenced files. Generate a checksum inventory; write to a temporary destination and atomically publish only after verification. Restore into a new directory first, validate foreign keys and asset hashes, then let the user select it. Cloud backups include database point-in-time recovery configuration and object version/retention policy; these are provider-specific and remain an OPEN deployment choice.

Migrations are not substitutes for backups. Job and artifact schema changes must preserve recoverable checkpoints or explicitly mark incompatible jobs for safe restart. See [data model](data-model.md), [recovery tests](../testing/test-cases.md) and [ADR-004](../adr/ADR-004-job-processing.md).
