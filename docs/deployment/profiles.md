# Deployment profiles

Local is the release priority. All profiles use the same domain contracts and provider/storage adapters; deployment-specific components are replaceable. See [deployment architecture](../architecture/deployment-architecture.md), [Local setup](local-installation.md), [Hybrid](hybrid-architecture.md), and [Cloud SaaS](cloud-saas-architecture.md).

| Concern | Local | Hybrid | Cloud SaaS |
|---|---|---|---|
| Frontend | bundled React/Vite, same origin | hosted React | hosted React |
| API/control | FastAPI on 127.0.0.1 | hosted orchestration FastAPI | hosted FastAPI |
| Compute | local worker | optional local agent/worker | distributed CPU/GPU workers |
| Metadata DB | SQLite | cloud control metadata; local project store | PostgreSQL |
| Media/artifacts | local filesystem | local by default; authorized sync to object storage | tenant-scoped object storage |
| Queue | DB-backed persistent scheduler | cloud durable queue plus local agent lease | database-backed first; optional Redis-compatible queue |
| AI | local provider/model | local or explicitly selected remote provider | isolated provider workers; independent GPU pool |
| Internet | not required after assets installed | required for hosted control/authorized provider | required |

Local has no paid infrastructure prerequisite. Hybrid/cloud network usage and retention are visible. Source media transfer is never implied by choosing Hybrid. SaaS scale-out, Redis and GPU are not Local dependencies.

## Profile selection and promotion

M1-M9 prioritize Local. Hybrid must prove paired-agent revocation and consent; Cloud requires tenant-isolation, quotas, incident response and backup tests before public beta. Promote only artifacts with verified model/license metadata. Local project export is the migration path; automatic sync semantics are an OPEN question. See [auth](../security/authentication-and-authorization.md) and [data privacy](../security/data-privacy.md).
