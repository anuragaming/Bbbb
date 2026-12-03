# ADR-005: Share domain contracts across three deployment profiles

- Status: Accepted
- Date: 2026-12-03

## Context

The product prioritizes private offline Local use but plans Hybrid and Cloud SaaS. A cloud-first design would impose accounts/network costs on core use; a local-only design would block an authorized hosted offering.

## Decision

Local is first release and requires no paid infrastructure. Hybrid separates hosted control plane from local media processing through a paired outbound-only agent. SaaS uses tenant-aware API, Postgres, object storage and distributed workers; GPU and Redis-compatible queue are independent optional infrastructure.

## Alternatives

- Require cloud account for Local: rejected against product definition.
- Send all Hybrid media to cloud: rejected because transfer must be explicit.
- Build separate codebases per profile: rejected because it duplicates domain behavior.

## Consequences and migration

Workspace IDs, artifact manifests and provider interfaces are profile-neutral. Auth, storage, queue and secrets are adapters. Sync conflict resolution, cloud provider/region, identity and retention are open decisions and must be solved before Hybrid/SaaS implementation. Local completion does not imply SaaS readiness.
