---
name: project-sales-location-checker-1216
description: Sales page rating a prospect's town and radius for heat pump or solar by estimated cost per booked survey; how it was worked out and how to refresh it
metadata:
  type: project
---

Claude page "Good prospect locations" (artifact 2ed876aa-289c-4c29-8510-016b66b6e24a), file BLC/sales-locations-1216/index.html. Data to 15 Dec 2026, typed into the page, does not refresh itself. Public link as of 16 Dec, so no client names on it.

**Status (16 Dec):** just an idea, Charlotte is seeing whether it helps. Don't raise the public link or the solar guarantee risk as to-dos, she dropped both.

**Ratings:** clients' own ads only, at least 10 booked within 30 miles: Strong up to £120, Possible to £140, Harder above, else Not proven yet. Minimum homeowners: 190,000 heat pump, 290,000 solar. Green Tide bookings shown separately, never rated.

**Cost per town is an estimate:** each ad set's spend / all its leads (lead_intake_events joined on utm_content = ad id), times its leads near the town, over surveys booked there (leads.booked_at by ghlContactId, no active cancellation). Homes and oil: 2011 census, Nomis, by postcode sector.

**Why:** Charlotte: a booking count means nothing without a cost; sales need an at-a-glance answer, not audience sizes, generic advice or questions to ask prospects.

**How to apply:** refresh with the same method. NIBE's £12 leads flatter 8 Strong towns. Link: [[project-greentide-account-is-pps-ppl]].
