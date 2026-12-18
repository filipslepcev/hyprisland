---
name: rust-engineering
description: Develop the Rust host, asynchronous state transitions, cancellation and IPC in HyprIsland.
---

Separate state transitions from I/O. Model activity identity, ownership and expiry explicitly. Use monotonic time for deadlines and a controllable clock for tests.

Bound queues and frame sizes. Coalesce replaceable progress events without dropping dismissals. Give every background task a shutdown path. Handle disconnected peers without panicking or logging payloads.

Exercise expiry after replacement, stale events and abrupt disconnects. Run format, Clippy and tests for the affected Cargo workspace when present.
