---
name: feedback_hub_pr_always_carries_on_merge_file
description: Every Hub PR that changes an edge function or needs SQL adds its supabase/on-merge/<date>-<what>.txt in the SAME PR; never tell Charlotte to deploy or paste
metadata:
  type: feedback
---

Every marketing-agent PR that changes `supabase/functions/<fn>` (or `_shared`/`src/lib` code a function imports) or adds a migration must include `supabase/on-merge/<yyyymmdd>-<what>.txt` with `deploy <fn>` / `sql <file>` lines in the same PR. Her merge runs it (see [[project_merge_to_run_pending_1203]]). Never write "Charlotte deploys it" or give dashboard paste steps.

**Why:** 22 Dec I pushed the my_day second-owner fix (#4128) with no on-merge file and told her to deploy media-mcp; she said "you did update it so that I never actually have to deploy edge functions. You can do them." It cost a second PR.

**How to apply:** before the deploy line, check live matches main: find the last on-merge commit that deployed the fn (`git log -G'deploy <fn>' -- supabase/on-merge`), list fn/_shared/imported src/lib changes since, and confirm each was deployed or doesn't reach that fn. Note it in the file's comment. A task brief saying "she deploys it herself" is out of date: still add the file. Supersedes the paste flow in [[reference_blc_supabase_cli_wrapper]].
