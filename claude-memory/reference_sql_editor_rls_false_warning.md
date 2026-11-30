---
name: reference_sql_editor_rls_false_warning
description: Supabase SQL editor warns "creates a table without RLS" on a WITH ... INSERT into an existing table; false alarm, run without enabling
metadata:
  type: reference
---

The Supabase SQL editor showed "This query creates a table without enabling Row Level Security ... creative_launches" for a `with cand as (...), linked as (insert into creative_launches ...) insert into creative_hooks ...` paste (11-18). No table is created; it misreads the CTE insert. creative_launches, creative_hooks and hub_team_notes already have RLS on (pg_class.relrowsecurity).

**How to apply:** when Charlotte pastes this warning, check relrowsecurity for the named table and tell her to run it without enabling RLS. Related: [[feedback_open_sql_editor_in_browser_pane]]
