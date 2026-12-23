---
name: project-ih-booking-tracking-1120
description: "IH booking tracking in Meta: Schedules column (CAPI) is the booking count; team-sent page is /before-your-call; CRM Schedule events carry form lead_id since Serafim's fix (confirmed 11-22)"
metadata:
  node_type: memory
  type: project
  originSessionId: 84ff217e-d696-4122-969a-ad52b0397fc8
  modified: 2026-11-20T14:22:29.384Z
---

20 Nov 2026 state of InstallrHub booking/webinar tracking in Meta (dataset 6022454534459147):

- Bookings = standard **Schedule** CAPI event (Hub sender up to Oct, Serafim's sales CRM since 2 Nov, demos only). Use the Schedules column, not custom conversions.
- Old URL custom conversions renamed "OLD, do not use": BLC Schedule (any URL containing thank-you, so webinar sign-ups counted as bookings) and InstallrHub Booking (www URL, dead since 28 Sep because the site runs on installrhub.com without www). Meta rules can't be edited, only renamed. No ad set used either.
- Any site page with "thank-you" in its path counts as a booking. The page the team sends people is **installrhub.com/before-your-call** (copy of /thank-you, keep in step). /thank-you/next-steps redirects there. Both booked-call nurture emails link there (changed 20 Nov).
- Webinar: Webinar Registration conversion (Lead + /webinar/thank-you) gets both pixel and site CAPI (api/_metaCapi.js), shared event_id. Working.
- Hydra (instant forms, LEAD_GENERATION): the CRM's Schedule events carry no user_data.lead_id (0 of 32 vs 10 of 15 in Oct from the Hub), so Meta can't tie bookings to form leads. Charlotte asked Serafim 20 Nov; CONFIRMED FIXED 22 Nov: a Hydra form lead (InstallrHub 79, Lookalike) booked a demo online 07:57 UTC and the only Schedule event that hour carried lead_id plus email, phone, fn, ln, external_id. Unblocks a "Conversion leads" switch (still needs enough booking volume). Staff-booked demos send Schedule too; events carry no fbc/fbp. The Hub's own QualifiedLead sender (meta-quality-sync) has never sent, but the CRM now sends a QualifiedLead event: 10 since 9 Dec against 9 shown demos, timings fit demo held (checked 23 Dec 2026, Serafim to confirm). Schedule = every demo booked, weak leads included. Serafim was already asked on 20 Dec for good-lead events: read that before drafting another message.

**Why:** Charlotte wants Meta fed clean booking data without touching live ads.
**How to apply:** check Serafim's answer before advising on Hydra optimisation; never point people-facing links at a thank-you URL. See [[feedback-meta-lead-counting]].

23 Dec 2026, settled with Charlotte (she was frustrated by vague answers, so use this split): **leads are ours to tell Meta, demos are the CRM's.** Website good leads = our website sends 'Lead' (browser + server, live 20 Dec, js/lead-fit.js). Facebook form good leads = Hub `meta-booking-events` sends 'GoodLead' with Meta's lead id (live 23 Dec, first 5 accepted by Meta at 09:41; ledger `meta_capi_good_leads_sent`). Hub Action fires at 200 good leads Meta has had, never form volume. Demo booked 'Schedule' = CRM, sent for weak leads too: Serafim says it's sorted, but Wayne Clark (0-4 installs, pursuing MCS, ECO4) was sent 04:30 on 23 Dec. Demo shown = CRM 'QualifiedLead', leave alone.
Meta refuses events over 7 days old, so nothing can be backdated. "29 good demos" counts only good Facebook form people who booked; client survey counts are low because sending began 14 Dec and 110 surveys carried over on the CRM switch have no booked time.
