---
name: project_hub_emails_client_sent_only_1207
description: "Hub emails only what clients send since 7 Dec (#3868); Hub-made Action cards never email; \"Every client too\" off for Charlotte"
metadata:
  node_type: memory
  type: project
  originSessionId: 7966cc32-37ed-4ec8-92c6-5da174c6f9ca
  modified: 2026-12-07T10:07:28.050Z
---

Since 7 Dec 2026 (#3868) the Hub emails a person only when a client on their jobs sends something (CLIENT_SENT_KINDS in supabase/functions/_shared/jobEmails.js), plus the 4 Hub alert ticks. Cards the Hub works out itself (ad checks, pacing, over £120, retests, surveys nearly used, assign) stay on Actions only. Charlotte's "Every client too" is unticked. Applies to Erin too.

**Why:** Charlotte 12-07: "emails are handy when a client has sent us an update... possibly actions cover everything". Cards with changing numbers re-emailed (My Energy Care 7 in 4 days).

**How to apply:** never add a new card kind to CLIENT_SENT_KINDS unless a client did something; a missing Hub email is expected, check Actions instead. Related: [[feedback_whole_impact_before_any_change]].
