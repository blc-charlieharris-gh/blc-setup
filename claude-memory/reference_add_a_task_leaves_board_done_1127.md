---
name: reference-add-a-task-leaves-board-done-1127
description: "Client update 'Add a task' on a finished website reopens the job but Manage Clients keeps the card in Done; SQL adds sort.steps.builds.notes.website"
metadata:
  node_type: memory
  type: reference
  originSessionId: 76b3bbc9-ebf0-4dc5-8163-9c8086b3ebfb
  modified: 2026-11-27T12:15:15.154Z
---

27 Nov 2026, Infused Solar: sorting a client update with "Add a task" for a finished website set hub_clients.status deployed and reopened the build task, but left sort.steps.builds.notes = {}. Manage Clients counts changes left only from notes[track] (clientUpdateCard sentToBuild, useFromClientItems siteChangesLeft), and trackDone also sees the test enquiry answered, so the card stayed in Done.

Fix used (Charlotte ran it): `update hub_client_updates set sort = jsonb_set(sort, '{steps,builds,notes,website}', to_jsonb('<the lines>'::text)) where id = '<update id>' and coalesce(sort->'steps'->'builds'->'notes'->>'website','') = ''`. The card returns to Website build until the line is ticked on the job's step 7.

**How to apply:** if she says a website won't come out of Done after a client update, check that update's notes.website first. Code fix not built ([[project-no-hub-building-1126]]).
