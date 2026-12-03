# M0 test case catalogue

These are planned cases, not executed product tests.

| ID | Scenario | Expected result |
|---|---|---|
| MEDIA-01 | Valid MP4/MOV/MKV/WebM with audio | probe metadata, immutable original and generated manifest |
| MEDIA-02 | Corrupt, empty, unsupported codec or audio missing | typed error, no partial project state or fabricated transcript |
| MEDIA-03 | Oversize upload, unsafe filename, traversal and symlink | rejected before path escape; bounded resource use |
| ASR-01 | Explicit language and auto-detect on licensed fixture | transcript revision includes model provenance and timestamp basis |
| ASR-02 | Provider unavailable/model absent | job fails clearly and can retry after install |
| DIAR-01 | One speaker, multiple speakers, overlap, unknown speaker | stable speaker turns and editable uncertainty |
| TRANSLATE-01 | Context, glossary, proper names and missing locale | consistent revision or explicit unsupported language |
| TTS-01 | One voice per speaker/locale; provider failure | correct mapping; no silent voice substitution |
| SYNC-01 | Generated speech shorter/longer than slot and adjacent overlap | measured duration, bounded correction, conflict surfaced |
| JOB-01 | Duplicate job request, cancel, worker crash, restart | idempotent state and valid checkpoint recovery |
| EXPORT-01 | MP4 plus SRT/VTT/ASS | streams parse, duration and subtitle timing valid |
| CLOUD-01 | Cross-workspace ID and expired signed URL | access denied without resource existence leak |
| HYBRID-01 | Pair, authorize task, revoke agent, cloud outage | only granted work executes; local completed project remains available |
| LICENSE-01 | Unknown voice/model license | model cannot be labeled commercially approved or bundled |

For every case record fixture ID/hash, platform, Python/runtime, provider/model revision, locale, expected outputs and result. Detailed metric acceptance is in [acceptance criteria](acceptance-criteria.md). No media fixtures or inference were run in M0.
