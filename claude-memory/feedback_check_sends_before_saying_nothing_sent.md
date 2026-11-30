---
name: feedback_check_sends_before_saying_nothing_sent
description: "Before telling Charlotte 'nothing was sent', read nurture_sends / broadcast sends and the sequence's active flag live, never assume from an earlier state"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 7204776e-3b48-45db-b299-a0291bf00576
  modified: 2026-11-18T13:28:02.183Z
---

On 2026-11-18 I said Ja had been sent nothing because "the sign-up emails are off". Charlotte had switched the 25 Nov sequence on at 10:22, and Ja got "You're in" at 10:25. I only found out hours later. I'd also blamed GHL for the sign-up before checking `raw.via` (it was lead-ingest).

**Why:** a wrong "nothing went out" hides a real send she may need to deal with, and she relies on it to decide what to do next.

**How to apply:** before saying whether anything was sent, query `nurture_sends` (join `nurture_enrollments`) and the broadcast sends for that person, and check `nurture_sequences.active` now. Before naming a source (GHL, the app, a form), check the row's own markers (`raw.via`, `raw.workflow` can be copied, `fill_ad_id`, `site_form_submissions`).

Related: [[feedback_hub_explains_problems_not_claude_fixes]]
