# Engineering roadmap

Status: M0 architecture and feasibility documentation complete (documentation only). No application code is implemented.

## M0 — Architecture and feasibility — COMPLETE

Delivered the requested 41-document baseline, repository isolation record, runtime observations, architecture/data/API/pipeline/deployment designs, model/platform/license matrix, threat model, resource plan, test strategy and measurable milestone gates. Validation confirmed every requested file exists and is non-empty, internal relative links resolve, and no extra files were created. No dependency installation, model download, inference or CloudDrive Git operation occurred. Python dependency resolution remains an explicitly open compatibility task because no pinned AnuraDub dependency set exists yet.

## M1 — Isolated application foundation

Create only inside AnuraDub: Python project metadata, locked backend dependencies, React/Vite frontend, configuration separation, local startup entry point, health endpoint, structured logs, and a local workspace bootstrap. Acceptance: clean install in a supported host environment; binds to 127.0.0.1; no global installation; no media or model upload by default; backend and frontend build; schema migration runs on an empty local database; startup/shutdown and safe errors verified.

## M2 — Media ingestion and FFmpeg boundary

Implement bounded upload, MIME/codec probing, safe paths, metadata manifest, original preservation, temporary workspace, and FFmpeg argument-array wrapper. Acceptance: supported sample fixtures import; corrupt/unsupported/oversize inputs fail safely; original hash unchanged; output metadata is reproducible.

## M3 — ASR and transcript editing

Implement provider interface and optional faster-whisper adapter behind an explicit model install gate; persist segments and revisions. Acceptance: real provider inference on pinned fixtures, word/segment timestamp behavior documented, edits survive restart, provider failures create no fake transcript.

## M4 — Speaker diarization

Add a provider adapter, speaker entities, timeline display, merge/split/reassign operations and uncertainty state. Acceptance: fixed annotated fixtures report DER where licensed/available; corrections persist; unknown and overlapping speech remain representable.

## M5 — Translation and glossary

Add contextual segment batching, glossary, language capability checks, versioned revisions and optional Argos provider. Acceptance: selected language pairs have verified package licenses and regression cases; terminology and speaker order remain stable; missing language is explicit.

## M6 — Voice profiles and TTS

Add per-speaker/per-language voice mapping, previews, cache and real provider integration. Acceptance: each shipped voice has provenance and separate license record; regeneration affects dependent artifacts only; no fallback voice is silent.

## M7 — Synchronization and audio mixing

Implement measured duration, bounded time stretch, conflict warnings, dialogue/background mix and preview. Acceptance: no silent segment loss, intelligibility constraints and timing tolerances measured on fixtures, conflicts shown to user.

## M8 — Professional Studio

Build timeline, waveform, transcript/translation editors, speaker/voice controls, undo/redo, autosave, revision restore and job states. Acceptance: keyboard and accessibility checks pass; changes invalidate only dependent stages; all visible controls work.

## M9 — Rendering and export

Implement FFmpeg rendering, SRT/VTT/ASS export, progress, cancellation and output validation. Acceptance: video/audio streams probe successfully, duration/timing checks pass, original remains untouched, cancellation cleans only task-owned temp files.

## M10 — Security, recovery and performance

Threat-model verification, restart recovery, dependency audit, resource scheduling, model unload/cache limits, backups and benchmark harness. Acceptance: defined failure-injection cases pass; benchmark records hardware, versions, languages and dataset; no universal performance claims.

## M11 — Packaging and release readiness

Installation/uninstallation, backup/restore, privacy, attribution, model/dependency manifests, release notes and release checklist. Acceptance: clean supported-platform install, licensing review for every distributed artifact, end-to-end workflow, security checks and documented limitations.

## Gating policy

Milestones are sequential where dependencies require it. A milestone is not complete because code exists: its acceptance cases, documentation and known limitations must be reviewed. Cloud SaaS work is not a Local-release prerequisite. Hybrid is opt-in and requires authorization/security review before any media leaves the device. See [testing acceptance criteria](docs/testing/acceptance-criteria.md) and [deployment profiles](docs/deployment/profiles.md).

## M1 implementation progress — IN PROGRESS (2026-12-03)

Implemented under the isolated AnuraDub root: the FastAPI/SQLAlchemy/Alembic service, versioned project settings, media artifact metadata and local file storage, durable job/events API, standalone worker, and React/Vite dashboard. `docs/adr/ADR-007-m1-settings-and-worker-boundary.md` records how the M1 Settings requirement maps to the versioned `ProjectSetting` entity in the M0 ERD. No M0 documents required changes because the implementation follows their versioned settings, externalized media, and DB-backed job contracts.

The frontend has an executable test/build pipeline. Local media bytes use an Artifact row and a generated filesystem key; Asset and MediaMetadata rows refer to that record as the M0 ERD specifies. Project settings are append-only versions. Backend dependencies could not be installed in the current Android/Termux Python 3.14 environment: the selected `pydantic-core` package has no matching Android wheel and its build process rejected the Android Rust target. Backend tests and Alembic migration therefore remain unverified here; M1 is not marked complete. The supported-host install and backend test run are the next gate.
