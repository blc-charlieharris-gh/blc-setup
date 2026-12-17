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
