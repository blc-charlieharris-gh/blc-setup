---
name: reference_hub-crew-checklists
description: Where real before/after Google and social page data and post schedules live in the Hub (Supabase ozmyjrzleejbqxqphbut)
metadata:
  node_type: memory
  type: reference
  originSessionId: 5679841a-f9b1-4d3b-bbbb-563a89075c00
  modified: 2026-11-25T13:40:47.317Z
---

**Checklists:** `crew_deliverables.checklist->'items'` holds 16 checks per Google or social deliverable. Each check has `found` (before) and `now` (after) set to pass, partial or fail. Counting passes gives a before/after score, e.g. Jones & Baker Google 4 → 13, Castle Eco social 4 → 15.

**Post schedules:** `crew_clients.content_plan` → `posts` lists each post's day, time, status, headline and `image`. The images are in the public bucket `crew-social`.

**Client logos:** the public bucket `logo-bank/client/<id>/standard.svg`.

Read the Hub with read-only SQL only. Related: [[feedback_landing-page-copy-rules]].
