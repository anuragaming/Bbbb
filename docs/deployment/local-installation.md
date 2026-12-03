# Local installation architecture (planned)

This is an installation design, not a runnable installer. No package, model or system tool was installed in M0.

## Supported-host proposal

Validate desktop Linux glibc ARM64/x86-64, Windows x86-64 and macOS ARM64 before declaring support. Android/Termux is not approved for full AI processing. Python 3.12 is a proposed backend baseline; Node 24 LTS is a proposed build baseline. Run app dependencies in a project virtual environment and frontend dependencies via a project-local package manager/lockfile. Do not install globally.

Local package contents: compiled frontend, FastAPI app, worker entry point, migrations, FFmpeg capability check and model registry metadata. FFmpeg must be a supported distribution/build whose license and codecs are documented. At first launch, choose data, cache and temporary directories separately; create restrictive permissions; bind only to 127.0.0.1; display the local URL.

## First-run flow

1. Check supported OS/ABI, Python runtime, writable space and FFmpeg/FFprobe.
2. Initialize an empty SQLite database through migrations; create default workspace.
3. Show no models installed; list compatible models with size/source/license.
4. User selects and confirms a model download; verify hashes and test basic inference.
5. Run a small user-selected sample; do not process user media automatically.
6. Offer backup location and retention controls.

If a runtime is unsupported, fail with remediation rather than installing packages or downloading alternate models. Once selected models are locally installed, ASR/translation/TTS and rendering operate offline only when those providers do not require network services. See [compatibility matrix](../models/compatibility-matrix.md).
