---
name: wayland-development
description: Design and debug HyprIsland Layer Shell placement, input regions, focus and output changes.
---

1. Identify which surface owns the interaction. Map compact, peek and panel states to anchor, exclusive zone, input region and keyboard policy.
2. Keep passive surfaces non-focusable. Use on-demand keyboard input only for deliberate interaction. Exclude transparent margins from hit testing.
3. Work in logical coordinates. Discover outputs at runtime; handle fractional scale, rotation, hotplug and compositor reconnects.
4. Verify pointer transitions, Escape, fullscreen and coexistence with Waybar on wide and narrow layouts. Test in an isolated session before changing a live desktop.
