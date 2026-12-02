---
name: feedback-never-hard-block-erin-task-moves
description: "Claude connector task rules: check with the person, then let them push through with a reason; only access is a hard stop"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 4c1291cf-3b13-4c7c-8896-65c130243243
  modified: 2026-12-02T07:46:09.925Z
---

2 Dec 2026: Charlotte: "don't stop her from moving things to done. Check with her if you want... if she pushes, then let her. There must be a reason." update_task never hard-refuses a move: client updates, CRM tasks, approvals, Review, Done on decision or access-call tasks come back as a check, then go through with override_reason (in the task's History). Build tasks move too.

**Why:** Erin hits edge cases (access call done by hand, build back with the client) that the Hub's buttons don't cover; a hard refusal leaves her stuck.

**How to apply:** any new Claude connector rule is a check plus override, not a refusal. The one hard stop she asked for: no Facebook / Google work without the client card's access tick (checklist fb_access / google_access, not the form's access_answers, which is often blank or stale).

Related: [[project-claude-hub-connector-1128]], [[feedback-claude-helps-not-limits-1130]].
