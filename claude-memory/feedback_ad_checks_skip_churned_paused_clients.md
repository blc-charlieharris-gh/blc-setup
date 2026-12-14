---
name: feedback_ad_checks_skip_churned_paused_clients
description: "Client ad checks cover live clients only; never list churned or paused accounts as findings (14 Dec, \"you always do this\")"
metadata:
  node_type: memory
  type: feedback
  originSessionId: bac970d3-57cb-485d-aa22-75e04d880b3a
  modified: 2026-12-14T14:55:53.914Z
---

When checking client ad accounts (outage checks, spend sweeps, Christmas cuts), report only clients that are live. Leave out every churned or paused client: no "smaller things" list of no-access accounts, unsettled billing on dead accounts, or budgets on accounts nobody runs.

**Why:** 14 Dec 2026 Charlotte: "You always do this. The smaller things, every single one of them is a churned client or a paused client." Listing them buries the real findings.

**How to apply:** before reporting, filter the Hub clients list to live ones (companies flag semantics: [[reference_retainer_client_coding_inconsistent]]); an account with 0 live ad sets and no spend for a week is not a finding. If unsure whether a client is live, check rather than list it.
