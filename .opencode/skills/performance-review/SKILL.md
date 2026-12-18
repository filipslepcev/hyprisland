---
name: performance-review
description: Measure HyprIsland CPU, memory, wakeups, latency and animation smoothness before and after changes.
---

Record the build profile, compositor, output scales and refresh rates. Use the same workload and observation interval for baseline and candidate.

Compare idle, music playback, bursty updates, repeated panel transitions and plugin restarts. Separate host, shell and provider costs. Report CPU, resident memory, wakeups and frame-time percentiles when measured.

Investigate polling, repeated allocation and blocked UI work first. Re-run the same workload after one change. State missing measurements explicitly; keep raw traces out of Git.
