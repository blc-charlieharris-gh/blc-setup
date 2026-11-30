---
name: feedback-site-audit-with-client-before-portal-click
description: "Uploaded site audit shows Ready to read in the portal but won't click until the job is moved to With the client (Ezeco 11-27)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: fea2dff1-9676-4d68-a887-bad0e0a8b965
  modified: 2026-11-27T15:23:25.344Z
---

27 Nov 2026 (Ezeco, and the same thing with Heat Wise): after Upload zip + Publish to portal, the portal's Home card ("Your site audit is ready to read") and Your services ("Site audit, Ready to read") both showed, but clicking either did nothing. Charlotte found the fix herself: move the Site audit job to **With the client** first, then it opens.

**Why:** I spent a long time tracing portal code and data (all looked right in the code) instead of asking which board step she'd done. The Heatwise session's upload steps also left this step out.

**How to apply:** when giving site audit upload steps, say: Upload zip, Check it first, Publish to portal, move the job to With the client, then Email the client. If a portal click "does nothing", ask about the job's board column before reading code. The portal showing Ready to read before it can open is a Hub inconsistency. Charlotte chose NOT to fix it (11-27): she moves the job to With the client herself, so just include that step ([[project_no_hub_building_1126]]).
