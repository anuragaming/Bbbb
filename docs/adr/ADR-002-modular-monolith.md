# ADR-002: Start with a modular monolith

- Status: Accepted
- Date: 2026-12-03

## Context

The product has many domain areas but is initially a local browser application with one user and limited concurrency. Microservices would add network, deployment and recovery complexity before any measured need exists.

## Decision

Keep API, domain modules, provider adapters, persistence and job orchestration in one versioned application. Run long-lived compute in a separate worker process using the same domain contracts. Define module boundaries and prohibit domain imports of vendor runtimes.

## Alternatives

- All processing inside FastAPI handlers: rejected because inference blocks requests and complicates cancellation/recovery.
- Microservices per AI stage: rejected until independent scale or deployment need is demonstrated.
- A single unstructured app module: rejected because provider and product rules would become coupled.

## Consequences and migration

Local is easy to install and debug; worker is independently restartable. Cloud can scale worker processes/pools without splitting the API/domain code. If load later justifies service extraction, versioned job/artifact contracts form the seam. Cross-process migrations and observability still need explicit tests.
