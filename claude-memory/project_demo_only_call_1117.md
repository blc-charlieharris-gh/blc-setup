---
name: project-demo-only-call-1117
description: "From 17 Nov 2026 InstallrHub books DEMO calls only; /book-discovery stays for manual team links; 20 demos/week target; say 30 min, block 45"
metadata:
  node_type: memory
  type: project
  originSessionId: 9dc3aceb-657b-4b2c-a76b-a34d8a066262
  modified: 2026-11-17T14:09:05.964Z
---

Charlotte 2026-11-17: every ad, website page, webinar page, email, Sales kit and link now goes to /book-demo. Discovery is
no longer booked by any automation; /book-discovery stays only for the team to send by hand.

- Say 30 minutes everywhere; the calendar blocks 45 on purpose (overrun buffer). Not a problem to fix.
- Remove the "which calendar" choice (discovery vs demo, book=demo param, event discovery_page) in the Hub and site: one target, demo.
- Pre-call emails: best emails go to the demo sequence (6+ before the call even when booked at short notice), a short discovery
  series stays; a booking that switches type must move to the right sequence.
- Demo bookers land on /thank-you; /thank-you/next-steps ("now we've spoken") becomes an after-demo link for the team, maybe dropped.
- Target 20 demos a week, no discovery target. Reporting still counts discoveries, and must show they were manual (no rogue automation).
- `/book-a-demo` is an old URL that redirects to /book-discovery: the naming trap behind 112 short links and the no-book nurture.

- No discovery option anywhere in the Hub (not even "manual only"): link picker, Sales kit, webinar build all demo only.
  The /book-discovery page just stays live; nothing we build factors it in.
- The "not closed" onboarding email is the app's (Serafim), not ours; the /book-a-demo redirect change fixes its link.
- Done in stages, each one closed: a stage done today must not break anything if the next waits till tomorrow;
  any cross-stage dependency is flagged so we do them together. Meta ad wording is Charlotte's, last.

- Stage 1 LIVE 11-17 (site #266 + nurture SQL run): site books demo everywhere, book-a-demo -> /book-demo, no-book +
  demo-confirmation emails fixed. Next: Stage 2 Hub (112 short links, link picker, Sales kit + /book-demo/embed, webinar
  build + 25 Nov drafts/replay), Stage 3 pre-call emails + type switching, Stage 4 reporting, then her Meta wording.

- Stage 2 pushed 11-17 (marketing-agent feat/demo-only-hub-1117 + SQL: short_links retarget, calendar_events.discovery_page
  null). Left for Stage 4: ReportModal/eventReport, IhFunnels, SalesDiary targets, EmailPerformance discovery columns.
  broadcasts edge fn textLinkProblem still knows 'discovery' links (harmless, not redeployed).

- Stage 2 LIVE 11-17 (merged, 128 short links on demo). Stage 3 proposed 11-17, awaiting her OK: demo 8 emails (confirm,
  low-quality leads, SmartWay, burned before, first month, costs, worst case, 20-min join), discovery 4 (confirm, Ryan
  J&B, don't need more leads, 20-min); no shared emails. Step A = SQL only (works on today's engine); step B = nurture-run:
  squeeze timing for short notice, demo booking takes them off discovery series, add-to-calendar shows 30 min.
  Switching kind already works (sequence sees no call of its kind -> call_cancelled; other enrols).

- Stage 3 built 11-17: SQL A (scratchpad stage3a-emails.sql, guarded, remaps active demo current_step 2/3->4, 4->5),
  branch feat/demo-precall-timing-1117 (callSchedule in _shared/bookedCalls.js, demo_booked exit, 30-min Add to
  calendar), nurture-run paste copy in _deploy (live was v98 = main). Email 3 adds GasWorx £10/£1 + LJP hiring line.
  Stage 3 LIVE 11-17 11:45 UTC: SQL run, merged, nurture-run v99 booted clean, 11 active demo enrolments re-timed
  (none overnight). Stage 4 (reporting) still to do, then her Meta wording check.

- Stage 4 finding 11-17: IH "booked" = DISCOVERY only almost everywhere (b2bAppointments.js fetch* default kind
  'triage'; settled_rates() ih_calls discovery only), so direct demos show as no bookings: Performance Booked/Cost per
  booked/Booking rate, Dashboard cost/appointment, Campaigns Surveys 7D/CPS, sign-up costs, Actions "spent, no bookings",
  Creative Testing per booking, Sales diary bookRate, Sales Model. Proposed: booked = first sales call of either kind,
  one per person (Charlotte CHOSE this 11-17: "first call"). Manual check: hub_crm_bookings.booked_by staff/online + site_form_submissions page/utm.

- Stage 4 built 11-17: branch feat/ih-reporting-demo-1117 (b2bAppointments kind 'booked' default, callCalendars,
  demoIfFirst; KPIs demo-led, discovery cols kept at the end; Sales diary 20 demos; Actions card
  discovery_from_automation from site_form_submissions tracking; panel dropped per her) + SQL
  20261117190000_settled_rates_ih_first_call.sql. Left: Sales Model funnel steps still discovery->demo (only bookRate
  changed); event report keeps discovery+demo split. Then her Meta wording check.

- ALL DONE 11-17: stage 4 + Sales Model (lead -> demo booked -> demo -> close, demoBookRate) + event reports
  (callsText, events from 17 Nov lead with demos) merged; ads session confirmed copy clean. Only open: watch the first
  real site demo booking (test list O126-O135). Demo sequence was deleted by mistake 11-17 13:40 and restored by SQL:
  never use the sequence delete button to remove a step.

Related: [[reference_ih_cost_per_discovery_demo]]

- 1 Dec: Joe / Impact Energy (step 6, 270 min before, youtu.be/j36Qz9rXIfQ) and Remi / Q Smart (step 8, 120 min) added
  to the demo sequence on her yes (_deploy/demo-precall-joe-remi-1201.sql); demo is now 10 emails = all 13 of Brad's
  emails in the Hub. current_step holds the step_order value, so renumbering steps must move enrolments with them.
