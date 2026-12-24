---
name: caveman-stats
description: "Show recorded output and cache-read token usage and mode attribution"
---

This skill is delivered by `hooks/caveman-stats.js` (read by `hooks/caveman-mode-tracker.js` on `/caveman-stats`). The model does not need to do anything when this skill fires â€” the hook returns `decision: "block"` with the formatted stats as the reason. The user sees the numbers immediately.
