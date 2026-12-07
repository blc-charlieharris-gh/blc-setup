---
name: project_merge_to_run_pending_1203
description: "Merge-to-run is LIVE (3 Dec): a PR adding supabase/on-merge/<date>-<what>.txt runs SQL / deploys edge fns when Charlotte merges; her phone route for SQL"
metadata:
  node_type: memory
  type: project
  originSessionId: 500d5269-387d-45af-9fd2-ae9b6bc87de4
  modified: 2026-12-03T09:51:34.959Z
---

3 Dec 2026: Charlotte can't paste SQL on her phone, so SQL and edge fn deploys now run on merge. A PR adds
`supabase/on-merge/<yyyymmdd>-<what>.txt` with lines `sql supabase/migrations/<file>.sql` and/or `deploy <fn>`
(optional `jwt=on|off`); merging runs them via `.github/workflows/on-merge.yml` + `scripts/on-merge-run.sh`
(#3853). Repo secret SUPABASE_ACCESS_TOKEN = scoped token "GitHub merge-to-run" (InstallrHub project: Project read,
Database read/write, Edge Functions read/write), expires about Dec 2027. Tested #3854: `select 1` ran, run #2 green.
Edge fn deploy path not yet exercised live.

**Why:** emergencies from the phone (Remote Control session "Emergency remote session"); long term replaces dashboard pastes.
**How to apply:** offer it for Hub SQL/deploys instead of a paste file; before a `deploy` line check live code matches
main (dashboard hotfix drift); app-reaching changes still need Serafim's review before merge. Check the run log
(Actions > "Run SQL and deploy edge functions on merge") after she merges. First real deploy: watch it closely.
