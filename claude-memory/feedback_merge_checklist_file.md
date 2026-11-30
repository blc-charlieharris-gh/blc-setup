---
name: feedback-merge-checklist-file
description: When many PRs/SQL steps are in flight, keep ~/code/BLC/_deploy/MERGE-CHECKLIST.md current and finish with one full summary with every link
metadata:
  type: feedback
---

Keep a running merge checklist at `~/code/BLC/_deploy/MERGE-CHECKLIST.md` (ordered merge links, SQL files, edge-fn pastes, pending decisions) whenever several changes are waiting, and end the batch with ONE full summary message listing every link in order.

**Why:** Charlotte 2026-09-29: "need a full summary and all links to merge at the end as im losing your messages to me". Many parallel helpers produced a stream of links she couldn't track.

**How to apply:** update the file each time a branch is pushed or merged; put long SQL in `_deploy/*.sql` rather than chat; note merge-order dependencies (stacked branches) in the file. Related: [[feedback-charlotte-plain-explanations]].

11-20: Charlotte does every merge, SQL run and edge-function paste at the END of the session. In a daily-issues session keep a rolling list at `~/code/BLC/_deploy/DAILY-ISSUES-<mmdd>.md`: each issue she raised (cause, what changed, status), the end-of-session steps in order, by-hand jobs and questions waiting on her. Update it every time an issue comes in or a branch is pushed; keep later fixes on the same branch until she merges.

30 Nov: I sent her about 8 separate merges and 4 pastes in one morning (skills, connector fixes) and she said "I'm not really supposed to be doing all these merges." Batch: keep fixes on one branch per session where possible and hand her ONE merge (and one paste) when the piece is done, not one per small change.
