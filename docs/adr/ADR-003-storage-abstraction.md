# ADR-003: Abstract media storage

- Status: Accepted
- Date: 2026-12-03

## Context

Local media must remain user-controlled and files cannot be stored as database blobs. Hybrid and SaaS require remote artifact storage without making domain code depend on a specific vendor.

## Decision

Define an ObjectStorage interface for put, open/read, copy, delete, stat and signed transfer operations. Local uses a private filesystem root with opaque generated IDs and atomic temp-to-final publish. SaaS uses tenant-scoped object storage. Database rows store artifact IDs, hashes and metadata, not path authority. A project manifest maps stable IDs to physical objects.

## Alternatives

- Store media in SQLite/PostgreSQL: rejected due size, backup and streaming costs.
- Let domain services construct absolute paths: rejected due path traversal and migration coupling.
- Use cloud object storage in Local: rejected as unnecessary and paid by default.

## Consequences and migration

Adapters must preserve checksum/atomicity semantics; remote stores may have eventual consistency, so status and publish steps are explicit. Export/import uses manifest plus asset files. Cache and original-media deletion are separate policies. A future sync layer must define conflict and retention semantics.
