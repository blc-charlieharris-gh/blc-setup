---
name: erin-in-progress-is-personal-column
description: Erin's Taskboard "In progress" is Erin's own column (hub_task_placements), so update_task status doing leaves the card in To do
metadata:
  type: reference
---

Since Oct 2026 "In progress" is not a shared Taskboard column. Erin's (id `p:doing`) is where Erin keeps things being waited on. `update_task` with status doing says "Moved to Doing" but the card still shows in To do. Placement lives in `hub_task_placements`, and only the signed-in owner can change it (Charlotte sees it read-only).

**How to apply:** when Charlotte asks for a card in someone's own column, say up front that the connector and Charlotte's account can't do it; offer Erin dragging it, or SQL Charlotte runs. Check the board itself before saying it moved. She had to tell me on 21 Dec 2026 (Stellar website card).
