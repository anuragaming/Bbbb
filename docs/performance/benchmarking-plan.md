# Benchmarking plan

No benchmark was run in M0. Record raw data, not marketing claims. Each result includes device model, OS/kernel, CPU/GPU and driver, RAM/VRAM, thermal state, Python/runtime versions, provider and model revision/hash, locale pair, quantization, input fixture/license, video duration, concurrency and date.

## Metrics

- ASR: WER, CER, timestamp absolute error and real-time factor (processing seconds / media seconds).
- Diarization: DER, missed speech, false alarm, speaker confusion and overlap handling against licensed annotations.
- Translation: completeness, terminology consistency, named entity preservation and blind human review per language pair.
- TTS: success/invalid-audio rate, duration, latency, pronunciation and blinded naturalness review; no invented scalar if no validated method.
- Synchronization: slot violation, overlap count, missing dialogue, time-stretch ratio and human intelligibility review.
- System: wall time per video minute, peak RSS, peak VRAM, temp/output/cache disk, startup time, worker recovery and export success.

## Method

Use fixed, rights-reviewed fixtures covering noisy speech, multiple speakers, overlap, long silence, short dialogue and varied codecs. Run separate cold-cache and warm-cache profiles; measure at least three repetitions when practical and report median plus spread. Never compare runs with different model hashes as if equivalent. Do not infer realtime capability from one short fixture.

Choose numerical acceptance targets only after product owner selects first language pairs and a representative reference set. Publish known limitations and hardware applicability with every benchmark. See [test cases](../testing/test-cases.md), [acceptance criteria](../testing/acceptance-criteria.md), and [resource requirements](resource-requirements.md).
