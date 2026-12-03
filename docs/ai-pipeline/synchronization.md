# Dialogue synchronization

Every dialogue segment stores source_start_ms, source_end_ms, translated_text, speaker_id, locale, voice_assignment_id, generated_duration_ms, target_start_ms, target_end_ms and timing_status. Timing status values: UNCHECKED, FIT, STRETCHED, OVERLAP, CONFLICT, MISSING_AUDIO.

After TTS, measure decoded audio duration rather than trusting provider estimates. Compare available timeline with generated duration and neighboring turns. Try, in order: preserve natural speech rate; modest provider-supported rate change; bounded high-quality time stretch; adjust pause placement within allowed slack. Do not speed up aggressively, delete words, silently shorten audio or move dialogue across speaker order.

When a segment exceeds its slot, calculate conflict and present the user with choices: prioritize natural voice, preserve original timing, or preserve complete dialogue. If neighboring segments overlap, preserve source overlap metadata and require explicit resolution when the chosen export mode cannot represent it. The UI must show the conflict and preview.

M0 does not select numerical stretch limits or claim acceptable intelligibility; these are model/language-specific benchmark outcomes. Record chosen bounds, audio algorithm/version, input duration, output duration and human review result. Acceptance tolerances are defined per locale in the benchmark plan. See [pipeline stages](pipeline-stages.md), [performance benchmarks](../performance/benchmarking-plan.md) and [Studio requirements](../testing/acceptance-criteria.md).
