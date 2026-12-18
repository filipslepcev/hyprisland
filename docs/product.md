# Product brief

HyprIsland should let someone check and control an ongoing task without leaving their current window. Start with Hyprland on Wayland.

## First prototype: music interrupted by volume

1. A playing track appears in a compact pill at the top centre of the display.
2. Hovering reveals playback controls. Moving into the controls keeps them visible.
3. Changing volume temporarily replaces the compact track. Repeated changes update one indicator.
4. When the indicator expires, the latest track returns. A stopped track must not reappear.
5. Escape dismisses an open panel. Passive updates never steal keyboard focus.

Test against a wide landscape display and a narrow portrait display. The island must not obscure workspace controls or intercept clicks outside its visible bounds.

## Decisions before implementation

- Should an idle island disappear or retain a small clock?
- Should activities follow the focused output or stay on one configured display?
- How should Waybar reserve space when the island is integrated?

The first prototype does not require a marketplace, a plugin installer or a replacement desktop shell.
