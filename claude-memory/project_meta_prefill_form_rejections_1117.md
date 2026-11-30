---
name: project_meta_prefill_form_rejections_1117
description: "Meta 'Discriminatory practices' rejections = prefill Street address/Post code (+ homeowner Q) on forms once Meta classes the ad as housing/credit; typed postcode form passed (LMG 11-17)"
metadata:
  node_type: memory
  type: project
  originSessionId: f6f99ee7-a3c6-4ef7-8adc-093537f410ed
  modified: 2026-11-17T16:39:06.870Z
---

2026-11-17, LMG (act_1363924733476695): every ad since 11-11 rejected "Discriminatory practices", incl. designs + copy Meta approved on Madola. A fresh ad set did NOT help (rejected in minutes). Kept undeleted, Meta's reason read via API: "Prefill questions in housing, employment or credit ads". Same 4 ads on form V3 (1491504402832510: postcode as CUSTOM question with key `post_code`, no Street address, no "Do you own your home?") were all APPROVED.

**CORRECTION same day (15:20):** an API-made EXACT copy of V2's questions (prefill address + postcode + homeowner Q all kept) was APPROVED too (as were copies minus homeowner / minus address), 2 ads each. So the question types are NOT the trigger; the difference is the V2 form itself: its conditional logic (disqualifies Tenant / flats; API copies have none) or that form ID being flagged. 15:51: Ads Manager duplicate of V2 (keeps logic + SMS + end screens, 1190131203963117) REJECTED 2/2, same reason. So the trigger is something only Ads Manager forms carry: conditional logic (tenant/flat disqualify) most likely, else the "not a fit" end screen or SMS. Next: copies with no logic / logic minus Tenant rule.

**RESOLUTION 11-17 evening:** Charlotte stopped the form tests and requested a review (campaign-level, "solar is not housing" text). Meta's human review REVERSED Solar 69/71/106 on the normal V2 form; only Solar 75 (Madola's "Save up to 70%" house-interior video) stayed rejected. So for LMG: keep the normal form, and when an ad is rejected for Discriminatory practices, request review instead of deleting or changing forms. No other client's form changes. Treat the paragraph below as superseded until that's known.

Mechanism (first theory): Meta's classifier decides an ad is housing (home improvement/homeowner wording) or credit (monthly price, £0 upfront, flexible payments) regardless of campaign category; then prefill address/postcode (+ homeowner screening) on the form breaks the rule. Every live client form (16 checked 11-17) has prefill Street address + Post code + "Do you own your home?", so any client whose ad gets classified is exposed (Madola's 2 rejections both had finance cues; Gas Worx's had "if you're a homeowner").

Gaps of an API-built form: no "verify their number", no conditional logic (API can't set or read either). Proper build = duplicate the client's form in Ads Manager, delete the 3 questions, add short-answer custom "Post code" (label -> key post_code, which lead-ingest reads), then route + hub_form_checks ticks.

**Why:** Charlotte deleted rejected ads, which hid Meta's reason for weeks. **How to apply:** never delete a rejected ad before reading ad_review_feedback; for "Discriminatory practices" check the form first. Related: [[reference_meta_finance_special_category_rules]] [[feedback_finance_claims_on_picture_get_rejected]]

19 Nov: fresh copies of Solar 106/69/71 (new ad set 120254657512790202) were rejected for the same reason within the hour; review requested again with a written appeal (solar install, not housing; form asks home ownership only because the owner must agree to panels).
