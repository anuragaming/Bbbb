# Data privacy and network behavior

Local mode is private by default: original media, transcripts, translations, generated audio, database and model cache stay on configured local storage. The service binds to 127.0.0.1. No telemetry or remote provider is required for core use. Model downloads are network operations and require explicit user initiation with source, size, license and destination shown.

Hybrid and SaaS display a data-flow notice before content leaves the device. The notice identifies exact assets/metadata sent, provider, purpose, region where known, retention behavior and whether generated outputs return to cloud. User consent is per provider/profile and revocable. Do not send media to cloud from a background worker without a visible authorized job.

Provide export, deletion and retention controls. Original media deletion is separate from project metadata deletion; generated cache has a clear policy. Logs contain IDs and stage/status only, not transcripts or filenames by default. Diagnostic bundles are opt-in and redact secrets and local paths. Backups and object-store versions must follow the same retention policy.

Open questions: target jurisdictions, age/consent requirements for hosted accounts, data residency, provider subprocessors, and legal retention periods. Do not invent a privacy compliance claim. See [deployment profiles](../deployment/profiles.md) and [threat model](threat-model.md).
