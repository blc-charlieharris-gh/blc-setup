---
name: project-less-building-more-business-1120
description: 20 Nov goal - track time building/fixing the Hub vs business work; consider moving Crew (website) builds from the Hub into Claude skills for Charlotte and Erin
metadata:
  node_type: memory
  type: project
  originSessionId: a1730745-02cf-4369-bd04-064aaedba7ed
  modified: 2026-11-20T13:18:07.470Z
---

On 2026-11-20 Charlotte said too much time goes into building and fixing the Hub and not enough into work that moves the business forward. She wants to start timing how she works in Claude and watch how much goes on Hub bug fixes.

Idea (not decided, "needs to be thought out"): turn the Crew (website build) side of the Hub into Claude skills she and Erin run in their own Claude, so builds stop hitting little Hub bugs. The rest of the Hub keeps its value. The Crew is part of an intricate ecosystem (jobs, client portal, kit, hosting, daily blog run), so map every job it does before moving anything ([[feedback-replace-every-job-not-every-piece]]).

Baseline from marketing-agent origin/main, last 30 days to 20 Nov: 1,334 squash-merged PRs (about 45 a day); about 300 (23%) touch Crew/website/kit/blogs. Weekly PRs: wk44 458, wk45 397, wk46 137, wk47 100 so far. Commit counts are not time; a session time log is the real measure.

Time tracking (built 20 Nov): ~/code/BLC/time-tracking/session_time.py reads ~/.claude/projects transcripts; labels.json holds hand labels per session id; README explains. First 30 days (21 Oct to 20 Nov): 130 desk hours, Hub 53% / business 46% of session hours; Ads 24%, Hub fix 23%, Websites 18%, Emails/webinars 15%, Hub build 13%. Hub share fell from 70%+ (W44-45) to 28% (W47). Weekly Friday scheduled task was refused by the auto-mode classifier; needs her OK.

Crew map: ~/code/BLC/docs/crew-website-map-1120.md. Churn is mostly the Hub's tracking of the build (kit/zip loop 150 changes, gates/auto ticks 92, portal/approvals 96), not the build Claude already does.

Plan doc (20 Nov): "Crew builds: moving the building into Claude" https://claude.ai/artifact/JzTSH8wSNisrthRrRxsq42. Hub keeps the record, portal, approvals, emails, hosting, blog run; a Claude skill does research, design, words, build, self-check, change rounds. Phases: 0 freeze + decide; 1 pilot site on top of the kit (option A, no Hub change); 2 one "save build" Hub door (option B), sites 2-3; 3 remove kit download, step 7 auto ticks, gates, page words job; 4 logos, social, Google one at a time. Old kit route stays on until the phase 3 gate. 6 decisions waiting on Charlotte (freeze, line, page words, pilot client, Erin's setup, old skill).

Goal confirmed 23 Nov: the builder (Erin) gets on with the build without the Hub stopping her; the Hub still handles record, client side, handover, hosting. Phase 1 must change nothing in the Hub (skill reads the kit's own rule book). Build-step stops (kit loop, gates, auto ticks, audit after upload) are about 60% of Crew fixes and go by phase 3; portal/handover/blog stay Hub work, calmed by the freeze.

**Why:** building the tool was crowding out using it.
**How to apply:** before starting a new Hub build or fix, ask whether it is business-moving or tool upkeep, and say so; prefer a skill or a manual step over new Hub code for Crew work while this is being decided.
