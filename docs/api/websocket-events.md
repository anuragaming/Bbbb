# WebSocket events

Two versioned channels are planned: job updates at /ws/v1/jobs/{job_id}; Hybrid agent control at /ws/v1/agents/{agent_id}. Both are authorized by workspace and resource scope. Local browser uses same-origin session protection. Cloud browser uses the supported authenticated session. Do not put bearer tokens in query strings.

## Event envelope

~~~json
{
  "schema_version": 1,
  "job_id": "UUID",
  "sequence": 18,
  "event_id": "UUID",
  "occurred_at": "2026-12-03T00:00:00Z",
  "type": "job.progress",
  "payload": {"stage": "ASR", "progress": 0.42, "message": "Transcribing"}
}
~~~

Job event types: job.queued, job.started, job.stage_started, job.progress, job.checkpointed, job.cancel_requested, job.succeeded, job.failed, job.cancelled, job.retrying, artifact.ready and job.snapshot_required. Progress is nullable if a provider cannot estimate completion; do not fabricate precision. Error payloads contain a stable error code and safe summary.

Agent event types: agent.hello, agent.heartbeat, agent.job_offer, agent.job_accept, agent.job_progress, agent.job_checkpoint, agent.job_complete, agent.job_reject and agent.revoked. A job offer carries a signed, expiring grant with allowed project/artifact IDs, stage, provider operation, size ceiling and nonce; never a shell command or arbitrary path. Agent completion returns artifact manifest hashes, not trusted file paths.

## Replay and flow control

JobEvent rows are durable and monotonically sequenced per job. Client supplies last seen cursor after connection setup; server replays events after that cursor, then streams new events. Duplicate delivery is allowed; clients deduplicate by sequence. If retention removed a cursor, server sends job.snapshot_required and client reloads REST state. Agent messages are idempotent by grant ID and sequence.

Use ping/pong and bounded queues. A slow client cannot stall worker progress; dropped live notifications are recovered through replay. Disconnect does not cancel work unless an explicit cancel is accepted. Agent revocation closes the channel and invalidates future grants. See [agent trust](../deployment/hybrid-architecture.md), [API contract](api-contract.md), and [privacy](../security/data-privacy.md).
