# System architecture

Status: DESIGN baseline, 2026-12-03. Local-first is the first release; Hybrid and Cloud SaaS are planned profiles. See [deployment architecture](deployment-architecture.md), [components](component-architecture.md), and ADR-002.

## Context and data flow

~~~mermaid
flowchart LR
  U[User browser] -->|same-origin HTTP| F[React Studio]
  F -->|REST /api/v1| A[FastAPI modular monolith]
  F -->|WebSocket progress| A
  A --> DB[(SQLite Local / PostgreSQL SaaS)]
  A --> Q[Persistent job scheduler]
  Q --> W[Worker process]
  W --> P[Provider adapters]
  P --> M[Local model registry]
  W --> S[Filesystem Local / Object Store SaaS]
  W --> FF[FFmpeg / FFprobe boundary]
  W --> E[Validated export]
  E --> S
~~~

The backend is divided into API, domain/application services, provider adapters, persistence, job orchestration and storage adapters. The worker is a separately runnable process but remains part of one deployable modular monolith for Local mode. An API request validates and records work; it does not load a model or perform long-running inference.

## Boundaries and invariants

- Original media is immutable; normalized media and generated artifacts use new IDs and storage keys.
- SQL contains metadata and references, never video/audio blobs.
- Every durable artifact records project, stage, source revision, provider/model version, parameters, checksum and creation state.
- Provider failures are visible and recoverable; there is no synthetic or fallback output.
- Local binds to loopback by default. External providers are disabled until configured and explicitly authorized.
- A project workspace is the isolation scope. Cloud deployments add authenticated tenant membership and enforce scope in every query and object key.

Frontend and REST/WebSocket contracts are documented in [API contract](../api/api-contract.md) and [WebSocket events](../api/websocket-events.md). Persistence and recovery are in [data model](../database/data-model.md), [migrations](../database/database-migrations.md) and [job stages](../ai-pipeline/pipeline-stages.md).

## Technology and trade-offs

React/TypeScript/Vite supports the editing-heavy Studio while keeping client state typed. FastAPI/Pydantic expose a typed local API; SQLAlchemy/Alembic provide portable relational persistence. SQLite reduces Local setup but has single-writer constraints, so workers must serialize state-changing transactions and keep compute outside transactions. PostgreSQL is the SaaS target. Redis is optional, not a Local dependency.

Python 3.12 and Node 24 LTS are proposed baselines pending pinned dependency metadata and compatible wheel checks. Python 3.11 and Node 26 are compatibility lanes. The Android Termux Python ABI is not treated as Linux glibc. Details: [hardware requirements](../performance/resource-requirements.md).
