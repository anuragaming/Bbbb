# Caching and invalidation

A cache key identifies exact deterministic inputs: stage name/schema version, parent artifact hashes, selected revision IDs, provider ID/version, model ID/version/hash, normalized options, locale, glossary revision and relevant runtime parameters. Store the key with output manifest. A cache hit is allowed only after artifact checksum and compatibility/license state are revalidated.

## Invalidation rules

- Editing transcript text invalidates translation, TTS, synchronization, mix and render outputs derived from that revision; it does not invalidate media probe or original ASR result.
- Editing one translation invalidates TTS and later outputs for that segment/locale only, plus any mix/render that consumes it.
- Changing speaker/voice assignment invalidates affected speaker segments' TTS and dependent timing/mix/export only.
- Changing a model or provider version invalidates outputs from that provider stage and descendants, not unrelated locale/project artifacts.
- Changing source media invalidates all descendants of that asset.
- Glossary changes invalidate translations that used the changed glossary revision, then their descendants.
- Export codec/bitrate changes invalidate render/export artifacts, not AI outputs.

Cache is scoped to a workspace and configured retention policy. A shared cache across tenants is prohibited unless content confidentiality, access control and side-channel implications are reviewed. Model files are not evicted while a job holds a lease. Cache clear removes only eligible generated artifacts; originals require a separate user action. See [data model](../database/data-model.md) and [storage adapter](../adr/ADR-003-storage-abstraction.md).
