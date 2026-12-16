---
name: crm-lost-leads-1215
description: Lost homeowner leads from the CRM. Hub side live 15 Dec 2026, the CRM not sending them yet; how to check, find and fill in the missed ones
metadata:
  type: project
---

The Hub takes the CRM's `lead_lost` and `lead_lost_undone` (crm-events, `_shared/crmLostLeads.js`). As of 15 Dec 2026, 15:51, the CRM had sent none. 28 were filled in by hand (PRs 3979 and 3991), covering losses found up to the afternoon sweep (latest: 15 Dec 14:09). Charlie: leave it with Serafim, no more messages to him; keep checking until resolved.

**Why:** lost figures and reasons in the Dashboard, Performance and client reports read `lead_lost_events`, and the CRM has been the only place leads are marked lost since 12 Dec. My first fill (17) was wrongly called complete: a fast sweep hit the CRM's request limit and refused lookups looked like "nothing found".

**How to apply:**
1. Arrived? Count `hub_crm_tele_events` where event ilike '%lost%'. First real one: check its reason and that `lead_lost_events` has a `crm:` row (`crm-fill:` = filled in by hand).
2. Missed ones: in the browser pane on crm.installrhub.com (read only), page `/api/tele-contacts?list=lost_or_junk&sort=last_spoke&dir=desc&page=N&pageSize=50` (also sort=enquired; take `lines` and `older` where open is false), then each `/api/tele-calls/opportunities/<id>/story`, entries "Marked lost: ...". One at a time, about 350ms apart, retry any refused, and count refusals. Skip the 12 to 13 Dec switch tidy, junk, and text-in copies.
3. Match by name and postcode to `lead_intake_events` / `leads`, then copy `20261215190000_fill_crm_lost_leads_2.sql` with an on-merge file. Resends by the CRM don't double count.
