---
name: feedback_hub_explains_problems_not_claude_fixes
description: "When Charlotte asks about a Hub warning she doesn't understand, make the warning explain itself (what, why, what to do) instead of fixing the data for her"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 7204776e-3b48-45db-b299-a0291bf00576
  modified: 2026-11-18T10:52:02.353Z
---

When Charlotte doesn't understand a Hub warning (11-18: the webinar event's red box), the job is to make the Hub's own wording clear enough that she can fix it herself, not to fix the underlying data or settings for her. She said it several times ("I don't necessarily want you to fix the problem. I want you to make the problem clearer on the event page"); I kept jumping to fixes and she got frustrated.

**Why:** the point of the Hub is that it handles these itself; many warnings resolve naturally as she works through the emails. A fix by Claude leaves the wording as unclear as before, so the same confusion comes back next webinar.

**How to apply:**
- First explain the problem in plain words. Then change only the warning text: one line per problem, saying what's wrong, why, and "To fix:" with where to click. Show her the exact new wording before she merges.
- Don't change emails, broadcasts or Parameters, and don't offer SQL, unless she asks for that fix.
- Check every number in the advice against live data before saying it (I called the 641-texts line a "false alarm" from last time's count, and it was real).

Related: [[feedback_audit_findings_simple_with_options]], [[feedback_answer_dont_build_one_offs]]
