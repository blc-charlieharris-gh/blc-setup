---
name: feedback-main-session-vs-work-sessions-1130
description: "Charlotte and Erin run ONE shared set of day skills (Crew plugin crew@blc-crew): /prime-project, /session-start, /session-end, /handoff; Hub is the shared record; main session never repeats other sessions' links"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 7fcb3ab9-0b23-462b-ae40-2a5be7ea5cc8
  modified: 2026-11-30T10:56:48.334Z
---

30 Nov: Charlotte works exactly like Erin. One main session per day (/prime-project ... /handoff), each job its own session (/session-start ... /session-end). All four skills come from the Crew skills plugin (`crew@blc-crew`, source `serafimparente-blc/marketing-agent` crew-skills/, v0.8.0 = the shared set). Her old BLC-only prime-project/handoff (blc-setup shared-agent-skills) were deleted and `bin/blc-link-skills` now removes their links in BLC folders. Steps that need her code folders (git checks, blc-sync, CHANGELOG, _deploy clean-up) live in the shared skills and only run where those folders exist.

The Hub is the one record: save_handoff and save_session_note go to `hub_day_notes`; my_day shows everyone the team's latest handoffs (media-mcp, 30 Nov). No docs/current-handoff.md any more; ~/code/BLC/docs/CHANGELOG.md still gets a dated entry.

Other sessions: tell her only THAT a session has something outstanding, one plain line, never its merge links, paste steps or instructions ("It gets very confusing when there's several of the same link in all the different sessions. Just let that session handle that workload.").

**Why:** "they both need to be as strong as each other ... strong data hygiene, everything's synced up, and we both know exactly where the other one's left off."
**How to apply:** improve the day skills only in crew-skills (PR + version bump), never a private copy. Links only for work THIS session did. Related: [[feedback-always-give-merge-link]], [[feedback-merge-checklist-file]].
