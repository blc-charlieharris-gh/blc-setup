---
name: reference_hub_build_task_comes_back_1202
description: "A deleted build task comes straight back while its job sits in a build column with a builder; move the job, don't delete the task. Pause cards were hidden on a second fill-up (fixed 2 Dec)."
metadata:
  node_type: memory
  type: reference
  originSessionId: cbf7ad20-7e9d-4add-a1f1-8e8cf0fb56d2
  modified: 2026-12-02T17:27:24.708Z
---

**Build tasks come back (2 Dec, Core Electrics social).** useSetupAssignments jobTaskAction returns 'missed' for a job in a BUILD_COLUMN with a builder and no task, so any open Taskboard or Manage Clients page remakes the task (created under whoever had the page open). Deleting the task never sticks. Fix it by moving the job (move_job to waiting_access, or finished); the task then steps aside by itself on the next board load.

**Why:** Charlotte deleted Core's "Social set up" task and it came back within minutes.
**How to apply:** when a task "keeps coming back", read the job's board column and hub_track_owners before touching the task. Since #3829-ish (2 Dec, fix/crew-access-gate-1202) Facebook/Google jobs stay in Awaiting access while the card's fb_access / google_access tick is off, however far they got.

**Pause cards on a second fill-up (2 Dec, Infused).** Actions resolutions match action_key + signature; the pacing stop/freed card key was `pacing:stop:<company>:<bought>`, so a refill on the same order after a cancellation stayed hidden behind the first tick and never emailed (hub_action_events logs key+signature once). #3820 adds the cancelled count to client step signatures (`:r<n>`) and counts shown stop cards (hub_action_events) as "was full" for the Live-again card. See [[feedback_check_every_gate_on_the_path]].
