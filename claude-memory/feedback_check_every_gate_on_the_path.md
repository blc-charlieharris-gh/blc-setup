---
name: feedback-check-every-gate-on-the-path
description: "When asked to let something through (go Live, send, publish), sweep EVERY refusal on that path end to end before saying it works, not just the one she hit"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 8a2ecf29-6e5a-4d9a-a87a-fa58c3c83112
  modified: 2026-11-20T18:17:31.505Z
---

Charlotte 2026-11-20: "I need you to check for all gaps when I ask for things like this." Core Electrics going Live without an AS code: #3633 removed the AS code block in ConfirmStatus, but she then hit a second refusal (LIVE_NEEDS_TEST in useClientCardActions changeStatus, the 11-11 test-lead gate), needing a second PR.

**Why:** I swept what READS Live (pacing, telesales page, cards) but not every check ON THE WAY to Live, so she found the next gate herself.

**How to apply:** for any "let X happen without Y" request, trace the whole action from button to database and list every refusal: the confirm's blocked rules, the hook that runs the change, the save function, DB triggers (`raise exception`), RLS. Check each against the real client's data, then check what happens after (emails, tasks, portal wording). Only then say "it works". Related: [[feedback-whole-impact-before-any-change]].
