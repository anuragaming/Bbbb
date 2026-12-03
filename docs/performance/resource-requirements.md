# Resource requirements

M0 records observations and a model-specific measurement policy; it does not invent a universal minimum. A working Local profile must first pass a no-model startup profile, then each model/provider is checked independently for memory, storage, runtime and thermal stability.

## Profiles

- **LOW_RESOURCE:** one worker, one active model, small/quantized compatible model, CPU, bounded upload and cache, sequential stages, unload between stages.
- **BALANCED:** controlled CPU parallelism, moderate model footprint, reusable stage artifacts and explicit disk reservation.
- **QUALITY:** larger model or supported accelerator, limited concurrent jobs, independent VRAM headroom and graceful CPU fallback only when provider supports it.
- **UI_ONLY:** project editing/export of existing artifacts without an AI model installed.

Selecting a profile never promises a model will fit. The compatibility checker compares model metadata with currently available RAM/VRAM/disk and refuses unsafe automatic loading; the user may choose a smaller model. Never assume GPU, CUDA, ROCm, MPS or Android NPU availability.

## Storage estimate method

Estimate before work: original source bytes + normalized audio (sample_rate × channels × bytes_per_sample × duration) + per-segment TTS + render temporary output + retained model files + cache reserve. For a 16 kHz mono 16-bit PCM intermediate, raw audio is approximately 1.92 MB per minute before container overhead. This is a formula estimate, not a measured application total. Model sizes come from pinned artifact manifests, not guessed labels. Warn before a job if available space cannot meet the calculated temporary/output reserve.

The inspected phone had 7.5 GiB total RAM, 2.3 GiB available at that moment and 146 GiB free storage. This is insufficient evidence to claim full multi-model inference viability. See [hardware facts](../models/hardware-requirements.md) and [benchmark plan](benchmarking-plan.md).
