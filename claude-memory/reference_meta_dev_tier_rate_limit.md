---
name: reference_meta_dev_tier_rate_limit
description: "InstallrHub ad account is on Meta's development API tier; ~40 calls in a burst locks writes AND reads for ~1 hour (code 17)"
metadata:
  node_type: memory
  type: reference
  originSessionId: 140ce608-bc73-4da2-9f67-1fb51c9d4f8f
  modified: 2026-11-10T17:40:27.127Z
---

act_7095438517245067 (InstallrHub) is on `ads_api_access_tier: development_access`. On 10 Nov 2026 a build plus ~40 status/budget calls tripped error 17 / subcode 2446079 ("Ad account has too many API calls"), and `x-business-use-case-usage` showed `estimated_time_to_regain_access: 59` (minutes). While locked, reads fail too, so you can't even check what went through.

Working pattern: read `x-business-use-case-usage` on every response; pause when call_count passes ~70 or on code 17; space writes 3s+; make scripts idempotent (skip ad sets already changed, save progress to a file) so a rerun is safe. 33 targeting edits took about an hour paced this way. For bulk on/off or budget edits, Charlotte doing it in Ads Manager (filter by name, select all, toggle/Edit) is faster; then re-check by API, as her MOF toggles didn't save the first time.

Related: [[project_ih_ads_tof_mof_1109]].

17 Nov: building 29 creatives + 29 ads paced at ~2 min per call once usage passed 75% (about 1.5h). API ad set deep copy is capped below 3 objects and async_batch_requests rejected the /copies relative_url, so for "same ads in every ad set" build one ad set by API, then have Charlotte Duplicate it in Ads Manager (seconds) and set targeting/names by API.
