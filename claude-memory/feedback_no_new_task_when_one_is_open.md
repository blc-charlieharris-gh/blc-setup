---
name: feedback_no_new_task_when_one_is_open
description: Never create a new Taskboard task when an open task covers it; answers, updates and approvals go on the existing task as a comment and bring it to the top
metadata:
  type: feedback
---

Charlotte 2026-11-12: "i've asked countless times to avoid dupe tasks or new tasks when we dont need a new task adding". I added a "More design mock-ups wanted" card for Erin (Request more designs) while her Build website card was open; the same shape existed for crew approval answers (crew-back/crew-go) and design answers (design-back/design-go).

**Why:** she wants boards like ads: one card per job that comes back to the top when there's something to do, no bitty cards.

**How to apply:** before any code that inserts into hub_tasks, find the open card that covers it (a client's build card `onb:<id>:track:<track>`, the client update) and post on it (comment + urgent_at, show_from null) via `noteOnBuildTask` in src/lib/buildApprovalWait.js; make a card of its own only when nothing is open. Test the "already open" case. Related: [[feedback_no_parallel_copies_of_one_job]], [[feedback_whole_impact_before_any_change]].
