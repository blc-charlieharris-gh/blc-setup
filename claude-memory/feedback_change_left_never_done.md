---
name: change-left-never-done
description: "A build with a change still to make can never show as Done anywhere; every \"finished\" check must read the job page's own count"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 03a5c02d-fd4b-4839-9f7f-d6b11b533ca3
  modified: 2026-11-17T16:58:00.587Z
---

If a job has a change still to make (a client update line not ticked in the site), it can never be marked or shown Done: the board, Crew work, moves and the handover email must all agree with the job page (Charlotte 11-17, Jones and Baker sat in Done with 1 change left, "I only caught it by luck"). Fixed for websites with `site.changes_left` (siteChangesLeft in hooks/useFromClientItems).

**Why:** a status (transferred) and a separate tick list drifted; she found it by chance.
**How to apply:** any new "finished" rule or door to Done checks outstanding work, not just status. Related: [[whole-impact-before-any-change]], [[no-parallel-copies-of-one-job]].
