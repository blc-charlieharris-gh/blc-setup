---
name: client-no-on-live-ad-not-switched-off
description: "A client's \"no\" in an approval round never switches off or flags a Meta ad already running that design (Madola Solar 16, 11-11)"
metadata:
  node_type: memory
  type: project
  originSessionId: 7f2a3722-a4ec-4149-a17f-62500ec95cd9
  modified: 2026-11-11T16:00:42.432Z
---

Approval rounds can be about ads that are already live on Meta (hub_ad_approval_rounds.live = true). When the client says no, the Hub makes a redo task (redo_task_id / the bank task) but never checks creative_launches -> ads_ads for a live Meta ad on that design, and never switches it off. Take live only blocks a launch ad they've already turned down (useClientCardActions, 11-11). An ad nobody has answered for still goes live.

Madola 11-11: "Ad2 | New design 23/10" (Solar 16) was live from 26 Oct. Madola said no at 09:39 on 11 Nov and it kept running until Charlotte deleted it at 15:36. It wasn't on their Hub (only approved designs show) and wasn't in Currently testing (never part of a Hub test).

**Why:** Charlotte couldn't see why a rejected ad was live and missing from the Hub.
**How to apply:** Charlotte 11-11: no fix wanted. Ad2 is deleted, and from now on clients approve ads before we publish. Don't raise it again unless a live ad is rejected again. Separate from Meta's own rejections (hub_ad_rejections, which are caught hourly). Related: [[drop-parked-items]]
