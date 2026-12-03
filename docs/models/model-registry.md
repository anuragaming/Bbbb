# Model registry contract

The registry is an application metadata catalog, not a model downloader. A model record contains model_id, display_name, provider_id, task, upstream URL, pinned revision, runtime constraints, file list, total bytes, SHA-256 per file, supported locales and task capabilities, CPU/GPU requirements, quantization, license identifiers, attribution, network/access conditions and verification timestamp.

License fields are separate for implementation source, weights, voice assets and training-data evidence. Commercial status has controlled values UNKNOWN, REVIEW_REQUIRED, APPROVED_FOR_CONFIGURED_USE, BLOCKED; only a review record with evidence can set an approved state. A license URL alone does not prove dataset rights, voice consent or compatibility with a product bundle.

Installation is an explicit user action: show total download size, destination, source, hash, storage estimate, network use, license and access requirements before starting. Download to an isolated temporary path, verify hash and signature when published, inspect archive paths before extraction, atomically move into the model store, then run dependency/capability checks. Failed installation never becomes READY. Removal checks active job leases and preserves project outputs.

No model is downloaded during M0. The schema maps to ModelRegistry and ModelInstallation in [data model](../database/data-model.md); lifecycle API is in [API contract](../api/api-contract.md).
