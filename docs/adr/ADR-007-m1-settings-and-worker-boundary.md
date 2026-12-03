# ADR-007: Map M1 settings to versioned project settings

- Status: Accepted for M1
- Date: 2026-12-03

## Context

The M0 ERD and data model define `ProjectSetting` as versioned immutable rows. The M1 brief asks for a Settings entity but does not require workspace-level preferences. Treating Settings as a mutable singleton would conflict with M0 and lose prior project configuration.

## Decision

M1 seeds one Local Workspace record, which gives projects the workspace ownership field required by the M0 API and ERD without adding user or membership/authentication flows. M1 implements `ProjectSetting(project_id, version)` with a composite key. Project creation inserts version 1. PATCH creates a new version; GET returns the latest version. M1 does not add an unmodeled global Settings table. Media follows the M0 `Asset → Artifact` and `Asset → MediaMetadata` relationships; file bytes stay in filesystem storage. Job records and events follow the M0 entities, while the Local worker is a separate process polling the persistent SQLite job table. On worker startup, active jobs from the single-worker Local deployment are recovered according to the attempt limit.

## Alternatives considered

- One mutable settings row per project: rejected because it contradicts the M0 immutable revision model.
- A global arbitrary key/value Settings table: rejected because the M0 ERD/API has no global settings entity or scope contract.
- In-memory or API-process job tasks: rejected by ADR-004 and the M1 persistent worker requirement.

## Consequences

Settings reads return the highest persisted version; patches preserve omitted values and append a new row. Historical settings remain available in the database, although M1 does not expose a history endpoint. Worker recovery assumes one Local worker; distributed claims/leases and SaaS concurrency remain later work. No M0 documentation change was needed because implementation now conforms to the existing M0 model.
