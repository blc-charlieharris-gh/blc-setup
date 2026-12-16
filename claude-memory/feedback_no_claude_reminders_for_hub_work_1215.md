---
name: no-claude-reminders-for-hub-work
description: Never save keep-on-top reminders, or list follow-ups, for work already on a Hub task or Client update, or for anything that will come back by itself (a client's reply)
metadata:
  type: feedback
---

Keep-on-top items and closing follow-up lists are only for things the Hub doesn't already track. Anything on a Hub task, on Erin's board or on the Client update page stays there.

**Why:** Charlie, 15 Dec 2026: "We don't need to be reminded of stuff in Claude that is already in the hub." (EcoHeat and Heat Wise were on Erin's board and I saved reminders for both.)

**How to apply:** at /session-end and /handoff, check find_tasks for the client before adding `keep_on_top`. If a task or client update covers it, leave it out. See [[feedback_no_new_tasks_on_her_board]].

**Also (16 Dec 2026):** nothing that will naturally come back to us. "We don't need to stay on top of things that will naturally come back to us anyway." Waiting on a client's reply (it lands in the inbox), work sent back to Erin (it returns for approval) and approved ads (the normal performance checks cover them) are all left out. I had saved three of these at /session-end. Keep-on-top is only for something nobody would notice if we forgot it.
