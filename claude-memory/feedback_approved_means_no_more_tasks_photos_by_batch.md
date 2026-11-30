---
name: approved-means-no-more-tasks-photos-by-batch
description: "Client approved with nothing open = no leftover tasks (AI notes drop off); client photos are decided per batch (add the ones wanted), never per photo"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 4e534d47-9c72-441d-83c6-322a9251e6ba
  modified: 2026-11-24T10:46:36.874Z
---

Charlotte 24 Nov 2026 (Everflow):
1. "If we haven't asked them and they've approved with no further questions, there shouldn't be any further tasks." Anything we need from the client must be a question before approval; not asked = not needed (GA4/pixel: left out, ask in future). Shipped #3681: step 9 drops the builder AI's notes once approved.
2. Photos: "What if they sent 100 images? I will just click the ones I want to add to footage." Never a per-photo decision. Shipped #3686: one Their photos step per client update, done once any is in client footage or None to add; Resolve / Taskboard Done wait for it.

**Why:** leftover tasks after approval mean reworking and re-approving; per-photo choices don't scale.
**How to apply:** any new gate on client media or approvals works per batch/update, and treats approval as closing the job's asks. Related: [[project-client-calls-who]] (portal calls now name Brad/Charlie, #3677).
