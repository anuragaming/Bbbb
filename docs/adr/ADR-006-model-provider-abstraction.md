# ADR-006: Isolate AI providers and model artifacts

- Status: Accepted
- Date: 2026-12-03

## Context

ASR, diarization, translation and TTS libraries change at different rates, support different languages/hardware, and have different source, weight and voice licenses. Business logic must not assume a specific model.

## Decision

Define explicit provider interfaces and a Model Registry. Each provider advertises task, locales, runtime, resource and network capability. Model installation is separate from source package installation and requires explicit size/source/license confirmation and integrity verification. Keep code license, weights license, voice assets and training provenance separate.

## Alternatives

- Import one preferred AI library across domain services: rejected due lock-in and inconsistent failures.
- Auto-download a default model: rejected due disk, privacy and license risks.
- Mark all models commercial because source code is permissive: rejected because artifact rights differ.

## Consequences and migration

Providers are optional adapters; capability checks can report unsupported language/hardware before queueing. Registry entries are pinned by revision/hash and can be retired without schema rewrite. The exact initial language/model combination remains open; UNKNOWN license or compatibility is not approved. Provider contracts require real adapter tests before claiming functionality.
