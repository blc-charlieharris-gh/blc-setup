---
name: project_ih_shared_copy_1116
description: From 16 Nov InstallrHub ads use ONE shared copy set, the main `installrhub` set in Elements > Copy; all per-ad lm_ad_* sets deleted
metadata:
  type: project
---
16 Nov 2026: Charlotte moved InstallrHub ads to one shared copy set used on every IH ad: 5 primary texts (Burned Before, Warm Homes Loan, Case Study, Surveys in your patch, Referrals aren't a pipeline), 5 headlines, 1 description, Apply Now. Later 16 Nov it became THE main InstallrHub set: Hub product key `installrhub` (Elements > Copy > InstallrHub); the old installrhub texts, the temporary lm_ad_ih_shared_1116 key and the 13 old per-ad lm_ad_* sets were all deleted. Source files: videos-for-charlotte/shared-copy-1116/ (picked-5.json, shared-copy-final.json).

**Why:** per-ad copy got messy; she wants to test one strong set across all creatives.
**How to apply:** new IH Meta ads (Hydra scripts like hydra_ads_1115.py map each design to a product key) must use product key `installrhub`; no per-ad copy sets. Related: [[feedback_ih_ad_claims_rules_1116]]
