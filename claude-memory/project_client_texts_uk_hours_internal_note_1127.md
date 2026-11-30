---
name: project_client_texts_uk_hours_internal_note_1127
description: "Erin works on Japan time; every text to clients/leads must hold to UK text hours; client updates have an \"Internal, from us\" tick"
metadata:
  node_type: memory
  type: project
  originSessionId: 29ffea9d-147e-4352-8093-64ac36c9e72b
  modified: 2026-11-27T13:46:54.514Z
---

27 Nov 2026: Erin works on Japan time, so any Hub feature that texts clients or leads must judge UK time on the server, not the browser clock. Email client's "Also text them" had no check (28 of 37 texts went 1am to 5am UK); now client-text refuses outside text hours (Mon-Fri 8-8, Sat-Sun 10-6 UK, `_shared/textHours.js`), email still sends, tests to own mobile still go (#3742, client-text v13). Broadcasts and nurture already held texts; Charlotte runs those herself.

Same day: "Add what they emailed us" got an **Internal, from us** tick (#3738, SQL hub_client_update_add_by_hand p_internal, key `internal:`): our own notes go to builds only, never Reply to them or Tell sales. Charlotte decided sales stays manual (Email sales on the client card), not AI-suggested.

**Why:** internal pastes were read as client words and prompted needless client and sales emails; night texts reached clients.
**How to apply:** any new SMS path gets the textHours check server-side; never re-add AI sales suggestions for internal notes. Related: [[project_no_hub_building_1126]].
