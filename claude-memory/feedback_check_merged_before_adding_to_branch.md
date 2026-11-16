---
name: check-merged-before-adding-to-branch
description: "Before pushing another commit to a PR branch, check it isn't already merged; a squash-merged branch silently drops the new commit"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 4498a33c-72ba-4300-91e8-e275458fa8d4
  modified: 2026-11-10T17:04:01.724Z
---

10 Nov 2026: I pushed "See progress" onto feat/staff-send-saved-form-1110 while Charlotte's merge of that PR was loading.
The squash merge took the branch without it, so the change missed main and needed its own branch (fix/see-progress-card-1110).

**Why:** she merges as soon as I hand her a link; a later push to that branch never reaches main.
**How to apply:** after giving a merge link, treat the branch as closed. Any follow-up goes on a new branch off origin/main
(check with `git merge-base --is-ancestor` or main's log first). Related: [[always-give-merge-link]].
