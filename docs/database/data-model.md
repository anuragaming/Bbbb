# Data model

All identifiers are UUIDs; created/updated timestamps use UTC. Tenant/workspace ownership is carried through every project-owned entity so a Local project can move to SaaS without inventing ownership at migration time.

## Entity fields and relationships

| Entity | Essential fields and constraints |
|---|---|
| Workspace | id, display_name, created_at; Local default workspace or SaaS tenant scope |
| User / Membership | user id, external subject, workspace_id, role, created_at; unique user/workspace pair |
| Project | id, workspace_id, name, lifecycle status, revision, timestamps; scoped unique ID and indexes |
| ProjectSetting | project_id, version, source_locale, target_locales, processing/export JSON; immutable version rows |
| Glossary / GlossaryEntry | workspace_id, locale pair, revision; normalized term/translation, case and context options |
| Asset / MediaMetadata | project_id, original_artifact_id, display filename, SHA-256, size, import state; metadata has codecs, stream indices, duration, dimensions, FPS, audio and subtitle facts |
| Artifact / AudioArtifact | project_id, opaque storage key, role, SHA-256, byte size, MIME, status, producer stage, retention; audio subtype adds codec, sample rate, channels and measured duration |
| Speaker | project_id, stable speaker key, editable label, color, uncertainty state, revision |
| Segment | project_id, source start/end ms, speaker_id nullable, overlap/unknown flags, order index, current transcript revision ID |
| TranscriptRevision | segment_id, revision, text, source (ASR/user), provider/model, timestamp granularity and engine-supplied score metadata |
| Translation / TranslationRevision | segment_id, target locale, selected source revision, context/glossary revision, revision number, text, provider/model and edit source |
| VoiceProfile / VoiceAssignment | provider/model, locale/accent capabilities, voice asset ID/hash, three license/provenance status fields, settings; assignment unique by speaker/locale |
| TTSGeneration | translation revision, assignment revision, provider/model, status, measured duration, target start/end, timing status and output audio_artifact_id |
| ModelRegistry / ModelInstallation | task, revision, source, file size/hash manifest, runtime/hardware/locales, source/weights/voice licenses; installation path, integrity and compatibility status |
| Job / JobArtifact / JobEvent | stage, state, attempt, lease, checkpoint, idempotency key, workspace/project; join role INPUT/OUTPUT and artifact ID; append-only sequence event |
| Export | project_id, selected revision set, format/codec/options, validation state and output artifact IDs |
| AuditEvent | workspace_id, actor, action, resource ID, minimal structured details and timestamp; never full transcript |

## Integrity rules

Foreign keys, unique revision numbers, unique idempotency key per workspace, and indexes on workspace/project/state are required. Segment timing is non-negative and end > start; speaker and revision must belong to the same project. TTS audio artifact must be an AUDIO role artifact in the same workspace/project. JobArtifact must reference an artifact in an authorized scope and preserve manifest order. Large files and waveforms are artifacts, never SQL blobs.

Deletion uses explicit lifecycle/retention policy; deleting a database row must not erase unrelated objects. Object deletion uses a tombstone followed by verified cleanup and orphan scan. Cache artifacts are separately retained. Model/license status is not a legal conclusion: use UNKNOWN, REVIEW_REQUIRED, APPROVED_FOR_CONFIGURED_USE and BLOCKED. See [ERD](erd.md), [license audit](../licensing/model-license-audit.md), and [storage abstraction ADR](../adr/ADR-003-storage-abstraction.md).
