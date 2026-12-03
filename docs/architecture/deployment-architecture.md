# Deployment architecture

Status: DESIGN baseline. Three profiles share domain logic and provider/storage interfaces; Local is the first release. Detailed operating procedures are in [profiles](../deployment/profiles.md).

~~~mermaid
flowchart TB
  subgraph Local
    LB[Browser + React] --> LA[Loopback FastAPI]
    LA --> LDB[(SQLite)]
    LA --> LQ[DB-backed jobs]
    LQ --> LW[Local worker]
    LW --> LF[Local filesystem + FFmpeg + local models]
  end
  subgraph Hybrid
    HB[Hosted React] --> HC[Cloud control API]
    HC --> HQ[Cloud job metadata]
    HA[Paired local agent] -->|outbound TLS channel| HC
    HA --> HW[Local worker + local media/models]
    HW -->|authorized artifact sync only| HS[Cloud object storage]
  end
  subgraph SaaS
    SB[Hosted React] --> SA[FastAPI API]
    SA --> PG[(PostgreSQL)]
    SA --> RQ[Durable queue]
    RQ --> CPU[CPU workers]
    RQ --> GPU[Isolated GPU workers]
    CPU --> OS[Object storage]
    GPU --> OS
  end
~~~

Local co-locates browser assets, API, SQLite and worker but preserves process boundaries. It needs no account or paid service for core use; model acquisition may require internet during explicit installation. The user can return to offline processing once required artifacts are installed.

Hybrid is a control-plane/data-plane split: cloud stores project/job control metadata; the optional local agent processes media and models on the user's device. Pairing establishes an outbound TLS channel, device-scoped short-lived credentials, revocation and job authorization. The agent does not accept unsolicited inbound connections. Upload/sync of source media or results is separately consented and logged. Hosted frontend access to loopback is avoided.

SaaS stores tenant-owned project metadata and media in managed services. API and worker identities receive least-privilege access. GPU workloads run in separate worker pools with quotas and network controls. Redis-compatible queues are optional when database polling/locking no longer meets measured concurrency needs.

Migration path: Local project IDs and manifests remain provider-neutral; a project export/import package carries metadata plus referenced artifacts. A later sync protocol needs explicit conflict, retention, encryption and deletion decisions; it is not implied by M0. See [ADR-005](../adr/ADR-005-deployment-profiles.md).
