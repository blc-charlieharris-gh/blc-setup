---
name: never-touch-api-location-targeting-1217
description: Client ad sets are made through the API so ads only show to people in the area, not "in and around"; never update location targeting in Ads Manager
metadata:
  type: feedback
---

Client ad sets are set up through the Meta API so the ads show only in the client's areas, not in and around them. Ads Manager may demand "Update your location targeting" before it saves an ad set edit (e.g. turning off budget sharing): back out, never accept it.

**Why:** Charlotte, 17 Dec 2026: "we do it via the API so that we can just advertise in their areas rather than in and around. So I don't really want to mess with that."
**How to apply:** budget changes go through the Hub's ad_change, which doesn't touch targeting. Meta's automated budget rules saved on Elect's shared-budget ad set, but the Thursday rule's preview matched nothing, so dated budget changes = dated tasks on her board, done by hand.
