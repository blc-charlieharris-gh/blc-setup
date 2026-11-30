---
name: feedback-verify-audit-findings-reachability
description: "Before reporting an audit finding (mine or a subagent's), trace how the screen/path is actually reached; a component existing isn't a live gap"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 6b2e5da6-ec4f-4bf4-9c30-b359d2fbd957
  modified: 2026-11-25T10:55:09.399Z
---

25 Nov 2026 finance audit: a subagent said "single-ad launch never adds finance wording (LaunchModal, copy added in Meta)". I passed it on as finding 10 and then told Charlotte single ads are launched by hand. Wrong: every NEW launch, one ad included, opens BatchLaunchModal (LaunchModal.jsx:78-90), which publishes to Meta and adds the wording; LaunchForm only shows for existing launches (tag, edit, cancel, approval). She: "This gap literally cannot exist... I'm so confused."

**Why:** she has spent hours on launch audits; a false gap undermines trust and wastes her time.

**How to apply:** for every finding, find the entry point (who opens it, from which button, under what condition) and check the path is live before reporting; read the file header and the routing branch, not just the label text. Spot-check subagent findings this way, not only that the line exists. Related: [[feedback_audit_findings_simple_with_options]], [[feedback_check_every_gate_on_the_path]].
