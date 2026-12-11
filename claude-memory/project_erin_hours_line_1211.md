---
name: project-erin-hours-line-1211
description: "Taskboard hours line on Erin's board (#3931, #3935), super admin only, Charlotte's task times and change-round rule"
metadata:
  node_type: memory
  type: project
  originSessionId: 81916652-4d05-46c3-97da-140f47721e9b
  modified: 2026-12-11T16:59:23.354Z
---

11 Dec 2026: Charlotte wants Erin stacked with ~35h of work a week without Erin feeling watched. Built a line on a person's
Taskboard, shown only to a super admin viewing someone else's board: hours lined up + done this week (Mon, UK).
Estimates live in hub_task_estimates (RLS ultra admin only), never on cards, no What's new entry on purpose. Super admins = Charlotte, Brad, Serafim: all can see it; Charlotte OK with that (12-11), not locked to her.

Charlotte's times (src/lib/taskHours.js): website 1h, logo 1h, Google 30m, social 30m, site audit 20m, statics round 1h,
video 2h, client update 5m, EOD 5m, chase 10m, weekly reports 10m, status check 15m, campaign check 5m per live client
("it varies", typical day). Change rounds: creative after a send-back 15m, Crew change/publish/hand-over 10m; a new
design pick makes it a full build again. Work dated by her uploads / board moves, never by approval date.

**Why:** "done this week" by completed_at gave 41h (approval dates, every website round as a build); right answer ~29.5h.
**How to apply:** when asked how much Erin did or has lined up, use these rules; never mention the tracking to Erin.
