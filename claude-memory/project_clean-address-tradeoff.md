---
name: clean-address-tradeoff
description: Since PR 294 (2026-11-25) ih_* never show in the address bar; what attribution is knowingly lost and the direct-visitor rule
metadata:
  node_type: memory
  type: project
  originSessionId: 0b280666-9553-42f8-8cef-eb33f3b933a1
  modified: 2026-11-25T13:37:35.350Z
---

Since PR 294 (merged 2026-11-25), js/track.js removes ih_channel, ih_landing, ih_referrer and ih_place from the address bar (`tidyUrl`), but internal links and `ihTrack.carry` still carry them, for every visitor, direct visitors included.

**Why:** Serafim wanted a clean address bar. The review found that skipping direct visitors' links made the next page record itself as ih_landing when cookies were declined, so carrying for everyone was restored.

**How to apply:** The accepted loss applies only when cookies are declined and the visitor refreshes a page other than the first one. Untagged visitors then read as direct. Tagged visitors keep their channel, but ih_landing becomes the refreshed page. Don't "fix" this by writing ih_* back into the URL. Don't drop the first touch from a direct visitor's links either.

Related: [[local-attribution-testing]]
