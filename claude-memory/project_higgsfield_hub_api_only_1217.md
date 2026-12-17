---
name: higgsfield-hub-api-only-1217
description: Two separate Higgsfield pots; the old BLC Promotions Team plan is still live and is what Brad tops up and Erin's lip sync uses, not the Hub's API
metadata:
  type: project
---

Two separate pots, checked 17 Dec 2026:
1. **The Hub's API**: paid in dollars, logged in `hub_media_jobs`, about 90% cheaper. This is what Charlotte wants Erin to use.
2. **The old "BLC Promotions" Team plan**: charged in credits, not logged in the Hub, has Intone lip sync. Charlotte thought it was gone; it is still live. Brad's credit packs go here: 1,500 on 16 Dec 08:08 and 1,500 on 17 Dec 07:58. Balance 17 Dec, about 08:40: 1,501.79, so the first pack was used in under a day.

**How to apply:** check pot 2 on Charlotte's Mac with `higgsfield account status` and `higgsfield account transactions --size 50` (read only; the spends listed look like this login's own, not Erin's). Pot 1: `hub_media_jobs`, provider `higgsfield`. "Credits" in someone's note means pot 2.

**Why Erin uses pot 2 (their 15 Dec handoff):** "Seedance, OpenRouter and HeyGen can't do the George voice lip sync. Only Higgsfield Intone works." Intone is on the Team plan, not in the Hub, and not in Higgsfield's public API docs (checked 17 Dec; the API console was not checked). Everything else Erin makes does go through the Hub. Which login their Claude uses for pot 2 is still unconfirmed.

**Already agreed 15-16 Nov, then not done:** cancel the Team plan at renewal and remove the Higgsfield connector from Claude (that connector runs on plan credits). 17 Dec: plan still live, Charlotte has asked Brad about cancelling. API balance, top-ups and keys: open.higgsfield.ai (console.higgsfield.ai redirects there) > Billing; the Hub can't read the balance. Intone is absent from the API's full docs and its public model list, so it can't simply be added to the Hub.

**Cancelling (Higgsfield help centre, read 17 Dec):** cancelling stops renewal, access runs to the end of the paid period; monthly credits end then; bought packs last 90 days and survive cancelling, but only on the free plan's tools (terms page may conflict). An unused pack can be refunded within 7 days, less up to 6%. Team plan: only the workspace owner can cancel, in Organization settings.

**17 Dec, later: Brad HAS cancelled the Team plan.** Charlotte: use the credits by 7 January 2027 (1,501.79 left on 17 Dec). Erin carries on as normal with them until they're gone. Stay on top of it (Hub keep-on-top item) until the credits are used AND both Erin's and Charlotte's Claudes have Higgsfield disconnected; Hub API only after that. Sign the Mac's command line out last, it's how the balance is read.
