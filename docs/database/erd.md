# Database ERD

This ERD is the logical M0 baseline. UUIDs are primary keys; timestamps are UTC. Files remain outside SQL. The first Local database is SQLite; the SaaS database is PostgreSQL.

~~~mermaid
erDiagram
  WORKSPACE ||--o{ PROJECT : owns
  WORKSPACE ||--o{ MEMBERSHIP : grants
  USER ||--o{ MEMBERSHIP : joins
  PROJECT ||--o{ ASSET : contains
  ASSET ||--|| MEDIA_METADATA : describes
  ASSET ||--|| ARTIFACT : references_original
  PROJECT ||--o{ ARTIFACT : stores
  ARTIFACT ||--o| AUDIO_ARTIFACT : specializes
  PROJECT ||--o{ SPEAKER : defines
  PROJECT ||--o{ SEGMENT : orders
  SEGMENT ||--o{ TRANSCRIPT_REVISION : revises
  SEGMENT ||--o{ TRANSLATION : translates
  TRANSLATION ||--o{ TRANSLATION_REVISION : revises
  SPEAKER ||--o{ VOICE_ASSIGNMENT : speaks_with
  VOICE_PROFILE ||--o{ VOICE_ASSIGNMENT : assigned
  SEGMENT ||--o{ TTS_GENERATION : synthesizes
  TTS_GENERATION ||--|| AUDIO_ARTIFACT : produces
  PROJECT ||--o{ JOB : schedules
  JOB ||--o{ JOB_EVENT : emits
  JOB ||--o{ JOB_ARTIFACT : tracks
  ARTIFACT ||--o{ JOB_ARTIFACT : referenced_by
  PROJECT ||--o{ EXPORT : renders
  MODEL_REGISTRY ||--o{ MODEL_INSTALLATION : installs
  WORKSPACE ||--o{ GLOSSARY : owns
  PROJECT ||--o{ PROJECT_SETTING : configures
  WORKSPACE ||--o{ AUDIT_EVENT : records
~~~

Artifact is the generic physical-file record; AudioArtifact adds sample rate, channel count, codec and measured duration. JobArtifact is a join record with INPUT/OUTPUT role, manifest position and dependency key. One artifact may be shared by later jobs only when access scope and cache policy allow it. Asset references its immutable original artifact; normalized audio and exports are separately typed artifacts.

Relationships and nullable rules are defined in [data model](data-model.md); migration compatibility is in [database migrations](database-migrations.md). Any change to ownership scope or artifact lineage requires an ADR and migration review.
