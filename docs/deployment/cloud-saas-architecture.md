# Cloud SaaS architecture

Cloud SaaS is a planned profile, not the first release. It uses hosted React, FastAPI control/API services, PostgreSQL metadata, object storage for media/artifacts, durable distributed workers, an optional Redis-compatible broker, and independently provisioned GPU workers.

## Isolation and data flow

Every project, asset, revision, job and artifact has workspace/tenant ownership. API middleware derives tenant scope from authenticated identity; repositories require scope explicitly; PostgreSQL row-level security provides a second check. Object keys include opaque tenant/project IDs and never user filenames. Worker identity is least-privilege and receives a bounded manifest, not unrestricted bucket access. Short-lived signed URLs are restricted to one object and operation.

API transaction persists job and outbox event. Dispatcher publishes to queue; worker claims with lease, writes artifacts to temporary object keys, verifies checksum/media streams, then atomically publishes metadata. Idempotency keys and job event sequence prevent duplicate visible outputs. Redis-compatible queue is optional; database-backed outbox remains source of truth.

GPU workloads run in separate, isolated worker pool with scheduler/resource limits and model allowlist; credentials are per service. Do not put arbitrary uploaded media into shared local temp without container/process restrictions. CPU and GPU pools have separate concurrency and quotas.

## Operations required before launch

TLS, secrets management, tenant isolation tests, encryption at rest/in transit, backups and restore drills, deletion propagation, retention limits, quota/rate controls, abuse monitoring, incident response, dependency/model supply-chain review and region/subprocessor disclosures. Provider, cloud vendor, region, costs and retention SLA remain OPEN. See [security](../security/threat-model.md), [migrations](../database/database-migrations.md), and [profiles](profiles.md).
