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
- Hydra (instant forms, LEAD_GENERATION): the CRM's Schedule events carry no user_data.lead_id (0 of 32 vs 10 of 15 in Oct from the Hub), so Meta can't tie bookings to form leads. Charlotte asked Serafim 20 Nov; CONFIRMED FIXED 22 Nov: a Hydra form lead (InstallrHub 79, Lookalike) booked a demo online 07:57 UTC and the only Schedule event that hour carried lead_id plus email, phone, fn, ln, external_id. Unblocks a "Conversion leads" switch (still needs enough booking volume). Staff-booked demos send Schedule too; events carry no fbc/fbp. QualifiedLead event (meta-quality-sync) has never sent.

**Why:** Charlotte wants Meta fed clean booking data without touching live ads.
**How to apply:** check Serafim's answer before advising on Hydra optimisation; never point people-facing links at a thank-you URL. See [[feedback-meta-lead-counting]].
