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

**16 Dec 2026 check:** still no lost events from the CRM. Missing from the Hub for live clients: Josh Grant (Jones and Baker, 15 Dec 17:44) and Paul Crannaford (NIBE lead, 14 Dec 10:36). Not a full sweep, so there may be more.

**Cancellations gap, Hub side, found 16 Dec:** surveys booked in the old app but cancelled in the CRM drop out of booked counts (`hub_survey_returned`), but never reach the cancellation count or rate: `ad_performance_windowed` cancels and the app half of `settled_rates` read `cancellation_events` only. 4 missed so far (NIBE: Crannaford, Adams, Gatehouse; Gas Worx: Humphreys). Check whether it has been fixed before raising it again.

**Cancellations fix (16 Dec):** branch fix/crm-cancellations-1216, LIVE 16 Dec 08:29 (PR 4004), checked in the Hub's cancelled lists. 7 were missing, not 4: NIBE 3, Gas Worx 3 (Mark Humphreys, Jackie Eddy with two installers), Green Tide 1 (Carl Stevens). InstallrHub's all-time read on Performance sits close to the 4s database limit (3.98s before the merge, two timeouts just after, the automatic retries worked).

**Full sweep 16 Dec, 12:50:** still no lost events from the CRM. 17 real losses missing: 15 Dec Nadim Khan (Outlook lead), Josh Grant; 16 Dec Khalid Mahmood, Balwant Singh, Piers Chapora, Eliza Wear-Nightingale, Michael Jackman, Pritam Raghoonath, Paul Crannaford, Zulqarnain Anjum, Jonathan Melson, Jackie Eddy (Gas Worx lead), Mark Humphreys, Dai Gunter, James Cowan, Martin Donnelly, Morgan Wyn Pugh. NOT losses: about 330 marked lost 16 Dec 11:50 to 11:59 by Serafim, "reactivation list in the old app" (a tidy of old lists); never fill those in. Leads, bookings, moves and cancels since 12 Dec all matched CRM = Hub = portal. Also found: 5 surveys cancelled in the old app with no cancel record, so the Hub still counts them booked (Paul Johnson/Cozy, Zulqarnain Anjum/Elect, Pritam Raghoonath/NIBE, Kenneth Robson/SWH, Luca Rampino/Gas Worx); portals show them Cancelled. Check both were fixed before raising again.

**Fixed 16 Dec, 13:10 (PRs 4016, 4018), checked live:** all 17 losses filled in (45 by hand so far), and 11 old-app surveys moved from booked to cancelled: the 5 above plus Abdul Nadim, Brian Peed, Anwen Hughes, Malcolm Conlon, James Campbell-Barnard, Hannan Ali. All 32 surveys the CRM has as cancelled are cancelled in the Hub. Rows added by hand have `last_event_id` starting `hub-fill:` in `hub_crm_tele_bookings`.
**Charlie's rule (16 Dec): the Hub matches the CRM**, even where the CRM may be wrong (Paul Johnson was quoted £3,175 by Cozy Home; Elect marked Hannan Ali surveyed). Say it once, then match. Lost leads will fall behind again until the CRM sends them: next sweep starts from 16 Dec 11:41.

**16 Dec, about 16:20, Charlotte: the CRM has been updated, so payments and lost leads should now be sent.** Payments confirmed arriving (15:00 on). She wants lost leads done as its own session on 17 Dec: check they arrive (step 1), check reasons and no double counting against the `crm-fill:` rows, then fill anything missed since 16 Dec 11:41.
**Arriving since 16 Dec 14:59** as `tele_lead_lost`: 5 by 16:13, all 5 with a `crm:` row in `lead_lost_events`. For 17 Dec: 2 of the 5 came with reason "other" and show no reason in the Hub; 1 (`ho:meta:1567923721836144`) matched no Hub lead, so no name or client; then sweep the gap from 16 Dec 11:41 to 14:30.
Same session: Performance's "top lost reasons" column times out over a month (InstallrHub, Nov). Cause: `ad_top_lost_reasons` joins `lead_intake_events` per lost row on COALESCE(ghl_contact_id, raw->>'crm_source_ref'); check for a matching index or split the join.

**17 Dec: done.** The CRM sends them from 16 Dec 14:30 and all 37 so far are in the Hub with their reasons.
