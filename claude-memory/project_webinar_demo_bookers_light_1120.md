---
name: project_webinar_demo_bookers_light_1120
description: "Webinar sign-ups with a demo booked get only the steps ticked 'Demo bookers get this too' (nurture_steps.demo_light); live 20 Nov 2026"
metadata:
  node_type: memory
  type: project
  originSessionId: a3685a89-9987-43ae-ad64-308ea34e42dc
  modified: 2026-11-20T14:37:28.187Z
---

From 20 Nov 2026 (Charlotte): demo bookers must not get the full webinar countdown on top of the demo pre-call emails. Built her simpler way, no second sequence: `nurture_steps.demo_light` tick, pill in the Nurture editor. nurture-run tick: on a non-booking sequence with any ticked step, a person with a demo in hub_crm_bookings (not cancelled; still ahead, or booked since they joined; matched by contact id or email; `bookedCalls.js demoBooked`) gets only ticked steps; woken at skipped steps' times so a cancelled demo puts them back. Booked before or after signing up = same rule. "Set up the next webinar" copies the tick (nextWebinar copies steps with select *).

25 Nov ticks: 1 You're in, 11 day before 8am, 13 one hour before 5pm (her choice; no 8am "Tonight", no 25-min text). Live: #3629, SQL 20261120150000_nurture_demo_light.sql, nurture-run v101.

**Why:** demo bookers were doubled up (webinar + demo sequences). The old "exit on booking" for webinars was removed in Oct after it dropped people who booked before signing up, so don't bring that back.
**How to apply:** each new webinar, check the copied sequence still has 3 ticks on the right emails. A select on a new column breaks the editor/engine until its SQL runs: SQL before merge and paste. Related: [[project_demo_only_call_1117]] [[reference_nurture_engine]]
