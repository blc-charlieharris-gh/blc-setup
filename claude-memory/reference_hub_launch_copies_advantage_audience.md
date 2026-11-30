---
name: reference_hub_launch_copies_advantage_audience
description: "Hub fresh launches copy targeting_automation (Advantage audience) from the Parameters reference ad sets; both had it ON (28 Nov), so every new client launched with AA on"
metadata:
  type: reference
---

metaSetup.js setupTargeting copies age_min, age_max, genders AND targeting_automation from the template ad set. Fresh launches use Parameters > A new client's ads (marketing_parameters global params.newClientAds.adsetSolar 120244564331290201 "Solar - Midlands", adsetHeatPump 120243550688750152). Both have advantage_audience=1, while every working solar ad set (SWH 120248616697960576, J&B 120251928748010551, GT Yorkshire 120251756483100201) has 0.

28 Nov: turned AA off on Everflow (live), Energe, HHE, Britvolt (paused, pre-launch), noted on each History. Both reference ad sets then fixed 28 Nov (AA 0, both paused, noted on History). Meta needed: the solar one's excluded city radii removed (Brighton and Hove, Bromley, Wimbledon; subcode 3858788) and age_range [35,65] dropped on both (subcode 1487079: age_range only allowed with AA on; age_min/max 25-65 kept). Meta rate-limits ad set writes to 1 per 30s (code 613, subcode 4841018): space writes 60s+.

**How to apply:** when checking a new client's ad set, check targeting_automation.advantage_audience = 0. A targeting write returns geo zips in a different order; compare as sets before calling it a change. See [[project_everflow_wrong_area_1127]].
