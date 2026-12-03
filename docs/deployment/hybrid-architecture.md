# Hybrid architecture

Hybrid combines a hosted React frontend and cloud orchestration API with an optional local processing agent. The control plane tracks project/job metadata and authorization; the data plane keeps original media and local model execution on the user's device unless the user authorizes transfer.

## Trust and communication

The local app initiates an outbound TLS WebSocket connection to the cloud endpoint. Pairing uses a short-lived one-time code. The server exchanges it for a revocable device identity with limited workspace scope. Commands are typed job grants with nonce, expiry, allowed artifact IDs, stage/provider, size limits and signature; they are never arbitrary shell commands or paths. Agent verifies grants, checks local consent and reports sequenced events. Revoking the device closes the channel and invalidates future grants.

Default media flow is local read → local worker → local output. Only metadata required for job orchestration leaves the device. If a remote provider or cloud synchronization is selected, the UI identifies the exact files and destination and obtains explicit authorization; encrypted transfer uses short-lived credentials and content hashes. No user-configured port forwarding is required. Browser JavaScript never calls localhost across origins.

## Failure and recovery

Cloud outage leaves local projects and completed artifacts usable. Agent stores a bounded local queue, expires unstarted grants and resumes only after reauthorization. Retries are idempotent by job and artifact key. Conflicting project edits are not silently merged; until sync conflict policy is specified, cloud copy and local project remain explicit separate versions.

OPEN: device registration UX, cryptographic key storage per OS, cloud region, media sync/conflict policy and deletion semantics. See [auth](../security/authentication-and-authorization.md), [privacy](../security/data-privacy.md), and [profiles](profiles.md).
