---
name: project_mot_tracked_on_lead_1222
description: The new Installer MOT must work before, between and after demos, be a trackable trust link in Hub and CRM, and record sent, progress, videos and clicks on the lead
metadata:
  type: project
---

Charlotte, 22 Dec 2026: the new MOT is for brand new leads AND leads already in (demo not held yet, or already had). Hub and CRM must both show on the lead whether it was sent, how far filled in (part, full), videos watched and what was clicked, so the team knows whether to send, chase or finish it. The team makes the link from Trust links like the others. The last page shows: calendar if no demo, their demo's details if booked, rebook if missed, follow-up booking if they've had it.

**Why:** one MOT for every stage, and no asking somebody with a demo booked to book one.

**How to apply:** checked 22 Dec: trust links already record sent, opened and video watching and pass opened and videos to the CRM (`sales_trust_*`, `hub_crm_outbox` door trust-activity); video tracking only takes YouTube ids, so our own mp4 clips need adding; the old MOT's progress log is anonymous, so tying it to a lead is new; follow-up booking already works on the after-demo page (`inside-followup`, `trust_followup_mode` on). Serafim's side needed to show MOT progress in the CRM. Demo details show only from the person's own link, never from a typed email. Nothing built until team sign-off; the mock-up has all four last pages (branch feat/mot-part2-1214). See [[project_installer_mot_team_mockup_1216]].
