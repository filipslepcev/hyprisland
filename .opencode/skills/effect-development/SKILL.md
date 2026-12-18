---
name: effect-development
description: Design typed TypeScript and Effect APIs for the HyprIsland plugin SDK.
---

Check the installed Effect version before choosing APIs. Start with the plugin author's call site and a concrete failure case.

Decode external messages from unknown input at the boundary. Use tagged errors for recoverable failures. Scope connections and subscriptions so interruption releases resources. Retry transient transport failures only; avoid replaying non-idempotent actions.

Test with an in-memory transport and controlled time. Check cancellation, malformed responses, type inference and a complete create-to-dismiss exchange.
