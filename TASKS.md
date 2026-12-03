# M0 task register

Status: M0 documentation complete; M1 has not started. VERIFIED means directly inspected or supported by cited primary documentation. DESIGN means an adopted architecture choice. OPEN means evidence or a product decision is still required.

## M0 completion record — 2026-12-03

- Created all 41 requested files under /data/user/0/ai.antigem/files/home/AnuraDub; each is non-empty. Total documentation size at validation was about 90 KB.
- Relative-link validation passed after correcting a hardware-document link. The project contains no unrequested files, nested Git repository, application features, downloaded models or installed dependencies.
- Cross-document review aligned the ERD and data model, REST/WebSocket contracts, job states, stage artifact lineage, Local/Hybrid/SaaS storage and worker boundaries, model/license states, and milestone gates.
- No application tests or inference were run; M0 defines future cases and reports no fabricated results.

## Verified environment and isolation

- VERIFIED — workspace and Git root are /data/user/0/ai.antigem/files/home/projects; its README identifies the existing project as CloudDrive. AnuraDub is a sibling at /data/user/0/ai.antigem/files/home/AnuraDub.
- VERIFIED — CloudDrive before and after M0: branch master, no commits, 44 staged files / 2,249 additions, no unstaged changes or untracked files. Staged and unstaged diff hashes matched the initial snapshot.
- VERIFIED — Android 16, ARM64, SoC property MT6789, 8 CPU cores; 7.5 GiB total memory, 2.3 GiB available during inspection, 146 GiB free storage. Python 3.14.10 Android ABI, Node 26.13.1, npm 12.2.3, pnpm 12.22.0. FFmpeg, FFprobe, proot-distro and proot were not found.
- VERIFIED — current upstream metadata supports Python 3.12 for the reviewed core constraints (FastAPI current Python floor 3.9, faster-whisper >=3.9, pyannote.audio >=3.11, SQLAlchemy 2.1 >=3.11). Vite's Node floor is 20.19/22.12; Node 24 and 26 are LTS as of the audit date. This is static compatibility evidence, not a resolved dependency set or install test.
- BLOCKED — native Termux compatibility for compiled Linux AI dependencies is unverified; do not claim the phone can run the full stack.

## Open questions carried into M1+

- OPEN — first-release source and target languages and quality bar for ASR/TTS.
- OPEN — supported desktop OS matrix for Local (Linux, Windows, macOS); Android UI use is distinct from inference support.
- OPEN — exact pinned dependency versions and resolver/wheel-tag validation for Python 3.11/3.12, Linux ARM64 glibc, x86-64 and selected desktop OS.
- OPEN — exact TTS voice files, per-file rights, dataset provenance, redistribution rights and commercial eligibility.
- OPEN — individual Argos language-package licenses, versions, hashes and data lineage.
- OPEN — cloud vendor, region, retention, encryption/KMS and cost limits; M0 specifies portable interfaces only.
- OPEN — Local↔cloud project synchronization/conflict policy and whether media may be uploaded.
- OPEN — Cloud identity provider, billing, tenant limits, retention/deletion SLA and abuse policy.
- OPEN — minimum hardware for each model/profile; no benchmark was run and no universal RAM/VRAM minimum is asserted.
- OPEN — full legal review of source, weights, voices, datasets, outputs and distribution terms.

## Next tasks

1. Review M0 architecture and settle first language pair and supported desktop OS.
2. Pin core dependency ranges; audit Python 3.11/3.12 metadata and compatible wheel tags without global installation.
3. Define initial real ASR, translation and TTS combinations only after language and license checks.
4. Start M1 in this project root only; create an isolated virtual environment and separate frontend lockfile.
5. Add no model files to source control; model installation must be explicit and integrity checked.
6. Establish reproducible media fixtures and rights/provenance records before M2/M3.

No task authorizes edits to CloudDrive, global installs, model downloads or inference.

## M1 implementation status — IN PROGRESS (2026-12-03)

- DONE IN SOURCE — versioned FastAPI `/api/v1` project/settings/assets/job APIs; SQLAlchemy Project/ProjectSetting/Asset/Artifact/MediaMetadata/Job/JobEvent entities; initial Alembic migration; JSON structured logs; centralized problem responses; DB health route; local storage media import; separate worker; responsive dashboard; API client; frontend tests.
- VERIFIED — Node 26.13.1/pnpm 12.22 local frontend dependency resolution completed in `frontend/`; build and UI test results recorded in final M1 report and CHANGELOG.
- BLOCKED — Python backend packages cannot be installed into the project venv on Android/Termux Python 3.14 because `pydantic-core` must build from source and its build backend rejects `aarch64-unknown-linux-android`. Backend tests and migration test have not run.
- OPEN — run backend dependency installation, Alembic upgrade, API/job/media tests on a supported Python 3.12 Linux glibc or desktop host; validate FFprobe media probing on that host.
- OPEN — the Local worker is designed for one process; distributed multi-worker leases/outbox semantics remain outside M1 and need later implementation before Hybrid/SaaS.
- OPEN — no product AI stages or model downloads are included in M1.
