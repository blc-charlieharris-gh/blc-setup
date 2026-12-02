---
name: feedback_plpgsql_if_case_brackets
description: "plpgsql IF stops at the first THEN, so a CASE inside an IF condition must be in brackets; failed SQL paste 2 Dec (inside_speak)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 4b6c55f2-f4b9-4ca4-826a-dfd1c44ef56e
  modified: 2026-12-02T20:01:23.514Z
---

In plpgsql, `if case when x then a else b end then` fails with "syntax error at end of input": the IF reads its condition up to the CASE's own THEN. Write `if (case ... end) then`.

**Why:** 2 Dec the Inside no-password migration (inside_speak rate limit) failed on Charlotte's paste. The first half of a combined paste committed and the second rolled back, and the merged pages went live before the database change, so the general link briefly showed empty pages.

**How to apply:** bracket any CASE in an IF/ELSIF/WHILE condition. When a paste edits functions with `execute replace(pg_get_functiondef(...))`, check each target line exists first (position() > 0) with a read-only query. Ask for the SQL to run before the merge when the page change depends on it. See [[reference_blc_supabase_cli_wrapper]].
