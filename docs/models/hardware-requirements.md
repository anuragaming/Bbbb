# Hardware requirements and compatibility facts

Inspection date: 2026-12-03.

## Observed development device

Android 16, ARM64, MediaTek MT6789 reported through Android system properties; eight CPU cores with exposed max frequencies up to 2.2 GHz. MemTotal was about 7.5 GiB, MemAvailable about 2.3 GiB at inspection time; storage reported 146 GiB free. Device GPU model and AI accelerator access were not confirmed. FFmpeg/FFprobe and proot-distro were not available. These are point-in-time observations, not minimum requirements or benchmarks.

Python 3.14.10 reports platform android-24-arm64_v8a. Existing local venv contains Python 3.14 and pip only. Node 26.13.1, npm 12.2.3 and pnpm 12.22.0 were observed. No AnuraDub dependencies were installed for this audit.

## Supported-host target proposal

- Linux x86-64 and Linux ARM64 using supported glibc distributions are primary server targets to validate. ARM64 PyPI CTranslate2 wheels are CPU-only.
- Windows x86-64 is a Local target only after FFmpeg/model/provider integration tests.
- macOS ARM64 may use provider-specific Apple backends; CTranslate2 MPS is experimental and must be opted into.
- NVIDIA CUDA, AMD ROCm and Apple MPS are separate accelerator profiles. GPU is optional; backend is selected only after capability detection and a smoke inference.
- Android/Termux is not an approved full-inference target. A future proot/Ubuntu experiment would be a separate host configuration and is not present now.

## Requirements policy

Do not state a universal RAM, VRAM, disk or runtime estimate until pinned model artifacts are measured. Registry records provide minimum observed RAM/VRAM, storage bytes, language support and throughput per model/revision. Current phone memory headroom is inadequate evidence for multi-stage inference and no inference was attempted. Local profile must support CPU execution where model/provider supports it, bounded concurrency, model unload, cache quotas and disk warnings. See [benchmark plan](../performance/benchmarking-plan.md).
