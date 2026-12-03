# API errors and safe failures

REST errors use application/problem+json with fields type, title, status, detail, instance, code, request_id and optional field_errors. The code is stable for programmatic handling; detail is safe for users. Never include stack traces, local paths, API keys, model access tokens or unfiltered FFmpeg output.

## Error families

- 400 INVALID_REQUEST: malformed shape or unsupported option.
- 401 AUTHENTICATION_REQUIRED; 403 FORBIDDEN; 404 NOT_FOUND_OR_NOT_VISIBLE.
- 409 REVISION_CONFLICT, JOB_STATE_CONFLICT, ASSET_CONFLICT.
- 413 UPLOAD_TOO_LARGE; 415 UNSUPPORTED_MEDIA; 422 VALIDATION_FAILED.
- 429 RATE_LIMITED; 507 INSUFFICIENT_STORAGE.
- 503 PROVIDER_UNAVAILABLE, MODEL_NOT_INSTALLED, RESOURCE_UNAVAILABLE.
- 500 INTERNAL_ERROR with request_id only.

Provider failures are recorded against the job with stage, retryability, sanitized category and operator diagnostics in restricted logs. A failed provider must leave earlier completed revisions/artifacts usable and must not create placeholder transcript, translation or audio. Retry is allowed only when inputs and provider configuration are still valid. Cancellation is distinct from failure.

WebSocket error frames use the same code and safe message, then close with an appropriate normal/protocol status. File errors must not reveal whether another workspace owns an asset. UI presents a recovery action only when one is valid. See [events](websocket-events.md), [threat model](../security/threat-model.md) and [pipeline recovery](../ai-pipeline/pipeline-stages.md).
