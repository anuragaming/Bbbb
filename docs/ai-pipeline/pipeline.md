# AI processing pipeline

A Project run is a durable DAG of stage jobs over immutable source assets and editable revisions. Each stage declares required inputs, output artifact types, provider capability and license state. No handler runs inference. Worker claims a job, validates prerequisites, writes checkpoints and commits output only after integrity checks.

~~~mermaid
flowchart LR
  I[Import] --> P[Probe]
  P --> N[Normalize audio]
  N --> V[VAD]
  N --> A[ASR]
  V --> A
  A --> AL[Alignment]
  A --> D[Diarization]
  AL --> T[Editable transcript]
  D --> T
  T --> TR[Context translation]
  TR --> VO[Speaker and locale voice mapping]
  VO --> G[Segment TTS]
  G --> SY[Duration and sync]
  SY --> MX[Mix]
  MX --> R[Render]
  R --> X[Validate and export]
~~~

Stage result state is immutable after success; user edits create revisions. A new run references the selected revisions. Translation receives configurable neighboring dialogue context and glossary entries, while still producing per-segment editable output. Speaker identities and locale-specific voice assignments are explicit inputs to TTS. Unknown language/model/provider combinations fail capability validation before queueing.

Each job stores input revisions and hashes, provider/model versions, normalized parameters, retry policy, checkpoint, event cursor and output artifacts. Stage cache keys are deterministic and scoped to content plus provider/model version and parameters. Cancellation is cooperative at safe boundaries. Worker restart reclaims expired leases and resumes from last valid checkpoint or restarts only that stage. See [stage contract](pipeline-stages.md), [synchronization](synchronization.md), and [cache invalidation](caching-and-invalidation.md).
