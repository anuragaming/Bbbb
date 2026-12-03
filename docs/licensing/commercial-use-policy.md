# Commercial-use policy

AnuraDub may be commercially distributed only after a release-specific rights review. “Open source” for application code does not mean every bundled model, voice, dataset, sample media, dependency build or generated output has the same license.

## Decision states

- UNKNOWN: no sufficient source evidence; disabled as a commercial approval.
- REVIEW_REQUIRED: a license exists but scope, attribution, training chain, redistribution or terms need human review.
- APPROVED_FOR_CONFIGURED_USE: evidence is recorded for the exact configured revision and intended use; this does not imply endorsement or approve other revisions.
- BLOCKED: known restrictions conflict with the planned use.

The application may expose model metadata to local users, but it must not say “commercially safe” based only on a permissive code license. A bundle manifest lists exact source versions, weight/voice hashes, notices, license texts and required attribution. Model download UI displays access terms and usage limits before download. Unknown assets cannot be bundled in a commercial release.

Users retain responsibility for rights to imported video/audio and authorization for any speaker voice samples. Product documentation must distinguish copyright/license status, privacy consent and model capability. Maintain counsel review for ambiguities, especially trained-weight derivative status, voice rights and generated output rights. This policy is a release engineering control, not legal advice.

Audit references: [model audit](model-license-audit.md), [voice audit](voice-assets-audit.md), and [privacy](../security/data-privacy.md).
