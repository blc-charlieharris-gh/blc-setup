---
name: feedback-claude-connector-reuse-hub-logic
description: "29 Nov: moving work into Claude must reuse the Hub's existing logic (Actions page, adAlertRules, isLiveCampaign), never rebuild it; say up front when something is genuinely new"
metadata:
  node_type: memory
  type: feedback
  originSessionId: a1730745-02cf-4369-bd04-064aaedba7ed
  modified: 2026-11-29T15:15:58.953Z
---

Charlotte 29 Nov: "we really shouldn't be encountering any issues by switching to Claude. We're just using what works in the hub already and putting it on Claude. We shouldn't have been rebuilding anything."

I had written my own "Clients to look at" (my_day) with my own live-ad-set rule and flags, instead of the Hub's Actions page (src/hooks/useActions.js + src/lib/actions.js: adFlagActions with adAlertRules from Parameters, untested over-target, pacing, upkeep, isLiveCampaign). It flagged 16 clients wrongly (ad sets in paused campaigns, Gas Worx area).

**Why:** the Hub's rules are tuned and trusted; a parallel copy drifts and produces false alarms she then has to debug.
**How to apply:** before adding any connector tool or skill check, find the Hub page/lib that already does it and call or share that code (move pure logic to supabase/functions/_shared like leadFlow.js). If the Hub has no equivalent (e.g. the Everflow area / Advantage audience checks), say clearly "this is new, the Hub doesn't do it" before building. Related: [[project-claude-hub-connector-1128]], [[feedback-check-history-before-building]].
