---
name: meta-budget-scheduling-1223
description: How to book a dated Meta budget increase through the API when Ads Manager blocks it, and why the automated rules were dropped
metadata:
  type: reference
---

Temporary budget increases (e.g. Elect £50 for 28 to 30 Dec 2026) go on as a Meta budget schedule: POST /<adset>/budget_schedules, budget_value = the amount ADDED (pence), ABSOLUTE, unix start and end. It reverts by itself.

- "Daily budget missing" (3858199) really means ad set budget sharing is on. Turn it off on the campaign (is_adset_budget_sharing_enabled=false, v24.0+). Ads Manager refused this for Elect without a location update; the API allowed it with the postcodes unchanged.
- Then set is_budget_schedule_enabled=true on the ad set.
- Compare targeting before and after by postcode key only: Meta shuffles the zips order and city ids between reads.
- Automated rules: prove them with POST /<rule>/preview before saying they're set. Elect's matched nothing.

**Why:** Charlotte was told the Elect rule was set up for a day off, and it wouldn't have worked.
**How to apply:** never say a timed change is set until Meta's own readback or dry run proves it; the Elect booking still needs its spend checked on 29 Dec 2026. Related: [[never-touch-api-location-targeting]]
