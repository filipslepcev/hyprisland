---
name: qml-design
description: Design Qt Quick views and interruptible animations for compact activities, peeks and panels.
---

Start with a state table covering hover, click, Escape, replacement, expiry and reduced motion. Use one source of truth for the selected activity.

Keep spacing, radius, duration and colour tokens shared. Animate from the current geometry when interrupted. Avoid binding loops and per-frame JavaScript. Preserve hit targets as a peek expands.

Preview long titles, missing artwork, keyboard navigation and rapid activity changes. Check contrast, elision and reduced-motion behaviour before polishing transitions.
