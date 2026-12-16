---
name: feedback_supabase_down_hub_reload_flood_1207
description: "7 Dec Supabase fully down 10:05-10:33 (Hub + telesales): one Hub tab fresh-loaded ~once a minute, ~750 requests per load (484 = per-file logo signing); restart fixed it; fix/hub-reload-flood-1207 adds batch signing, per-tab/browser read limiter, reload guard"
metadata:
  node_type: memory
  type: feedback
  originSessionId: f5a845e6-b85e-45a2-907f-564753d5af86
  modified: 2026-12-07T10:48:11.453Z
---

7 Dec 2026: Hub and telesales app down. Supabase ACTIVE_HEALTHY but nothing answered (MCP SQL "connection timeout", REST/auth curl hung). From 09:45 one Mac Hub tab (Tokyo VPN 37.120.210.15x, most likely Erin's) fired a burst of ~750 requests every 35-70s: 242 crew-logo files signed ONE BY ONE (POST+OPTIONS = 484), first-spend reads for every report client, then everything else. Signature of a fresh page load (logo cache and cachedRead are in memory). Statement timeouts from 09:50, ShareLock waits 10:00, total jam ~10:21. Charlotte restarted the project (Settings > General > Restart project), back at 10:33; ~70 auth token refreshes failed during the restart so app pages had to reload. WHY the tab kept reloading is NOT proven: the only automatic reload (reloadForNewBuild) is capped at 1 a minute, and some bursts were 35s apart.

She said "I've asked several times that the hub does not overload the database" and "fix it properly". 11-26 and 12-01 were each fixed one loader at a time, so the 12-07 fix caps all loaders: lib/requestLimiter (6 reads in flight per tab, 400 reads a minute per browser via localStorage, writes + /auth never held), lib/reloadGuard (more than 5 loads in 3 min in a tab = pause screen), crewFiles createSignedUrls batches of 100, Reports page first-spend through cachedFirstSpend (10 min). Branch fix/hub-reload-flood-1207 (commit 5f2964a3d).

**Why:** a fresh Hub load cost ~750 requests at once, so anything that reloads a tab repeatedly (a person, several tabs, a browser agent) can take down the shared database, the telesales app included.

**How to apply:** for "Hub/app down", run get_project, curl /rest/v1 with the publishable key, and query_logs per minute by cf_connecting_ip + user_agent + x_client_info ("hub-web build/<base36 ms>", decode to see fresh loads/deploys). A burst in 5-second buckets = a page load. If SQL can't connect, Charlotte restarts the project; I can't. Never add per-row or per-file requests on load. Related: [[feedback_hub_focus_reload_jammed_telesales_1201]], [[feedback_realtime_refetch_times_signing_flood]].

**16 Dec:** the 12-07 cap of 400 reads a minute per browser froze the Hub (about 112 freezes of 3 to 48s in 24h, in edge_logs gaps). Fixed, merged and live (PR 4006): burst of 1000 then 10 a second, never a stop; still 6 at once per tab. Telesales are on the CRM now, but the old app, portals and lead intake still share this database, so keep the 6 at once. InstallrHub all time reads ad_stats_monthly + last 2 months live (lib/ihAdTotals). Checked live after the merge: figures match, all-time read about 1s (was 3 to 4s), 600 reads back to back with no freeze. The CRM runs on Cloudflare, not this database, so Hub browser limits cannot affect it.
