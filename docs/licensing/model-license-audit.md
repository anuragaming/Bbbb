# Model and software license audit

Audit date: 2026-12-03. This is a source-based engineering inventory, not legal advice. License labels are not an overall rights clearance. Before any distribution, pin each source revision, weight file, voice file, dataset/model card and dependency build, preserve notices, and obtain specialist review for unresolved rights.

| Candidate | Source-code license | Model-weight license | Voice assets | M0 disposition |
|---|---|---|---|---|
| faster-whisper / OpenAI Whisper | faster-whisper declares MIT; OpenAI states Whisper code and weights are MIT | Original Whisper weights: MIT; any converted/repacked model must be pinned and its provenance verified | Not applicable | Candidate; exact model/version/hash and dependency notices required |
| pyannote.audio / community-1 | pyannote.audio declares MIT | community-1 model repository declares CC BY 4.0 and requires accepting access conditions | Not applicable | Candidate; attribution and separate training/data review required; no universal product clearance |
| Argos Translate | Argos Translate declares dual MIT or CC0 | Each .argosmodel is a separate artifact; no package-level grant was verified for an unspecified locale pair | Not applicable | Candidate code only; each language package remains UNKNOWN |
| VAD provider | No source project selected | No weights selected | Not applicable | OPEN; audit exact source and weights after provider choice |
| Alignment provider | No source project selected | No weights selected | Not applicable | OPEN; audit exact source and weights after provider choice |
| Kokoro | Upstream inference repository license is Apache-2.0 | Kokoro-82M model card declares Apache-2.0 | Voice catalogue is in the model repository, but separate file/dataset grant for each chosen voice was not established in this audit | Candidate; exact voice and source data review required |
| Piper | OHF-Voice engine is GPL-3.0-or-later | Project states it grants no general license over voice weights; inspect each model card and full fine-tuning chain | Per-voice MODEL_CARD and dataset chain; statuses differ | Optional candidate; bundle only after voice-by-voice review and GPL distribution decision |
| Demucs | Source repository declares MIT and is archived | Upstream model-weight rights are not established by source MIT license | Not applicable | Exclude from commercial package pending authoritative written clearance |
| FFmpeg | License depends on build options and linked libraries | Not applicable | Not applicable | Select an LGPL-compatible build or document GPL obligations before distribution |

Primary sources: [faster-whisper LICENSE](https://github.com/SYSTRAN/faster-whisper/blob/master/LICENSE), [OpenAI Whisper](https://github.com/openai/whisper), [pyannote.audio metadata](https://github.com/pyannote/pyannote-audio/blob/main/pyproject.toml), [Community-1 model card](https://huggingface.co/pyannote/speaker-diarization-community-1), [Argos Translate](https://github.com/argosopentech/argos-translate), [Kokoro repository LICENSE](https://github.com/hexgrad/kokoro/blob/main/LICENSE), [Kokoro weights](https://huggingface.co/hexgrad/Kokoro-82M), [Piper licensing](https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/LICENSING.md), [Demucs upstream issue](https://github.com/adefossez/demucs/issues/327), [FFmpeg legal page](https://ffmpeg.org/legal.html). Source pages were checked 2026-12-03.

## Release gate

Registry stores independent fields for source, weights, voice files, training datasets, attribution, access agreement, model card revision and hash. A commercial-use value remains UNKNOWN until evidence covers all applicable layers. A user may configure an unapproved experimental model locally, but the app must not label it commercially approved or bundle it by default. See [voice audit](voice-assets-audit.md) and [commercial policy](commercial-use-policy.md).
