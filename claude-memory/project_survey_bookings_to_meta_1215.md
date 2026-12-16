---
name: project-survey-bookings-to-meta-1215
description: "Client survey bookings go to Meta: set-up step in Hub + Claude (survey_bookings tool); test with the login the sender uses; refusals are silent (read net._http_response)"
metadata:
  type: project
---

15 Dec 2026: setting up survey bookings to Meta is a step on every client's set-up (client card, and Claude's `survey_bookings` tool), with a warning, never a stop, at Take live. Charlotte approved it and the catch-up of Energe, HHE, Bear Hug and Britvolt. Core Electrics waits for an ad account.

**Why it matters:** 14 Dec's tests for new clients went with the Mac's Meta login, but the hourly sender used META_CAPI_TOKEN, which can't post to datasets clients own. NIBE, LJP and SWH were refused hourly and nothing showed it: the ledger drops a refused claim. Sender and test now both use META_ACCESS_TOKEN.

**How to apply:** prove a Meta send with the same login the live job uses. "Nothing sent yet" isn't proof of waiting: read the job's replies in `net._http_response` (kept a few hours). Serafim's side does NOT send survey bookings to Meta (Charlotte confirmed 15 Dec). Helix's dataset belongs to a business called IncreaseFlow: her decision whether to move it, asked 15 Dec.
Related: [[feedback_check_every_gate_on_the_path]], [[feedback_silent_fallbacks_hide_dead_features]]

Later 15 Dec: Charlotte asked for one plain nudge, not readiness scores ("are we overcomplicating this?"): Actions card at 50 accepted bookings per live client (`src/lib/surveyBookingsReady.js`, PR 3982). Meta dropped its 200-leads-a-month minimum in Oct 2025. Before a first booking campaign, also send the raw "lead received" stage; lead campaigns don't need it (Meta already has its own form leads, never tell her "we're not sending Meta leads").
