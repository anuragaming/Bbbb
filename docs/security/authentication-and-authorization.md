# Authentication and authorization

## Local profile

Local mode is a single-user workspace by default, not a public multi-user server. Bind only to loopback and serve UI/API same-origin. On first launch create a random local session secret; use secure cookie attributes where supported, SameSite protection, CSRF token for writes, strict Host/Origin checks and short idle session expiry. Do not expose a login password or API token in URLs. A separate explicit remote-access mode is out of M0 and must not be enabled by changing the bind address alone.

## Hybrid agent

Pair with a short-lived one-time code displayed by the local app. Exchange for a device identity scoped to one workspace and explicit capabilities. Agent maintains outbound TLS; cloud sends a signed, expiring job grant that lists permitted project/artifact IDs and provider operations. Agent can reject, pause or revoke. No arbitrary remote command, filesystem path or shell argument is accepted.

## Cloud SaaS

Use an OIDC-compatible identity adapter (provider OPEN). Roles: Owner manages workspace and deletion; Editor creates/edits jobs; Viewer reads permitted projects. Authorization checks workspace and resource relationship at every API, WebSocket, object and worker boundary. PostgreSQL row-level security is defense-in-depth, not a replacement for application authorization. Signed object URLs are short-lived and single-purpose. Background workers carry scoped service identity, never user cookies.

Token hashes, session expiry, revocation, audit event and refresh rotation are required. Secret manager choice is deployment-specific and unresolved. See [API errors](../api/error-handling.md), [Hybrid architecture](../deployment/hybrid-architecture.md) and [threat model](threat-model.md).
