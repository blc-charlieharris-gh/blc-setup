---
name: feedback_cleanup_deletes_not_bin
description: "Clean-ups delete what isn't needed outright; don't move it to a Bin folder for her to empty later"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 84a2b24f-7a81-4974-9874-c51caea79938
  modified: 2026-11-10T09:35:31.980Z
---

Clean-up scripts remove what we don't need for good (rm / git branch -D / git worktree remove), not move it to a ~/.Trash folder.

**Why:** Charlotte 2026-11-10: the 11-10 tidy put everything in ~/.Trash/BLC-tidy-1110 and she asked "when does this get tidied?"; she "just meant clear out what we dont need".

**How to apply:** still only provably finished things (on GitHub, rebuilt files, delivered client files); list anything unclear instead of guessing. Related: [[feedback_daily_cleanup_at_handoff]].
