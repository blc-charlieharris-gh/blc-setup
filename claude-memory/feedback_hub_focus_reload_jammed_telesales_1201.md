---
name: feedback_hub_focus_reload_jammed_telesales_1201
description: "1 Dec telesales slow/cut off = Supabase front door jammed 08:10-08:12 UK while one Hub tab sent ~4k req/min; useClientOnboarding mounted ~8x, each re-read ~20 tables on focus; fixed with sharedRead (#3783); cause correlated, not proven"
metadata:
  node_type: memory
  type: feedback
  originSessionId: df523f75-01fc-4c88-8e6f-579989e1024d
  modified: 2026-12-01T08:46:34.279Z
---

> **Old app (18 Dec 2026):** app.installrhub.com is being retired (still used a little), the team is moving to crm.installrhub.com. Kept as history; check the CRM first. See [[feedback-say-crm-not-app]].

1 Dec 2026: telesales (app.installrhub.com) "not working, then very slow". Logs: PostgREST jammed 08:10:40 to 08:12 UK (522s at 90s, "Thread killed by timeout manager", 28 statement timeouts); telesales fast before and after. Heaviest user at that minute: one Mac Hub tab, ~4,000 requests in a minute (~4x the whole Hub's normal rate). Cause: useClientOnboarding is mounted by ~8 components at once, each ran its whole ~20-table read on every window focus (15s gate) = ~80 requests per click back into the Hub. Fixed in #3783: lib/liveReload `sharedRead` (one in-flight read per key per tab, `since` so joins never predate a change), makeReloader coalesce, focus 30s. Charlotte asked "are you sure?": the Hub was correlated, NOT proven the cause (Supabase realtime/checkpoints were slow too). Also on our side: `ad_windowed_totals` RPC ~2.4s, 19 failures that morning.

**Why:** a 26 Nov flood (see [[feedback_realtime_refetch_times_signing_flood]]) was a different leak, so "I thought we fixed this" needed that distinction spelled out. Any hook mounted N times multiplies its reload triggers.

**How to apply:** for "telesales slow", query_logs edge_logs per minute split by referer domain (app vs internal), then postgrest_logs for jams, then the busiest Hub user-agent's paths (equal counts across many tables = one loader repeating). Say clearly what is proven vs only timed together. New loaders used in many places go through sharedRead.
