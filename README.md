# AnuraDub AI

AnuraDub is a local-first video translation and multi-speaker dubbing studio. This repository is at M1: the project, media-library, and persistent job foundations are implemented; a single local workspace scopes projects; AI processing is intentionally out of scope and no model weights are included.

## Runtime status

- React + TypeScript + Vite dashboard and typed REST client.
- FastAPI `/api/v1`, SQLAlchemy models, Alembic migration and SQLite local store.
- Separate persistent worker process with a `demo` connectivity job. It performs no AI inference.
- Media upload stores file bytes as an Artifact in a private filesystem directory; Asset and MediaMetadata rows in SQLite hold the relationship and probe facts. WAV can be inspected with Python's standard library. Other supported containers require `ffprobe` on `PATH`; imports fail clearly when it is unavailable or rejects the file. This phone has no FFprobe installed, so video/audio media import has not been runtime-verified here.
- Local API binds to `127.0.0.1`, checks Host/Origin, and Vite proxies API requests during development. The job monitor polls persistent job state; only the explicit worker connectivity demo is included in M1.

See [M0 architecture](docs/architecture/system-architecture.md), [deployment profiles](docs/deployment/profiles.md), [API contract](docs/api/api-contract.md), [current implementation plan](PLAN.md), and [open tasks](TASKS.md).

## Development setup

Python 3.12 and Node.js 24 LTS are the proposed supported baseline; this device currently has Android/Termux Python 3.14 and Node 26. Backend dependency installation on this Android Python is currently blocked because `pydantic-core` has no compatible Android wheel and its build backend rejects the Android Rust target. Use a supported desktop/Linux glibc host for the backend until that runtime is addressed.

Create a local virtual environment and install only in it:

```sh
cd backend
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python -m alembic -c alembic.ini upgrade head
.venv/bin/python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

In a separate terminal, from `AnuraDub/backend`:

```sh
.venv/bin/python -m app.worker.runner
```

And in another terminal:

```sh
cd frontend
pnpm install --frozen-lockfile
pnpm dev
```

Open the Vite URL shown in the terminal. Copy `.env.example` to `.env.development` only if custom local configuration is needed. Data defaults to the project-local `.data/` directory, which is ignored by Git. Do not expose the service beyond loopback.

## Checks

```sh
cd backend && .venv/bin/python -m pytest
cd frontend && pnpm test && pnpm build
```

M1 tests are not considered passed until commands are run on a compatible host. See [CHANGELOG](CHANGELOG.md) for verified status and limitations.
