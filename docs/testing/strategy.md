# Test strategy

Testing is layered and provider boundaries are the only default mock seam. A mock cannot be shown as real AI output. Real provider acceptance uses pinned, licensed fixtures and records exact model/runtime/hash.

- **Unit:** domain state transitions, transcript/translation revisions, timing math, voice mapping, license gates, cache dependency rules, file path validation, state machine and schema constraints.
- **Integration:** FastAPI + SQLite, Alembic migration/backup, storage adapters, FFmpeg/FFprobe wrapper, worker persistence/recovery, provider contract and artifact integrity.
- **E2E:** create/reopen project, import media, ASR, edit transcript, assign speakers, translate, map voices, TTS, synchronize/mix, render, export subtitles, restart and recover.
- **Failure/regression:** corrupt media, missing codec/model, unsupported language, low disk/RAM, provider timeout, cancellation, worker crash, app restart, stale lease, partial object upload, invalid license, duplicate request and output validation failure.
- **Security:** traversal, symlink, origin/CSRF, unauthorized project, cross-tenant access, signed URL expiry, agent pairing/revocation, secret redaction and archive extraction.
- **Accessibility/usability:** keyboard flow, screen reader labels, contrast, clear processing/error/conflict state, responsive timeline.

Fixtures require source/translation rights and provenance. Do not use private user videos. Deterministic tests use synthetic fixtures only for protocol and timing logic; model-quality tests use reviewed public/licensed datasets. See [test cases](test-cases.md), [acceptance](acceptance-criteria.md), and [benchmark plan](../performance/benchmarking-plan.md).
