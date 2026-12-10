---
name: reference-make-copy-timeout-job-status
description: make_copy can time out in chat yet finish and charge; fetch the text with job_status instead of rerunning
metadata:
  node_type: memory
  type: reference
  originSessionId: 2bc01e0e-33d8-498b-95e2-072a87fe5bf9
  modified: 2026-12-08T12:48:57.690Z
---

8 Dec 2026: two long make_copy briefs (Sol Pro) returned "operation timed out" but both finished and were charged (£0.67, £0.32).
Recover: my_usage lists the job ids, then job_status <id> gives a signed .txt link to curl. Never just rerun a timed-out brief.
Also found missing that day: FACTS.md is not in ~/.claude/skills/ih-video-ads (charlotte-setup.md still says it is), and ih-ads-1207/hydra9-copy-1207.md is gone (copy can be read off a live ad's creative). See [[feedback_ih_ad_claims_rules_1116]].
