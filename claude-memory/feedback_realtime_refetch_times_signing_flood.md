---
name: feedback_realtime_refetch_times_signing_flood
description: "26 Nov Supabase 'flooded' = Hub realtime reload x per-file createSignedUrl (155k Storage calls/hr); cache signed links, debounce reloads; how to find it in logs"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 4593ab4c-c6b6-4b1e-9e6c-4a4c3064dd08
  modified: 2026-11-26T11:30:01.870Z
---

26 Nov 2026: "the Hub flooded Supabase" was crew-logo signing: CrewContext's realtime listener reloaded all crew_deliverables on ANY save, and signDeliverables signed ~260 files one createSignedUrl each, in every open tab (~155k/hr). No errors, just volume. Fixed in src/lib/crewFiles.js (per-tab signed-link cache, reuse while 1h left) + 1.5s debounce on the reload (32d07a7df). Serafim told via docs/serafim-2026-11-26-storage-flood.md.

**Why:** a realtime "refetch everything" multiplied by per-row/per-file requests multiplied by open tabs explodes quietly as data grows (it had run since 10-11).

**How to apply:** for a "flood" report, query_logs edge_logs grouped by method + first path segments + referer, then saves (PATCH) vs reloads (GET) vs signs per IP. Never add a realtime refetch that also signs or fans out per row; batch (createSignedUrls) or cache. Fix only lands per tab after a refresh, so expect a burst then near zero. Related: [[feedback_whole_impact_before_any_change]].
