# Component architecture

The product is a modular monolith with process isolation for compute, not a collection of independently deployed microservices. Modules communicate through domain/application interfaces and versioned event records, never by importing vendor SDK behavior into business rules.

## Components

- **Studio frontend:** project navigation, video preview, transcript/translation editor, speakers, voice assignments, timeline, jobs and exports. It consumes the typed API client and keeps only transient view state locally.
- **API/application layer:** validates requests, authorizes workspace access, starts or cancels jobs, returns metadata and emits progress. It must not block on model inference or FFmpeg rendering.
- **Domain modules:** projects/assets, transcript revisions, speakers, translations/glossaries, voices, exports, model registry and jobs. Domain services own state transitions and artifact dependencies.
- **Worker runtime:** claims durable work, resolves provider and model capability, writes checkpoints, heartbeats, handles cancellation, verifies outputs and commits a terminal state.
- **Provider registry:** ASRProvider, VADProvider, AlignmentProvider, DiarizationProvider, TranslationProvider, TTSProvider and AudioSeparationProvider. Each reports capabilities, model/version/license metadata and structured failures.
- **Media/storage adapters:** FFprobe/FFmpeg wrappers and LocalFilesystem/ObjectStorage providers. User-controlled paths are never passed through as storage keys or shell fragments.
- **Infrastructure adapters:** SQLAlchemy repositories, Alembic migrations, local database queue, optional cloud queue, structured logs and secret/config providers.

## Dependency direction

Frontend → API contract; API → application services; application/domain → interfaces; adapters implement interfaces. Domain code must not import FastAPI, PyTorch, CTranslate2, FFmpeg CLI helpers, cloud SDKs or vendor translation SDKs. Workers are the composition root for provider/model loading.

Adapters are versioned and contract-tested at their boundary. Optional dependencies are installed in isolated provider extras or worker images; Local startup must explain missing optional providers rather than silently substituting output. See [system architecture](system-architecture.md), [API contract](../api/api-contract.md) and [ADR-006](../adr/ADR-006-model-provider-abstraction.md).
