---
name: project-strategy-call-landing-1202
description: "installrhub.com/strategy-call ad landing page (live 2 Dec): ?h= headline keys per ad, own form key, Lead on form fill, case studies; Brad's pre-call video until a real VSL"
metadata:
  node_type: memory
  type: project
  originSessionId: 82eb4885-2664-425b-b2fb-ec3959f6c03e
  modified: 2026-12-02T15:40:14.567Z
---

Live 2 Dec 2026 (site PRs 305 to 308). A separate test from Hydra, with its own budget. The ads, audience and Jeremy AI plan sit with the ads session.
- Each ad sets `h=<key>` in Meta's URL parameters, plus the standard tags: objection-gone (79), who-loses (58), surge (62), borrow-35k (116), funding-open (PW1). Unknown or missing shows the default. List in `js/strategy-call.js`. Headlines echo the ad, never copy it word for word. The green part is a tilted green sticker on its own line, kept short so it doesn't wrap on phones (Charlotte 12-02).
- Form key `installrhub-strategy-call` has its own Hub route (copied from the homepage's, note "Source: Strategy call landing page"). The Meta Lead fires on the form fill at `/strategy-call/lead` (custom conversion "Strategy Call Lead"). Bookings go to the CRM, which sends Schedule.
- The video slot shows Brad's pre-call video (tr7Q8fdz9YY) because neither the homepage nor the site has a VSL (the homepage's was removed 12 Aug). Swap it when the real one is made.
- Testimonials are mini case studies (team feedback): GasWorx featured, then LJP, HQ Group, Harvard, SWH (Brad's webinar clip). New figures are in FACTS.md under "Added 2 Dec".
- Team page: https://claude.ai/artifact/2MxzYfc2jkrCmT7UrCawcZ

**18 Dec (site PRs 333, 334), replaces the video and pop-up above:** no VSL. The calendar and questions are on the page as one form (`data-side`, `js/booking.js`), the green result boxes and four ticks are gone, and there are nine interviews (3 rows of 3). New key heat-pumps-affordable (150). The demo calendar only offers the next 72 hours (her rule, 10 Dec), so Fridays and holidays show few times; none free falls back to "leave your details". Test bookings: an email ending @installrhub.test is kept out of telesales and the CRM makes nothing, so it can't prove a real diary booking. When the VSL is ready, the video block is in git history before PR 333.

**Why:** the team wanted a simple page (headline, video, opt-in, proof) whose headline always matches the ad clicked.
**How to apply:** for a new ad on this page, add a key, then check the sticker on a phone. Never show raw URL text. Related: [[feedback_landing-page-copy-rules]], [[feedback_simple-landing-rich-thank-you]].
