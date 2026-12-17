---
name: reference-openrouter-key-location
description: "Two OpenRouter accounts (11-20): main org (Vercel + Mac key) and a second one behind the Supabase secret (media-mcp, hub-call-summaries); merge planned at next top-up"
metadata:
  node_type: memory
  type: reference
  originSessionId: 09f585dc-63dd-4fb7-b1e8-6bb1b3af106e
  modified: 2026-11-20T08:47:38.556Z
---

As of 2026-11-20 there are TWO OpenRouter accounts, so Charlotte's boss was checking/topping up both:
- **Main org** (org id starts `org_3LHDOK`): the key in `~/code/BLC/.env.local` (`OPENROUTER_API_KEY`, quoted, strip trailing literal `\n`) is the SAME key as Vercel's (identical usage). Key has a $250/month cap; account had $180 bought, ~$34.49 left on 11-20. Check with `/api/v1/credits` and `/api/v1/key`.
- **Second account**: Supabase secret `OPENROUTER_API_KEY`, read by media-mcp (Erin's videos/pictures) and hub-call-summaries. Can't be read back. Hit 402 "exceeds your available credits" 19 Nov 11:18 (Erin saw ~$1.80). Boss topped it up 11-20.

**Agreed plan, do it at the next top-up:** boss makes a key called "Hub Supabase" on the main org and sends it to Charlotte privately; she pastes it over the Supabase secret; Claude then runs a cheap media-mcp test (account-level model/privacy settings differ per account). Ask Serafim whether the app uses OpenRouter and which account. Then only the main org gets topped up. Top-up page: openrouter.ai/settings/credits (pick the org in the top-left switcher).

Used by `meta-access/outputs/gasworx-video/gen_music.py` (Lyria music). Never grep the filesystem for keys (the classifier blocks it as credential exploration).

**17 Dec 2026: looks already merged.** The main org key's own usage for the day ($0.5539) matched the Hub connector's OpenRouter log for the day to the cent, so the Supabase secret appears to be on the main org key now. The second account should need no more top-ups. Not checked: what Serafim's CRM uses, and any balance left on the second account.
