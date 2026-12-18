# Proposed architecture

These are candidates for a prototype, not implemented interfaces. Validate the window behaviour first.

| Planned location | Responsibility |
| --- | --- |
| `apps/shell` | Qt 6 / QML on Wayland Layer Shell. Render views, handle input and animate transitions. |
| `apps/daemon` | Rust / Tokio. Own activity state, priority, timeouts and plugin lifetimes. |
| `packages/protocol` | Versioned JSON messages and example exchanges over a user-local Unix socket. |
| `packages/sdk` | TypeScript / Effect helpers for plugin authors. |
| `plugins` | Separate providers, starting with media and volume. |

The shell renders predefined components. Plugins supply data and receive action identifiers, never executable UI code. Separate processes isolate crashes, not permissions. Treat locally installed plugins as trusted executables.

Use MPRIS and PipeWire events where available. Reconcile state on reconnect. Limit message sizes and validate inputs at the host boundary. Avoid recording titles, clipboard contents or notification bodies in logs.

Create directories when they have real content. Record significant decisions in [ADRs](adr/README.md) after testing the trade-offs.
