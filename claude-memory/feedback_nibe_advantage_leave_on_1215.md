---
name: nibe-advantage-leave-on-1215
description: "NIBE and Elect live ad sets moved to rural off-gas areas 22 Dec 2026 (NIBE 1,650 sectors inc. all DA, Elect 253); Advantage audience off; judge in January"
metadata:
  node_type: memory
  type: project
---

22 Dec 2026, Charlotte's yes: locations changed on the campaigns already running (no new ad sets, no budget split).
- NIBE, "Heat Pump Leads" > "Instant Form > Regional" (120250269430820238): 4,494 to 1,650 postcode sectors, rural list plus all of DA (6 bookings from 8 leads there).
- Elect, "Instant Form - Regional" (52567204644569): 1,385 to 253 sectors.
- Lists and the before settings: BLC/off-gas-areas-1222. To go back: set_locations with each client's card areas (NIBE's old list was a Meta cluster, so its backup holds only the cluster id).

**Rule used:** sector is in if 2%+ of homes heat with oil or LPG (Census 2021 TS046) or 25%+ of homes are rural (ONS 2021), central London left out by hand. Off-gas % alone is misleading: city flats with electric heating count as off gas. nongasmap.org.uk would not load; same DESNZ data on gov.uk.

**Why:** Charlotte sees better results in rural areas. Per home, rural brought about 2x the bookings for NIBE and 6 to 7x for Elect. NIBE rural leads did not book at a better rate. Spend by postcode is not visible.

**How to apply:** she wants the live campaign's locations changed, not a new structure. 251 sectors was too tight for NIBE. Advantage audience has been off for NIBE since 17 Dec. Judge in January 2027, Christmas budgets are low. After any targeting change compare every ad's on/off before and after: a Meta re-review switched NIBE Ad2 back on on 17 Dec. Related: [[feedback_never_touch_api_location_targeting_1217]].

**Client card stays as it is (22 Dec, Charlotte's yes):** the card's areas are where NIBE will work; the rural list is only where we advertise. The Actions card "their ads don't reach 7 of their areas" (HA, N, NW, SE, SM, SW, W) was cleared on purpose. Never press Change areas on it: that puts London back into the ads.
