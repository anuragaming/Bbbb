# Acceptance criteria

## M0 documentation acceptance

- Every requested M0 file exists, is non-empty and has technical content.
- All relative links resolve; diagrams and API examples parse as readable Markdown.
- ERD relationships match the data model; endpoint resources and statuses match entities/jobs.
- Local, Hybrid and SaaS share interfaces but have profile-specific storage, worker, auth and network policy.
- License records separate code, weights and voices, include source/date, and leave unknown rights UNKNOWN.
- Compatibility claims distinguish Android Termux from glibc Linux ARM64 and identify untested backends.
- Roadmap milestones have scope, dependencies and measurable acceptance; open questions are in TASKS.
- CloudDrive branch, index, staged diff and unstaged diff remain unchanged.

## Product release acceptance outline

A release gate requires a clean supported-host install; local project create/reopen; bounded media import; actual ASR and editable timestamps; manual speaker correction; selected locale translation and edits; per-speaker voice mapping; real TTS and per-segment regeneration; timing conflict inspection; audio mixing; valid video and subtitle export; original preservation; interrupted-job recovery; security checks; documented model/dependency/voice licenses; and end-to-end fixture pass.

Quality acceptance is locale/model specific. Report WER/CER, timestamp error, DER where ground truth exists, translation human review, TTS validity/naturalness review, synchronization violations, memory, storage and processing time. Do not invent a threshold before baselining; set numerical targets after fixture selection and product review. See [test cases](test-cases.md) and [performance plan](../performance/benchmarking-plan.md).
