---
name: project_elect_phoenix_finance_ads_1127
description: 15 Dec - banner ads allowed again (HP 131 not rejected after FCA verification); Phoenix banned words still apply; HP 107/108/117 reworded
metadata:
  node_type: memory
  type: project
  originSessionId: 3bd91c20-546e-4a5b-a51b-893e09a35778
  modified: 2026-11-27T13:18:42.564Z
---

**15 Dec 2026 (overrides the 8 Dec line below):** after Elect's FCA verification, Meta did not reject the banner ad. Heat pump 131 (generic "Finance Available" banner, ad 52583169636769) was switched on 15 Dec 11:47 (Charlie via Claude) and is running, with Elect's finance wording in the post text. Charlotte: the banner goes on all finance ads for clients who need one (only Elect now); built in the launch session, mock-up awaiting her OK. Same day, on her yes, HP 107, 108 and 117 post text changed from "check your eligibility today and see" to "get in touch today to see" (meta-access/elect_wording_1215.py, old versions in elect_wording_1215_backup_*.json). HP 117 is a live finance ad with no banner. Budget goes back up after 26 Dec.

**8 Dec 2026 (overrides the banner rule below):** the Phoenix-banner ads were causing Meta rejections, so Charlotte had Heat pump 94 to 104 archived (creative_assets.status='archived', SQL she ran). They are off the Library and the portal (hub_ad_previews_public skips archived; client page shows only the latest round, 2dfaffcd = HP 107-117). Never test or relaunch banner versions. The no-banner remakes HP 107 to 117 (general designs, no Elect logo) went to Al on 7 Dec; test those once he approves. Erin's branded static ad 3 also used the banner: don't save it with one. Phoenix's banned words in copy still apply.

Elect Building & Maintenance (Phoenix Financial Consultants IAR) can only run finance ads with Phoenix's Finance Banner on the picture. Phoenix guide pages 5-7 ban: flexible, low/affordable, "check your eligibility", "from £X a month" outside the banner, "we offer finance", etc. A % rate (4.6% APR) may sit on the picture only with the banner directly above/below it (guide p5). Monthly amounts were dropped entirely.

27 Nov 2026: 11 Elect-only ads (old ad 1 withdrawn) edited with GPT Image 2, banner composited underneath at 1080x1350, sent to Elect as `docs/mockups/elect-rejected-1124/Elect - heat pump ads v3 for approval.pdf`. Finals in `final/`, build scripts `build/compose_v3.py` + `build/make_v3.py`, banners in `banner/`.

**Why:** Phoenix rejected the 24 Nov version (APR outside banner, "flexible").
**How to apply:** On approval Charlotte uploads `final/` to the portal as Elect-only ads (4:5 goes in the square slot; Stories/Reels/Search get Hub auto-made sizes, she said 9:16 versions not needed), SQL marks them approved, Erin told they're Elect-only. Still open: asked Phoenix for a banner without the "Click here" calculator panel (calculator link will go on Elect's website); swap it in when it arrives. Hub headlines/post texts not yet checked for banned words. Related: [[project_ideal4finance_hub_gaps_1127]].

**2 Dec update (V3, final):** Phoenix sent a plain banner (no calculator) and banned any APR outside it, so ad 4's yellow bubble went and ad 3's bar now reads "Pay monthly". Finals in `final-v4/`, build `build/compose_v4.py` + `make_v4.py`, banner `banner/plain-no-calculator.png`, PDF `ELECT/Elect - V3.pdf` sent to Al (cc Erin, not Brad). Saved to the Library as Elect-only Heat pump 94 to 104, then retagged finance_tag 'simple' (no figure) ON PURPOSE: a 'specific' tag makes the launch add a mandatory representative example with "4.6% APR", which breaks Phoenix's rule. Never retag them specific. The Hub doesn't check Phoenix's banned words in post text (it treats "flexible" as fine), so Erin's task spells them out; Charlotte declined a Hub check (12-02). Erin task 124b3f5b launches a first test of 2 to 5 once Al approves.
Approval: Elect approves every ad, so the launch needs Al's portal Approve; staff can't mark it (no button, no Claude tool). 2 Dec the 11 went on his portal (Library > Send for approval) and Charlotte sent the Hub "Ads to approve" email to Al only. The Library hides them under the default "Their approval: Approved" filter until he does.
