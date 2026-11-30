---
name: feedback-every-round-means-every-version
description: "Crew 'I see every round' = Charlotte sees every version before the client, even after approve-with-feedback; Take live Confirm now switches Meta on"
metadata:
  type: feedback
---

"I see every round" means nothing reaches the client unless Charlotte approved that exact version: approve-with-feedback sends it back to her, and any change after approval (website build_pages.at, a job's newest file) needs a fresh approval. Enforced in lib/crewApproval, Email client, site-public and the hub_crew_approval_guard trigger (#3705, 25 Nov).

**Why:** 25 Nov, EcoHeat: she approved with a Loom, Erin saved a new build and published it 15s later; Charlotte: "if I want to see every round, then I see every round before it goes to the client".

**How to apply:** any new path that shows work to a client (publish, email, portal) must use approvalCleared / shownVersionApproved, never its own check. Same day: Take live's Confirm switches the campaign, ad set and ads on in Meta (#3704, Everflow had stayed off).
