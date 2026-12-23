---
name: meta-api-create-payload-gotchas
description: "Meta create-API traps hit building the IH webinar campaign 09-29: custom conversion promoted_object, validate_only ignored on audiences, one description per rule"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 55ebdf36-4e07-46a7-8304-dac645f92cfe
  modified: 2026-09-29T14:18:33.113Z
---

Three Meta Marketing API traps, all hit on 2026-09-29 building the InstallrHub webinar campaign (`meta-access/build_webinar_campaign.py`):

1. **Optimising on a custom conversion:** `promoted_object = {"custom_conversion_id": X}` on its own. Adding `pixel_id` (with or without `custom_event_type`) returns "Promoted Object Invalid".
2. **validate_only is NOT honoured on `/customaudiences`:** a "dry run" POST created the audience for real. Guard audience creation with a name lookup first.
3. **Only one description per `asset_customization_rules` rule.** Bodies and titles can rotate several texts under one shared label, descriptions cannot ("Multiple descriptions assets cannot be applied to rule").

Also: validating an ad set against an existing CBO campaign fails with "same optimisation for ad delivery selection is required" when that campaign's ad sets optimise differently. That's harmless for a shape check.

**Why:** each one cost a failed run, and #2 silently wrote to the account.
**How to apply:** reuse `build_webinar_campaign.py` as the template for website-conversion campaigns. Related: [[meta-targeting-write-rate-limit]], [[installrhub-standard-url-tags]].

**Added 2026-10-05 (webinar last-chance swap, `meta-access/swap_webinar_creatives.py`):**
- validate_only IS honoured on `/adcreatives`. A dry run created nothing (checked by name afterwards).
- Asset breakdowns (`title_asset`, `body_asset`) on these placement-rule (`asset_customization_rules`) creatives put ALL spend under one title and one body per ad, so you can't compare headlines from the API. Say so instead of naming a winner. `image_asset` does split correctly.
- To change a live ad's images or copy, make a new creative from the live `asset_feed_spec` and POST `creative={"creative_id":X}` to the ad. It keeps the ad ID, its results and `{{ad.id}}` UTMs.

**Added 2026-11-14 (Hydra build, `meta-access/outputs/strategy_1112/hydra_fix_thumbs_1114.py`):**
- A video uploaded by `file_url` and used straight away: its `thumbnails` uri goes stale. The ads then show WITH_ISSUES 2446386 "Image not found". Upload the Hub `poster.jpg` to `/adimages` and give `thumbnail_hash` instead of `thumbnail_url` (never both).
- 10 creatives plus 30 ads plus 21 uploads pushed the IH account's usage past 100%. Calls still went through, at about 2 minutes each. Budget around 1 hour for a 30-ad build.

**Added 2026-12-17 (Solar Air test ad):**
- `/adcreatives` refused with subcode 1487194 ("object not visible to you or restricted to certain account types") reads like a page or Instagram access problem, but it was a payment hold: `account_status` 3. Read `account_status` first. Meta support cleared it and the same creative then passed with nothing else changed. Nothing was owed and the billing page gave the client no button to press.

**Added 2026-12-18 (Elect HP117/131, right banner on live ads):** Charlotte wants a picture swapped on the EXISTING ad, not a new ad. The Hub's `launch_ads`/`ad_change` can't, and Ads Manager may block on a phone number check, but the API can: clone the live creative, change only the image hashes, `validate_only`, then repoint the ad (pattern: `elect_wording_1215.py` / `clone_campaign.py swapimage`). Never say it can't be done. Finance banner drawn with the Crew `render-overlays.py` from the `launch_ads` check plan. Python needs a venv with requests + python-dotenv. Log with `hub_note.py`.

**Added 2026-12-20 (Hydra 10 demos showed 0 on Meta):** an instant form (LEAD_GENERATION) ad only shows website and CRM demos in Ads Manager if its `tracking_specs` include `{"action.type":["offsite_conversion"],"fb_pixel":["6022454534459147"]}`. Ads built by API leave it out. Old Hydra: 11 bookings on ads with it, 0 on ads without. Add it to every new instant form ad. On a live ad: POST the existing specs plus that one to the ad; creative unchanged, back through review in minutes, not counted as a big edit. Not backdated. Originals: BLC/ih-ads-1210/hydra10-tracking-before-1220.json.

**Proven 2026-12-23, and check before any restart:** a demo booked online by an InstallrHub 158 lead showed on Meta against 158 (`schedule_website` 1). Before switching ANY paused instant form ad back on, read its tracking_specs and add the pixel first if it's missing. Hydra 10 on 23 Dec: ON for 158, 152, 84, 79, 157, 150 in Cold; MISSING on paused 156, 51, 148, 72, 62 in Cold and on all nine Warm ads. Ads launched from the Hub get it by themselves (meta-change). Not yet seen: a demo booked by the sales team since the fix.

**21 Dec (Charlotte: ours AND clients', form or web page):** Hub launches link every new ad to `clients.meta_dataset_id` (IH = its own dataset) (#4099, live 21 Dec). The 27 live client ads plus IH 84 LP and 158 LP were linked the same day (originals: BLC/ih-ads-1210/ad-tracking-before-1221.json); IH 152 LP left. On a landing page ad, REPLACE the bare `offsite_conversion` spec (no pixel), adding beside it is refused (1634005). Ads made by script still need it: clients use THEIR dataset, never IH's. Meta keeps its own default specs beside the one you send. Not proven for clients yet: J&B Solar 112 showed 1 SurveyBooked without the link, other unlinked client ads showed 0. Client web page leads send no bookings to Meta (meta-lead-stages needs a Meta lead id).
