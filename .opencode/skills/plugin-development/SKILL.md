---
name: plugin-development
description: Specify or review plugin messages, activity lifecycle and compatibility across the host, shell and SDK.
---

Write one example exchange before changing the contract. Specify version, frame boundary, owner, activity ID and what each peer does on failure.

Define duplicate creates, updates after dismissal, disconnect cleanup and unknown fields. Route actions to the owning connection. Accept declarative components only; never evaluate commands or QML from a payload.

Use shared fixtures for producer and consumer tests. Check old and new peers, partial frames, invalid lengths and slow readers. Document compatibility and migration steps.
