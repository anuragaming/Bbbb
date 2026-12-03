# Changelog

## 0.1.0 — M1 foundation (2026-12-03)

- Added FastAPI `/api/v1` project, settings, asset, and job endpoints with safe error responses, request IDs, JSON logs, and `/health` database readiness.
- Added SQLAlchemy projects, versioned project settings, assets, externalized artifacts, media metadata, jobs, and ordered job events with an Alembic initial migration.
- Added bounded media upload, extension/content checks, checksum, local filesystem storage, WAV metadata, optional FFprobe metadata, and controlled asset download/removal.
- Added persistent job lifecycle endpoints, event replay by sequence, cancellation, retry limits, and a separate database-polling worker with an explicitly non-AI demo job.
- Added React/TypeScript/Vite responsive project dashboard, media library, job monitor, API layer, and UI interaction tests.
- Verification status: backend dependency installation and backend tests are blocked in the current Android/Termux Python 3.14 environment because `pydantic-core` cannot build for its Android target. Frontend checks are reported in this file only after execution. No AI models or inference are included.
- M1 verification update: frontend tests and production build were executed; see final report for exact results. Python backend requirements installation failed on this Android/Termux runtime at `pydantic-core`; backend tests and Alembic integration test remain unexecuted and are not marked passing.
- The media import boundary requires FFprobe for container validation and detailed metadata except WAV; FFprobe was not available on the current device.
- Final frontend verification on Node 26.13.1/pnpm 12.22.0: Vitest 3/3 passed; TypeScript + Vite production build passed; Vite development server returned HTTP 200 on loopback. These do not verify the backend/API integration.
- Final backend source syntax compilation (`compileall`) passed. Backend pytest, API integration, migration execution, and backend startup were not run because the backend virtual environment lacks the dependencies after the Android wheel/build failure.

- Final verification refresh on 2026-12-04: expanded frontend interactions cover project create/edit/delete, media upload flow, and readable API errors (3/3 passed); TypeScript production build passed.
