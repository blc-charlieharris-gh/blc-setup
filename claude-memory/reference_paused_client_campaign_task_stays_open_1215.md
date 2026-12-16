---
name: paused-client-campaign-task-stays-open-1215
description: Pausing a client with a campaign task still open leaves it on the board; close it by hand with update_task
metadata:
  type: reference
---

The Hub's board check (useSetupAssignments, boardCards) drops a paused client's campaign card, so nothing ever closes an open "Build campaign" task. Core Electrics sat on Charlotte's board this way until 15 Dec 2026. Close it with update_task on her yes; steps can't be marked "not needed" from Claude, only ticked or unticked.

To sync jobs and tasks: run jobRows + taskColumn over the live data and compare with hub_tasks link_key `onb:<id>:track:<track>`. No campaign task usually just means no campaign is ready to build (after the brand work, not paid, form or call missing, or already Ready to go).
