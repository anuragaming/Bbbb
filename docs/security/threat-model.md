# Security threat model

Scope: Local browser app first, with Hybrid agent and Cloud SaaS as planned profiles. Assets are untrusted input. Primary assets are video/audio, project data, local model files, credentials, and remote-provider requests.

## Threats and controls

| Threat | Impact | M0 control/design |
|---|---|---|
| Malicious media exploits FFmpeg/codec parser | code execution or corrupted output | keep FFmpeg invocation behind an adapter; pin and audit builds; run worker with least privilege; resource/time limits; no shell string interpolation |
| Path traversal, symlink or archive attack | arbitrary file read/write | opaque generated storage IDs; canonicalize paths; refuse traversal/symlink escapes; safe archive extraction; temp dirs with restrictive permissions |
| Browser CSRF, hostile origin or DNS rebinding | local API command or data access | bind 127.0.0.1; strict Host/Origin validation; same-origin UI; CSRF protection; no permissive CORS; local session secret and anti-replay |
| Model supply-chain tampering | malicious weights or incompatible code | explicit source/revision, size/hash display, checksum verification, isolated extraction, license/capability gate; no silent downloads |
| Leaked cloud/provider secret | unauthorized spend/data access | OS secret storage or encrypted secrets; scoped credentials; redact logs; rotation and revoke; never send secrets to frontend |
| Cross-tenant object/API access | media disclosure | workspace checks on every operation, PostgreSQL row-level defense-in-depth, opaque storage key and short-lived signed URL |
| Hybrid agent takeover | local file access or job execution | outbound-only TLS, one-time pairing, scoped expiring device identity, signed job grant, revocation, allowlisted job operations; never arbitrary shell commands |
| Resource exhaustion | disk/RAM/CPU denial | upload and duration limits, bounded concurrency, timeouts, disk reservations, queue quotas and cancellation |

Threats are reviewed at each milestone. Logging excludes media content, auth tokens, prompts containing private dialogue and local paths; audit events store minimal metadata. Security tests include corrupt media, malicious filename, cancellation, cross-workspace access and agent revocation. See [data privacy](data-privacy.md), [auth model](authentication-and-authorization.md), and [security tests](../testing/test-cases.md).
