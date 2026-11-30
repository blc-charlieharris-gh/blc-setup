---
name: project-direct-booking-code-bug-1123
description: set_direct_booking fails for every new client (NM code cut to 2 digits); Heatwise + Smart Energie stuck; re-saving the onboarding picker records a survey order
metadata:
  node_type: memory
  type: project
  originSessionId: 176b6cb6-4481-4430-a2a2-d320367dfa2f
  modified: 2026-11-23T16:53:15.905Z
---

23 Nov 2026: InstallrHub's set_direct_booking (Serafim's) does MAX(NM number)+1 then lpad(...,2), so test codes NM9901/NM9902 make the next code "NM99" (My Energy Care's) and the update fails on companies_ad_code_key. The survey order still saves (failure is only a warning in apply-company-packages logs).

Stuck: Smart Energie (order 18 Nov) and Heat Wise Innovations (order 23 Nov, £2,000 / 10 surveys, form defaults; Charlotte to confirm). Charlotte sent Serafim the fix note 23 Nov. After his fix, both need set_direct_booking run again; orders stay.

**Why:** a re-saved onboarding picker (to remake a link) has "What they paid" ticked by default for marketplace clients without direct booking, so it records an order with default amount and today's date.
**How to apply:** when telling Charlotte to re-save the picker, warn that it records a sale; to check who's stuck, list companies with a live survey_orders row and direct_booking false.
