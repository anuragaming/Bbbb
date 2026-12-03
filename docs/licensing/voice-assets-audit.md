# Voice asset audit

No voice assets were downloaded or bundled in M0. Voice assets include pretrained voice packs, speaker embeddings, reference recordings, voice conversion adapters and any generated or user-provided samples. A TTS engine license does not grant rights to a voice or training corpus.

## Candidate findings

- Kokoro-82M declares Apache-2.0 for the model repository and lists voices for American/British English, Japanese, Mandarin, Spanish, French, Hindi, Italian and Brazilian Portuguese. Its catalogue does not list Vietnamese. The audit has not established a separate legal grant for each individual voice file or its source recordings; each chosen voice stays REVIEW_REQUIRED until its exact file, provenance, notices and upstream terms are checked.
- Piper voice cards identify dataset licenses and fine-tuning origins. OHF-Voice says its engine grants no license over voice models and that the full training chain matters. Some voice chains have restrictive/non-commercial datasets; the voice name alone is insufficient. Carry the exact MODEL_CARD with any redistributed model.
- pyannote diarization speaker embeddings are not TTS voices and must not be repurposed for voice cloning or identity synthesis.

For every voice record: asset ID/hash, source URL/revision, locale/accent claim, described attributes, recording/synthetic status, training-data license, full fine-tuning chain, attribution, redistribution permission, commercial status, speaker consent evidence where applicable, and review date. Do not infer gender, identity or consent from a filename.

Voice cloning is disabled by default. Enable a cloning provider only after the user confirms they own or have appropriate authorization for the reference audio, purpose and distribution. Do not create an impersonation preset for a real person without authorization. Remove reference samples under a documented retention setting after provider use.

Sources checked 2026-12-03: [Kokoro voice catalogue](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md), [Piper voice licensing](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/LICENSING.md), [Piper commercial-use notes](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/COMMERCIAL_USE.md). See [model license audit](model-license-audit.md).
