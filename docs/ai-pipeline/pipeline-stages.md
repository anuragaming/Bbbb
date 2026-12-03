# Pipeline stages and job lifecycle

## Stage contract

Each worker stage accepts an immutable input manifest and typed options; returns artifact references, structured metrics and provider metadata; and has a bounded temporary directory. It validates checksums before commit. A stage cannot mutate original assets or delete outputs from prior successful stages.

| Stage | Inputs | Outputs | Failure boundary |
|---|---|---|---|
| Import/probe | user file | original asset, stream metadata | reject malformed/oversize; original retained only if import succeeds |
| Normalize/VAD | source audio | normalized audio, speech regions | no speech is an explicit outcome |
| ASR/alignment | regions/audio, ASR model | transcript and timestamps | provider error creates no transcript |
| Diarization | audio and model | speaker turns and confidence metadata | unknown speaker remains valid |
| Translation | transcript revision, context, glossary | locale revisions | each locale can fail independently |
| Voice/TTS | translation revision and voice assignment | per-segment audio generation | no silent voice substitution |
| Synchronize/mix | generated audio, timing, source mix | aligned dialogue and mix | conflict warning; do not drop speech |
| Render/validate | project/export profile | video and subtitle artifacts | publish only after probe and stream validation |

## Provider interface contracts

Each adapter exposes capabilities() returning provider ID/version, tasks, BCP-47 locales, supported input formats, device backends, network requirement, resource estimates and license record IDs. A common invocation accepts a typed input manifest, normalized options, cancellation token and progress callback; it returns typed outputs/metrics or a structured ProviderError with code, retryability and sanitized detail. Adapters may not write outside their assigned temp directory.

- ASRProvider: transcribe(audio artifact, locale_hint, timestamp_granularity) → transcript segments and only engine-provided scores.
- VADProvider: detect_speech(audio artifact) → speech regions and documented confidence semantics.
- AlignmentProvider: align(audio artifact, transcript revision) → word/segment timing with alignment provenance.
- DiarizationProvider: diarize(audio artifact, optional speaker_count) → turns, overlap and speaker confidence.
- TranslationProvider: translate(segment batch, source/target locale, context, glossary revision) → per-segment text and provider metadata.
- TTSProvider: synthesize(text revision, voice profile, locale, speech settings) → audio artifact and measured duration.
- AudioSeparationProvider: separate(audio artifact, requested stems) → stems and model provenance.

Provider health/capability checks run before queueing; provider calls remain in workers. Capabilities can be absent or experimental. Errors never become fake content.

## States and recovery

Statuses are PENDING, QUEUED, RUNNING, RETRYING, SUCCEEDED, FAILED, CANCEL_REQUESTED and CANCELLED. Legal transitions are checked transactionally. A worker lease has heartbeat and expiry; two workers must not commit the same attempt. Retryable errors use capped exponential backoff and a finite attempt limit. User cancellation is acknowledged at a stage checkpoint; force-kill recovery marks incomplete temp output for cleanup.

On startup, scheduler scans queued jobs and expired leases, verifies checkpoint hashes, then resumes or resets only the invalid stage. Job events are append-only. A worker must clean only its own temp paths and preserve completed artifacts. See [WebSocket replay](../api/websocket-events.md), [migrations](../database/database-migrations.md), and [tests](../testing/test-cases.md).
