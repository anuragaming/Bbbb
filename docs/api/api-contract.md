# REST API contract (M0)

Status: proposed contract; no endpoints are implemented. Base prefix is /api/v1. JSON uses UTF-8, ISO-8601 UTC timestamps, UUID IDs and opaque pagination cursors. Local mode binds API and static frontend to the same loopback origin. Cloud mode requires authenticated workspace membership.

## Resource endpoints

| Resource | Methods and path | Contract intent |
|---|---|---|
| Health | GET /health | readiness only; no secrets or model inventory |
| Projects | GET/POST /api/v1/projects; GET/PATCH/DELETE /api/v1/projects/{project_id} | project metadata and lifecycle |
| Project settings | GET/PATCH /api/v1/projects/{project_id}/settings | locales, processing and export preferences |
| Assets | POST /api/v1/projects/{project_id}/assets; GET /api/v1/assets/{asset_id}; GET /api/v1/assets/{asset_id}/content; DELETE /api/v1/assets/{asset_id} | bounded streaming import, metadata and controlled content access |
| Speakers | GET/POST /api/v1/projects/{project_id}/speakers; GET/PATCH/DELETE /api/v1/speakers/{speaker_id}; POST /api/v1/speakers/{speaker_id}/merge; POST /api/v1/projects/{project_id}/speakers/split | labels, correction and merge/split workflow |
| Segments | GET /api/v1/projects/{project_id}/segments; GET/PATCH /api/v1/segments/{segment_id}; GET /api/v1/segments/{segment_id}/revisions | transcript, timing and speaker correction |
| Translations | GET/POST /api/v1/segments/{segment_id}/translations; GET/PATCH /api/v1/translations/{translation_id}; GET /api/v1/translations/{translation_id}/revisions | locale-specific revision history |
| Glossaries | GET/POST /api/v1/workspaces/{workspace_id}/glossaries; GET/PATCH/DELETE /api/v1/glossaries/{glossary_id}; entries nested under glossary | contextual terminology |
| Voices | GET /api/v1/voices; PUT /api/v1/speakers/{speaker_id}/voice-assignments/{locale}; POST /api/v1/voices/{voice_id}/previews | capability-filtered profiles, mapping and real preview jobs |
| Models | GET /api/v1/models; GET /api/v1/models/{model_id}; POST /api/v1/models/{model_id}/compatibility-check; POST /api/v1/models/{model_id}/installations; DELETE /api/v1/installations/{installation_id} | metadata, local compatibility and explicit install intent; never auto-download |
| Jobs | POST /api/v1/projects/{project_id}/jobs; GET /api/v1/jobs/{job_id}; POST /api/v1/jobs/{job_id}/cancel; POST /api/v1/jobs/{job_id}/retry | durable state, cancellation and retry |
| Exports | POST /api/v1/projects/{project_id}/exports; GET /api/v1/exports/{export_id}; GET /api/v1/exports/{export_id}/content | validated render and SRT/VTT/ASS artifacts |
| Hybrid agents | POST /api/v1/agents/pairing-codes; POST /api/v1/agents/pair; GET/DELETE /api/v1/agents/{agent_id} | one-time pairing, status and revocation; agent job stream uses a separate WebSocket |

All endpoints are workspace scoped, bounded and cursor paginated where collection-valued. Writes use an idempotency key where retry could duplicate an operation and an If-Match revision for mutable editor records. Content download is authorized for the specific asset and uses a short-lived signed URL only in remote profiles.

## Request and response schemas

- ProjectCreate: name (required string, 1–120 chars), source_locale (optional BCP-47), target_locales (optional unique array of BCP-47). ProjectResponse adds project_id, workspace_id, created_at, updated_at, revision.
- AssetUpload: multipart file plus optional display_name. AssetResponse returns asset_id, project_id, filename display text, media type, size_bytes, sha256, import_state and MediaMetadata; it never returns the physical storage path.
- SegmentPatch: optional text, start_ms, end_ms, speaker_id; required expected_revision. Require start_ms >= 0 and end_ms > start_ms. Response includes new revision and timing status.
- TranslationCreate: target_locale, source_revision_id, optional context_window_id, optional edited_text. Response includes translation_id, revision, provider/model provenance and status.
- JobCreate: stage, input_revision_ids, typed options, idempotency_key. JobResponse includes status, stage, event_cursor, attempt, created_at, updated_at and safe error summary when terminal.
- ModelInstallRequest: explicit_user_consent=true, expected model revision, destination profile and expected total bytes. Installation is rejected if license/capability state is blocked or hash/size is missing.
- ExportCreate: source_revision_ids, locale, output_format, codec, resolution, FPS and audio mix settings. Unsupported values fail validation before queueing.

~~~json
{
  "name": "Interview translation",
  "source_locale": "en",
  "target_locales": ["vi"]
}
~~~

~~~json
{
  "job_id": "0194f2d8-7b13-7e14-a63e-783502adc1b4",
  "status": "QUEUED",
  "stage": "ASR",
  "event_cursor": 0,
  "created_at": "2026-12-03T12:00:00Z"
}
~~~

These are schema examples, not real project/job records or test results. Job states are PENDING, QUEUED, RUNNING, RETRYING, SUCCEEDED, FAILED, CANCEL_REQUESTED and CANCELLED. See [errors](error-handling.md), [events](websocket-events.md), and [data model](../database/data-model.md).
