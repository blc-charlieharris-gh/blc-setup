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

**16 Dec (LIVE, PR 4032):** Charlotte's question is "how many hours do I need to FIND for Erin": 35 - done - still lined up this week. Exact times, never rounded (she couldn't see under 0.5h). One image on its own card 15m, same video for another client 30m, filing an approved design 0m, repeating jobs only the runs left, due after Sunday = later. Still guesses until she gives a time: WhatsApp check 30m, strategy projects 1h, Facebook comments, Instagram check, accuracy check.

**16 Dec (later, PR 4038, live):** Charlotte changes any standard time herself on the board: Erin's board > How each is timed (table hub_task_times; built-in times in src/lib/taskHours.js are only the starting values). Don't offer to change times in code, point her there.

**Since 23 Dec 2026:** big projects carry a weekly time (New task > Project, or See the work), with the week's projected total and the next 4 weeks at the top. Campaign checks count 5 minutes per client a week. Charlotte types the weekly hours; none were in on 23 Dec.

**Never in anything Erin can read:** no What's new entry, task comment, session note filed on a client, or team handoff may mention Erin's hours or this tracking. **Why:** the handoff goes to the whole team and Charlotte will tell Erin herself, when she chooses. **How to apply:** at /handoff, drop the hours lines from the session notes before saving.
